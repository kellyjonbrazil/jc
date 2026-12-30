r"""jc - JSON Convert `git log` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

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

The `epoch` calculated timestamp field is naive. (i.e. based on the
local time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is
only available if the timezone field is UTC.

> Note: File names that git quotes (e.g. non-ASCII characters) are
> decoded to the actual name.

> Note: File name bytes that are not valid UTF-8 are shown as `\xNN`
> escapes, so the name can look the same as one containing that text.

Usage (cli):

    $ git log | jc --git-log-s

Usage (module):

    import jc

    result = jc.parse('git_log_s', git_log_command_output.split('\n'))
    for item in result:
        # do something

Schema:

    {
      "commit":               string,
      "refs":                 string,        # [8]
      "author":               string/null,
      "author_email":         string/null,
      "date":                 string,
      "epoch":                integer,       # [0]
      "epoch_utc":            integer,       # [1]
      "commit_by":            string/null,
      "commit_by_email":      string/null,
      "commit_by_date":       string,
      "message":              string,
      "notes": [                             # [5]
        {
          "ref":              string/null,   # [6]
          "text":             string
        }
      ],
      "patch":                string,        # [4]
      "stats" : {
        "files_changed":      integer,
        "insertions":         integer,
        "deletions":          integer,
        "files": [
                              string
        ],
        "file_stats": [
          {
            "name":           string,        # [7]
            "lines_changed":  integer,       # [2]
            "insertions":     integer,       # [3]
            "deletions":      integer,       # [3]
            "status":         string,        # [9]
            "similarity":     integer,       # [10]
            "old_name":       string         # [10]
          }
        ]
      }

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":      boolean,     # false if error parsing
        "error":        string,      # exists if "success" is false
        "line":         string       # exists if "success" is false
      }
    }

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

    $ git log | jc --git-log-s
    {"commit":"a730ae18c8e81c5261db132df73cd74f272a0a26","author":"Kelly...}
    {"commit":"930bf439c06c48a952baec05a9896c8d92b7693e","author":"Kelly...}
    ...
"""
import re
from typing import List, Dict, Any, Iterable, Union
import jc.utils
from jc.parsers.git_log import (
    _is_short_oneline, _parse_name_email, _notes_header, _notes_output,
    _commit_line, _parse_name_status
)
from jc.streaming import (
    add_jc_meta, streaming_input_type_check, streaming_line_input_type_check, raise_or_yield
)
from jc.exceptions import ParseError


hash_pattern = re.compile(r'(?:[0-9a-f]{40}|[0-9a-f]{64})')
changes_pattern = re.compile(r'^\s*(?P<files>\d+) files? changed(?:, (?P<insertions>\d+) insertions?\(\+\))?(?:, (?P<deletions>\d+) deletions?\(-\))?\s*$')
numstat_pattern = re.compile(r'^(?P<insertions>\d+|-)\t(?P<deletions>\d+|-)\t(?P<name>.+)$')
patch_start_pattern = re.compile(r'^diff --(?:git|cc|combined) ')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.11'
    description = '`git log` command streaming parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['command']
    streaming = True


__version__ = info.version


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    int_list = {'files_changed', 'insertions', 'deletions', 'lines_changed', 'similarity'}

    if 'date' in proc_data:
        ts = jc.utils.timestamp(proc_data['date'], format_hint=(1100,))
        proc_data['epoch'] = ts.naive
        proc_data['epoch_utc'] = ts.utc

    if 'stats' in proc_data:
        for key in proc_data['stats']:
            if key in int_list:
                proc_data['stats'][key] = jc.utils.convert_to_int(proc_data['stats'][key])

        if 'file_stats' in proc_data['stats']:
                file_stats = proc_data['stats']['file_stats']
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


def _finish_record(output_line, message_lines, file_list, file_stats_list, patch_lines, notes, use_message, raw):
    """Assemble a completed commit record and process it unless raw"""
    if use_message and message_lines:
        output_line['message'] = '\n'.join(message_lines)

    if file_list:
        output_line['stats']['files'] = file_list

    if file_stats_list:
        output_line['stats']['file_stats'] = file_stats_list

    if patch_lines:
        output_line['patch'] = '\n'.join(patch_lines)

    if notes:
        output_line['notes'] = _notes_output(notes)

    return output_line if raw else _process(output_line)


@add_jc_meta
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> Union[Iterable[Dict], tuple]:
    """
    Main text parsing generator function. Returns an iterable object.

    Parameters:

        data:              (iterable)  line-based text data to parse
                                       (e.g. sys.stdin or str.split('\\n'))

        raw:               (boolean)   unprocessed output if True
        quiet:             (boolean)   suppress warning messages if True
        ignore_exceptions: (boolean)   ignore parsing exceptions if True


    Returns:

        Iterable of Dictionaries
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    streaming_input_type_check(data)

    output_line: Dict = {}
    message_lines: List[str] = []
    file_list: List[str] = []
    file_stats_list: List[Dict[str, Any]] = []
    numstat_found: bool = False
    patch_lines: List[str] = []
    notes: List[Dict] = []

    for line in data:
        try:
            streaming_line_input_type_check(line)
            if line.endswith('\r\n'):
                line = line[:-2] + '\n'
            elif line.endswith('\r'):
                line = line[:-1]

            if line == '' or line == '\n':
                continue

            line_list = line.rstrip().split(maxsplit=1)

            # oneline style
            if (not line.startswith(' ') and line_list and _is_commit_hash(line_list[0])) \
               or _is_short_oneline(line, output_line):
                # reset the per-record state before processing so a failed
                # record does not carry into the next one. This is also done
                # when no record is open: lines collected after a commit
                # line that failed do not belong to this commit.
                finished = (output_line, message_lines, file_list, file_stats_list, patch_lines, notes)
                output_line = {}
                message_lines = []
                file_list = []
                file_stats_list = []
                numstat_found = False
                patch_lines = []
                notes = []
                if finished[0]:
                    try:
                        yield _finish_record(*finished, use_message=False, raw=raw)
                    except Exception as e:
                        yield raise_or_yield(ignore_exceptions, e, line)
                # the subject of a commit can be empty
                output_line = {
                    'commit': line_list[0],
                    'message': line_list[1] if len(line_list) > 1 else ''
                }
                continue

            # all other styles
            if line.startswith('commit '):
                # reset the per-record state before processing so a failed
                # record does not carry into the next one. This is also done
                # when no record is open: lines collected after a commit
                # line that failed do not belong to this commit.
                finished = (output_line, message_lines, file_list, file_stats_list, patch_lines, notes)
                output_line = {}
                message_lines = []
                file_list = []
                file_stats_list = []
                numstat_found = False
                patch_lines = []
                notes = []
                if finished[0]:
                    try:
                        yield _finish_record(*finished, use_message=True, raw=raw)
                    except Exception as e:
                        yield raise_or_yield(ignore_exceptions, e, line)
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
                # context lines and binary file notices.
                patch_lines.append(line.rstrip('\r\n'))
                continue

            note = _notes_header(line.rstrip('\n')) if output_line else None
            if note:
                notes.append(note)
                continue

            if line.startswith('    '):
                # only remove the 4-space indent added by git. Any other
                # whitespace belongs to the message (e.g. a leading space
                # continues the previous trailer)
                if notes:
                    notes[-1]['lines'].append(line[4:].rstrip('\n'))
                else:
                    message_lines.append(line[4:].rstrip('\n'))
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

            name_status = _parse_name_status(line.rstrip('\n'))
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

                # git separates the name from the stats with the last ` | `
                # (a name can contain ` | ` too)
                if ' | ' in line:
                    file_line_split = line.rsplit(' | ', maxsplit=1)
                else:
                    file_line_split = line.split('|')
                # git puts one space before the name and pads it on the
                # right with spaces. Other leading spaces are part of the
                # name.
                file_name = jc.utils.unquote_git_path(file_line_split[0][1:].rstrip(' \n'))
                file_list.append(file_name)

                lines_changed_count_str = None
                if len(file_line_split) > 1:
                    file_stats = file_line_split[1].strip()
                    lines_changed_str = file_stats.split(' ')
                    lines_changed_count_str = lines_changed_str[0].strip()

                file_stat = {}
                file_stat["name"] = file_name
                file_stat["lines_changed"] = lines_changed_count_str
                file_stats_list.append(file_stat)
                continue

            if changes:
                # this is the stat summary
                output_line['stats'] = {
                    'files_changed': changes['files'],
                    'insertions': changes['insertions'] or '0',
                    'deletions': changes['deletions'] or '0'
                }
                continue

            if line.rstrip('\r\n') == '---':
                # separator between the commit message and the --stat block
                # when --patch is also requested
                continue

            raise ParseError('Not git_log_s data')

        except Exception as e:
            yield raise_or_yield(ignore_exceptions, e, line)

    try:
        if output_line:
            yield _finish_record(
                output_line, message_lines, file_list, file_stats_list, patch_lines, notes,
                use_message=True, raw=raw
            )

    except Exception as e:
        yield raise_or_yield(ignore_exceptions, e, line)

    return None
