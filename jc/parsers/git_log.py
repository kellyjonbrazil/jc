r"""jc - JSON Convert `git log` command output parser

Can be used with the following format options:
- `oneline`
- `short`
- `medium`
- `full`
- `fuller`

Additional options supported:
- `--stat`
- `--shortstat`
- `--numstat`
- `--name-status`
- `--patch`

> Note: `git log --graph`, `--color=always`, and `-z` are not supported and
> give an error. The additional lines of other options (e.g. `--name-only`,
> `--raw`, `--summary`, or `--walk-reflogs`) are left out.

The `epoch` calculated timestamp field is naive. (i.e. based on the
local time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is
only available if the timezone field is UTC.

> Note: File names that git quotes (e.g. non-ASCII characters) are
> decoded to the actual name.

> Note: File name bytes that are not valid UTF-8 are shown as `\xNN`
> escapes, so the name can look the same as one containing that text.

Usage (cli):

    $ git log | jc --git-log

or

    $ jc git log

Usage (module):

    import jc
    result = jc.parse('git_log', git_log_command_output)

Schema:

    [
      {
        "commit":               string,
        "refs":                 string,         # [8]
        "author":               string/null,
        "author_email":         string/null,
        "date":                 string,
        "epoch":                integer,        # [0]
        "epoch_utc":            integer,        # [1]
        "commit_by":            string/null,
        "commit_by_email":      string/null,
        "commit_by_date":       string,
        "message":              string,
        "notes": [                              # [5]
          {
            "ref":              string/null,    # [6]
            "text":             string
          }
        ],
        "patch":                string,         # [4]
        "stats" : {
          "files_changed":      integer,
          "insertions":         integer,
          "deletions":          integer,
          "files": [
                                string
          ],
          "file_stats": [
            {
              "name":           string,         # [7]
              "lines_changed":  integer,        # [2]
              "insertions":     integer,        # [3]
              "deletions":      integer,        # [3]
              "status":         string,         # [9]
              "similarity":     integer,        # [10]
              "old_name":       string          # [10]
            }
          ]
        }
      }
    ]

    [0] naive timestamp if "date" field is parsable, else null
    [1] timezone aware timestamp available for UTC, else null
    [2] only available with `--stat`
    [3] only available with `--numstat`. null for binary files
    [4] only available with `--patch`. Raw unified diff for the commit,
        absent if the commit has no patch. Binary diffs are kept as-is
        (e.g. "Binary files ... differ")
    [5] git notes shown by `git log`. Only available if the commit has
        notes. Not included in "message"
    [6] null for the default notes ref (`Notes:`), else the ref name
        shown in `Notes (<ref>):`
    [7] with `--stat`, a name that starts with three or more spaces or
        ends with spaces is not shown exactly
    [8] ref names of the commit as shown with `--decorate`. Only available
        if git printed them. With the `oneline` formats they stay at the
        start of "message"
    [9] only available with `--name-status`: A (added), C (copied),
        D (deleted), M (modified), R (renamed), T (type changed), U
        (unmerged), X (unknown) or B (broken). One letter for each parent
        for a merge commit with `-c` or `--cc`
    [10] only available with `--name-status` for copied and renamed
        files. similarity is a percent value (the dissimilarity for a
        modified file, which git only prints with `-B`)

Examples:

    $ git log --stat | jc --git-log -p
    [
      {
        "commit": "728d882ed007b3c8b785018874a0eb06e1143b66",
        "author": "Kelly Brazil",
        "author_email": "kellyjonbrazil@gmail.com",
        "date": "Wed Apr 20 09:50:19 2022 -0400",
        "stats": {
          "files_changed": 2,
          "insertions": 90,
          "deletions": 12,
          "files": [
            "docs/parsers/git_log.md",
            "jc/parsers/git_log.py"
          ],
          "file_stats": [
            {
              "name": "docs/parsers/git_log.md",
              "lines_changed": 3
            },
            {
              "name": "jc/parsers/git_log.py",
              "lines_changed": 7
            }
          ]
        },
        "message": "add timestamp docs and examples",
        "epoch": 1650462619,
        "epoch_utc": null
      },
      {
        "commit": "b53e42aca623181aa9bc72194e6eeef1e9a3a237",
        "author": "Kelly Brazil",
        "author_email": "kellyjonbrazil@gmail.com",
        "date": "Wed Apr 20 09:44:42 2022 -0400",
        "stats": {
          "files_changed": 5,
          "insertions": 29,
          "deletions": 6,
          "files": [
            "docs/parsers/git_log.md",
            "docs/utils.md",
            "jc/parsers/git_log.py",
            "jc/utils.py",
            "man/jc.1"
          ],
          "file_stats": [
            {
              "name": "docs/parsers/git_log.md",
              "lines_changed": 3
            },
            {
              "name": "docs/utils.md",
              "lines_changed": 7
            },
            {
              "name": "jc/parsers/git_log.py",
              "lines_changed": 1
            },
            {
              "name": "jc/utils.py",
              "lines_changed": 12
            },
            {
              "name": "man/jc.1",
              "lines_changed": 14
            }
          ]
        },
        "message": "add calculated timestamp",
        "epoch": 1650462282,
        "epoch_utc": null
      },
      ...
    ]

    $ git log --stat | jc --git-log -p -r
    [
      {
        "commit": "728d882ed007b3c8b785018874a0eb06e1143b66",
        "author": "Kelly Brazil",
        "author_email": "kellyjonbrazil@gmail.com",
        "date": "Wed Apr 20 09:50:19 2022 -0400",
        "stats": {
          "files_changed": "2",
          "insertions": "90",
          "deletions": "12",
          "files": [
            "docs/parsers/git_log.md",
            "jc/parsers/git_log.py"
          ],
          "file_stats": [
            {
              "name": "docs/parsers/git_log.md",
              "lines_changed": "3"
            },
            {
              "name": "jc/parsers/git_log.py",
              "lines_changed": "7"
            }
          ]
        },
        "message": "add timestamp docs and examples"
      },
      {
        "commit": "b53e42aca623181aa9bc72194e6eeef1e9a3a237",
        "author": "Kelly Brazil",
        "author_email": "kellyjonbrazil@gmail.com",
        "date": "Wed Apr 20 09:44:42 2022 -0400",
        "stats": {
          "files_changed": "5",
          "insertions": "29",
          "deletions": "6",
          "files": [
            "docs/parsers/git_log.md",
            "docs/utils.md",
            "jc/parsers/git_log.py",
            "jc/utils.py",
            "man/jc.1"
          ],
          "file_stats": [
            {
              "name": "docs/parsers/git_log.md",
              "lines_changed": "3"
            },
            {
              "name": "docs/utils.md",
              "lines_changed": "7"
            },
            {
              "name": "jc/parsers/git_log.py",
              "lines_changed": "1"
            },
            {
              "name": "jc/utils.py",
              "lines_changed": "12"
            },
            {
              "name": "man/jc.1",
              "lines_changed": "14"
            }
          ]
        },
        "message": "add calculated timestamp"
      },
      ...
    ]
"""
import re
from typing import List, Dict, Any, Optional
from jc.exceptions import ParseError
import jc.utils

hash_pattern = re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})')
short_oneline_pattern = re.compile(r'[0-9a-f]{4,64} ')
changes_pattern = re.compile(r'^\s*(?P<files>\d+) files? changed(?:, (?P<insertions>\d+) insertions?\(\+\))?(?:, (?P<deletions>\d+) deletions?\(-\))?\s*$')
numstat_pattern = re.compile(r'^(?P<insertions>\d+|-)\t(?P<deletions>\d+|-)\t(?P<name>.+)$')
name_status_pattern = re.compile(r'(?P<status>[ABCDMRTUX]+)(?P<similarity>[0-9]*)\t(?P<names>[^\t]+(?:\t[^\t]+)?)')
patch_start_pattern = re.compile(r'^diff --(?:git|cc|combined) ')
stat_pattern = re.compile(r' *(?:[0-9.]+(?: |$)|Bin(?: |$)|Unmerged)')
# `-z` separates the commits with NUL instead of a newline
nul_commit_pattern = re.compile(r'\0(?:commit )?[0-9a-f]{4,64}(?:[ \n]|$)')
notes_header_pattern = re.compile(r'Notes(?: \((?P<ref>.+)\))?:')
hex_word_pattern = re.compile(r'[0-9a-f]+')
commit_line_pattern = re.compile(r'(?P<commit>[0-9a-f]+)(?: [0-9a-f]+)*(?: \(from [0-9a-f]+\))?(?:\t\S+)?(?: \((?P<refs>.+)\))?')

class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.11'
    description = '`git log` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    magic_commands = ['git log']
    tags = ['command']


__version__ = info.version


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    int_list = {'files_changed', 'insertions', 'deletions', 'lines_changed', 'similarity'}

    for entry in proc_data:
        if 'date' in entry:
            ts = jc.utils.timestamp(entry['date'], format_hint=(1100,))
            entry['epoch'] = ts.naive
            entry['epoch_utc'] = ts.utc

        if 'stats' in entry:
            for key in entry['stats']:
                if key in int_list:
                    entry['stats'][key] = jc.utils.convert_to_int(entry['stats'][key])

            if 'file_stats' in entry['stats']:
                file_stats = entry['stats']['file_stats']
                for file_entry in file_stats:
                    for key in file_entry:
                        if key in int_list:
                            file_entry[key] = jc.utils.convert_to_int(file_entry[key])

    return proc_data


def _is_commit_hash(hash_string: str) -> bool:
    # SHA-1:   0c55240e9da30ac4293dc324f1094de2abd3da91
    # SHA-256: 64 hex digits (repos created with --object-format=sha256)
    if len(hash_string) not in (40, 64):
        return False

    if hash_pattern.fullmatch(hash_string):
        return True

    return False

def _is_short_oneline(line: str, output_line: Dict) -> bool:
    # `git log --oneline` abbreviates the hash (4 digits or more) and always
    # prints a space after it, even if the subject is empty. A --numstat count
    # like `1200` is followed by a tab. A line that looks like this is not a
    # commit if the open record is from another format (it has no message yet)
    # or has a full hash, since git does not mix full and abbreviated hashes.
    if output_line and ('message' not in output_line
                        or _is_commit_hash(output_line['commit'])):
        return False

    return bool(short_oneline_pattern.match(line))


def _parse_name_email(line):
    # git prints an identity as `name <email>` and reads the email as the
    # text from the first `<` to the next `>`. A name cannot contain `<` and
    # an email cannot contain `>`, but both can contain whitespace.
    line = line.strip(' \t\r\n')
    name, _, rest = line.partition('<')
    email, email_end, _ = rest.partition('>')

    if not email_end:
        name, email = line, None

    name = name.rstrip(' \t')

    if not name:
        name = None
    if not email:
        email = None # covers '<>' case turning into null, not ''

    return name, email


def _commit_line(text: str) -> Dict:
    # git can print more after the hash of a `commit ` line, in this order:
    # parent or child hashes (--parents, --children), ` (from <hash>)` (-m),
    # a tab and a ref name (--source) and the ref names of the commit in
    # parentheses (--decorate). Only the hash and the ref names are kept.
    # A line with a mark before the hash (--left-right, --boundary) is kept
    # as it is.
    text = text.rstrip()
    match = commit_line_pattern.fullmatch(text)

    if match:
        output_line = {'commit': match['commit']}
        if match['refs']:
            output_line['refs'] = match['refs']
        return output_line

    first_word = text.split(maxsplit=1)[0]
    if hex_word_pattern.fullmatch(first_word):
        return {'commit': first_word}

    return {'commit': text}


def _notes_header(line: str) -> Optional[Dict]:
    # git prints notes after the commit message with a header at column 0:
    # `Notes:` for the default notes ref and `Notes (<ref>):` for any other
    # ref. The note text is indented by 4 spaces like the message.
    match = notes_header_pattern.fullmatch(line)
    if match:
        return {'ref': match['ref'], 'lines': []}
    return None


def _notes_output(notes: List[Dict]) -> List[Dict]:
    return [{'ref': note['ref'], 'text': '\n'.join(note['lines'])} for note in notes]


def _parse_stat(line: str) -> Optional[Dict]:
    # `--stat` prints ` <name> | <stats>`. The name can contain ` | ` too, and
    # is padded on the right with spaces. Other leading spaces are part of the
    # name. Lines without the stats are not file lines: `--summary` (e.g.
    # ` create mode 100644 <name>`) and `--dirstat`.
    name, separator, stats = line.rpartition(' | ' if ' | ' in line else '|')
    if not separator or not stat_pattern.match(stats):
        return None

    return {
        'name': jc.utils.unquote_git_path(name[1:].rstrip(' ')),
        'lines_changed': stats.split()[0]
    }


def _parse_name_status(line: str) -> Optional[Dict]:
    # `--name-status` prints the status and the file name with a tab between
    # them. Renamed and copied files have a similarity after the letter, and
    # the old name before the new one. git quotes a name that has a tab.
    match = name_status_pattern.fullmatch(line)
    if not match:
        return None

    names = [jc.utils.unquote_git_path(name) for name in match['names'].split('\t')]
    file_stat = {'name': names[-1], 'status': match['status']}

    if match['similarity']:
        file_stat['similarity'] = match['similarity']

    if len(names) == 2:
        file_stat['old_name'] = names[0]

    return file_stat


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[Dict]:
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

    if nul_commit_pattern.search(data):
        raise ParseError('The NUL-separated output of `git log -z` is not supported.')

    raw_output: List = []
    output_line: Dict = {}
    message_lines: List[str] = []
    file_list: List[str] = []
    file_stats_list: List[Dict[str, Any]] = []
    numstat_found: bool = False
    patch_lines: List[str] = []
    notes: List[Dict] = []

    if jc.utils.has_data(data):

        for line in jc.utils.splitlines(data):
            line_list = line.split(maxsplit=1)

            # oneline style
            if (not line.startswith(' ') and line_list and _is_commit_hash(line_list[0])) \
               or _is_short_oneline(line, output_line):
                if output_line:
                    if file_list:
                        output_line['stats']['files'] = file_list

                    if file_stats_list:
                        output_line['stats']['file_stats'] = file_stats_list

                    if patch_lines:
                        output_line['patch'] = '\n'.join(patch_lines)

                    if notes:
                        output_line['notes'] = _notes_output(notes)

                    raw_output.append(output_line)
                    output_line = {}
                    message_lines = []
                    file_list = []
                    file_stats_list = []
                    numstat_found = False
                    patch_lines = []
                    notes = []
                # the subject of a commit can be empty
                output_line = {
                    'commit': line_list[0],
                    'message': line_list[1] if len(line_list) > 1 else ''
                }
                continue

            # all other styles
            if line.startswith('commit '):
                if output_line:
                    if message_lines:
                        output_line['message'] = '\n'.join(message_lines)

                    if file_list:
                        output_line['stats']['files'] = file_list

                    if file_stats_list:
                        output_line['stats']['file_stats'] = file_stats_list

                    if patch_lines:
                        output_line['patch'] = '\n'.join(patch_lines)

                    if notes:
                        output_line['notes'] = _notes_output(notes)

                    raw_output.append(output_line)
                    output_line = {}
                    message_lines = []
                    file_list = []
                    file_stats_list = []
                    numstat_found = False
                    patch_lines = []
                    notes = []
                output_line.update(_commit_line(line_list[1]))
                continue

            if line.startswith('Merge: '):
                output_line['merge'] = line_list[1]
                continue

            if line.startswith('Author: '):
                output_line['author'], output_line['author_email'] = _parse_name_email(line.split(':', maxsplit=1)[1])
                continue

            if line.startswith('Date: '):
                output_line['date'] = line_list[1]
                continue

            if line.startswith('AuthorDate: '):
                output_line['date'] = line_list[1]
                continue

            if line.startswith('CommitDate: '):
                output_line['commit_by_date'] = line_list[1]
                continue

            if line.startswith('Commit: '):
                output_line['commit_by'], output_line['commit_by_email'] = _parse_name_email(line.split(':', maxsplit=1)[1])
                continue

            if patch_start_pattern.match(line) or patch_lines:
                # this is the commit patch. Everything from the first diff
                # header up to the next commit is kept verbatim, including
                # context lines and binary file notices. Any blank line here
                # is the separator before the next commit.
                if line:
                    patch_lines.append(line)
                continue

            note = _notes_header(line) if output_line else None
            if note:
                notes.append(note)
                continue

            if line.startswith('    '):
                # only remove the 4-space indent added by git. Any other
                # whitespace belongs to the message (e.g. a leading space
                # continues the previous trailer)
                if notes:
                    notes[-1]['lines'].append(line[4:])
                else:
                    message_lines.append(line[4:])
                continue

            numstat = numstat_pattern.match(line)
            if numstat:
                # this is a --numstat line
                numstat_name = jc.utils.unquote_git_path(numstat['name'])
                file_stats_list.append({
                    'name': numstat_name,
                    'insertions': numstat['insertions'],
                    'deletions': numstat['deletions']
                })
                file_list.append(numstat_name)
                output_line.setdefault('stats', {})
                numstat_found = True
                continue

            name_status = _parse_name_status(line)
            if name_status:
                file_stats_list.append(name_status)
                file_list.append(name_status['name'])
                output_line.setdefault('stats', {})
                continue

            changes = changes_pattern.match(line) if line.startswith(' ') else None

            if line.startswith(' ') and not changes:
                # this is a file name from `--stat`. Ignore if `--numstat`
                # output was already found for this commit since it is
                # more detailed.
                if numstat_found:
                    continue

                file_stat = _parse_stat(line)
                if file_stat:
                    file_list.append(file_stat['name'])
                    file_stats_list.append(file_stat)
                continue

            if changes:
                # this is the stat summary
                output_line['stats'] = {
                    'files_changed': changes['files'],
                    'insertions': changes['insertions'] or '0',
                    'deletions': changes['deletions'] or '0'
                }

    if output_line:
        if message_lines:
            output_line['message'] = '\n'.join(message_lines)

        if file_list:
            output_line['stats']['files'] = file_list

        if file_stats_list:
            output_line['stats']['file_stats'] = file_stats_list

        if patch_lines:
            output_line['patch'] = '\n'.join(patch_lines)

        if notes:
            output_line['notes'] = _notes_output(notes)

        raw_output.append(output_line)

    # the file lines of `git log --graph --stat` give a record without a commit
    if jc.utils.has_data(data) and not any('commit' in entry for entry in raw_output):
        raise ParseError('No commits found. `git log --graph` and formats without a commit hash are not supported.')

    return raw_output if raw else _process(raw_output)
