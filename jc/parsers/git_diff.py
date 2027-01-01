r"""jc - JSON Convert `git diff --name-status` command output parser

Only the `--name-status` output format is supported, with or without
the `-z` option. With `-z`, paths are read literally from NUL-delimited fields.

> Note: File names that git quotes (e.g. non-ASCII characters) are
> decoded to the actual name.

> Note: File name bytes that are not valid UTF-8 are shown as `\xNN`
> escapes, so the name can look the same as one containing that text.

Usage (cli):

    $ git diff --name-status | jc --git-diff

or

    $ jc git diff --name-status

Usage (module):

    import jc
    result = jc.parse('git_diff', git_diff_command_output)

Schema:

    [
      {
        "status":               string,        # A, M, D, R, C, T, U, or X
        "status_description":   string,
        "similarity":           integer/null,  # [0]
        "old_path":             string/null,   # [0]
        "path":                 string
      }
    ]

    [0] only available for renamed (`R`) and copied (`C`) entries

Examples:

    $ git diff --name-status | jc --git-diff -p
    [
      {
        "status": "M",
        "status_description": "Modified",
        "similarity": null,
        "old_path": null,
        "path": "bootstrap/bootstrap.sh"
      },
      {
        "status": "D",
        "status_description": "Deleted",
        "similarity": null,
        "old_path": null,
        "path": "configs/sample.json"
      },
      {
        "status": "A",
        "status_description": "Added",
        "similarity": null,
        "old_path": null,
        "path": "scripts/status.py"
      },
      {
        "status": "R",
        "status_description": "Renamed",
        "similarity": 100,
        "old_path": "README.md",
        "path": "README_now.md"
      }
    ]

    $ git diff --name-status | jc --git-diff -p -r
    [
      {
        "status": "R100",
        "similarity": null,
        "old_path": "README.md",
        "path": "README_now.md"
      }
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.3'
    description = '`git diff --name-status` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    magic_commands = ['git diff']
    tags = ['command']


__version__ = info.version

_STATUS_DESCRIPTIONS = {
    'A': 'Added',
    'C': 'Copied',
    'D': 'Deleted',
    'M': 'Modified',
    'R': 'Renamed',
    'T': 'Type changed',
    'U': 'Unmerged',
    'X': 'Unknown',
    'B': 'Pairing broken',
}

# one letter, with a score if -B is used (e.g. M087), or one letter for each
# parent in the diff of a merge (e.g. MM)
_SINGLE_PATH_STATUS_RE = re.compile(r'[ADMTUXB][0-9]{0,3}|[ACDMRTUXB]{2,}')
# renamed and copied files, with the similarity
_TWO_PATH_STATUS_RE = re.compile(r'[RC][0-9]{1,3}')
_NOT_NAME_STATUS_MESSAGE = 'Only the output of `git diff --name-status` is supported.'


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    for entry in proc_data:
        entry['status'] = entry['status'][0]
        entry['status_description'] = _STATUS_DESCRIPTIONS.get(entry['status'])
        entry['similarity'] = jc.utils.convert_to_int(entry['similarity'])

    return proc_data


def _name_status_records(data):
    if '\0' not in data:
        for line in jc.utils.splitlines(data):
            if line.strip():
                fields = line.split('\t')
                yield fields[0], [jc.utils.unquote_git_path(path) for path in fields[1:]]
        return

    # With -z, Git terminates every field with NUL and never quotes paths.
    if not data.endswith('\0'):
        raise ParseError(_NOT_NAME_STATUS_MESSAGE)

    fields = iter(data[:-1].split('\0'))
    for status in fields:
        paths = [next(fields, None)]
        if _TWO_PATH_STATUS_RE.fullmatch(status):
            paths.append(next(fields, None))
        yield status, paths


def parse(data, raw=False, quiet=False):
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output = []

    if jc.utils.has_data(data):
        for status, raw_paths in _name_status_records(data):
            # renamed (R###) and copied (C###) entries have an old and new path
            if _TWO_PATH_STATUS_RE.fullmatch(status) and len(raw_paths) == 2 and all(raw_paths):
                entry = {
                    'status': status,
                    'similarity': status[1:],
                    'old_path': raw_paths[0],
                    'path': raw_paths[1],
                }
            elif _SINGLE_PATH_STATUS_RE.fullmatch(status) and len(raw_paths) == 1 and raw_paths[0]:
                entry = {
                    'status': status,
                    'similarity': None,
                    'old_path': None,
                    'path': raw_paths[0],
                }
            else:
                raise ParseError(_NOT_NAME_STATUS_MESSAGE)

            raw_output.append(entry)

    return raw_output if raw else _process(raw_output)
