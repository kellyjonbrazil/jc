r"""jc - JSON Convert `dir` command output parser

Options supported:
- `/T timefield`
- `/O sortorder`
- `/C, /-C`
- `/S`

The "Magic" syntax is not supported since the `dir` command is a shell
builtin.

The dates and times are read in the formats of the different Windows regions
(e.g. `12/31/2026  01:13 PM`, `31/12/2026  13:13`, or `31-12-2026  01:13 PM`).
Only the output of an English Windows is supported.

The `epoch` calculated timestamp field is naive. (i.e. based on the local
time of the system the parser is run on) It is only set for the format of the
United States region and for `2026-12-31  13:13`.

Usage (cli):

    C:\> dir | jc --dir

Usage (module):

    import jc
    result = jc.parse('dir', dir_command_output)

Schema:

    [
      {
        "date":         string,
        "time":         string,
        "epoch":        integer/null, # naive timestamp
        "dir":          boolean,      # true for <DIR>, <JUNCTION>, <SYMLINKD>
        "size":         integer,
        "filename":     string,
        "link_to":      string/null,  # <JUNCTION>, <SYMLINKD>, <SYMLINK> only
        "parent":       string
      }
    ]

Examples:

    C:\> dir | jc --dir -p
    [
      {
        "date": "03/24/2021",
        "time": "03:15 PM",
        "dir": true,
        "size": null,
        "filename": ".",
        "parent": "C:\\Program Files\\Internet Explorer",
        "epoch": 1616624100
      },
      {
        "date": "03/24/2021",
        "time": "03:15 PM",
        "dir": true,
        "size": null,
        "filename": "..",
        "parent": "C:\\Program Files\\Internet Explorer",
        "epoch": 1616624100
      },
      {
        "date": "12/07/2019",
        "time": "02:49 AM",
        "dir": true,
        "size": null,
        "filename": "en-US",
        "parent": "C:\\Program Files\\Internet Explorer",
        "epoch": 1575715740
      },
      {
        "date": "12/07/2019",
        "time": "02:09 AM",
        "dir": false,
        "size": 54784,
        "filename": "ExtExport.exe",
        "parent": "C:\\Program Files\\Internet Explorer",
        "epoch": 1575713340
      },
      ...
    ]

    C:\> dir | jc --dir -p -r
    [
      {
        "date": "03/24/2021",
        "time": "03:15 PM",
        "dir": true,
        "size": null,
        "filename": ".",
        "parent": "C:\\Program Files\\Internet Explorer"
      },
      {
        "date": "03/24/2021",
        "time": "03:15 PM",
        "dir": true,
        "size": null,
        "filename": "..",
        "parent": "C:\\Program Files\\Internet Explorer"
      },
      {
        "date": "12/07/2019",
        "time": "02:49 AM",
        "dir": true,
        "size": null,
        "filename": "en-US",
        "parent": "C:\\Program Files\\Internet Explorer"
      },
      {
        "date": "12/07/2019",
        "time": "02:09 AM",
        "dir": false,
        "size": "54,784",
        "filename": "ExtExport.exe",
        "parent": "C:\\Program Files\\Internet Explorer"
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError

# date, time, and size or <DIR> (or another <...> type) columns. The order and
# the separators of the date, the clock, and the thousands separator of the
# size (which can be a no-break space) are the ones of the Windows region.
_ROW_RE = re.compile(
    r'(\d{2}[/.-]\d{2}[/.-]\d{4}|\d{4}[/.-]\d{2}[/.-]\d{2})[ \t]+'
    r'(\d{2}[:.]\d{2}(?:[ \t]+[^ \t\d<][^ \t]*)?)[ \t]+'
    r'([^ \t]+)'
)

# formats that `epoch` is calculated for: `12/31/2026 01:13 PM` (United States)
# and `2026-12-31 13:13`. The others don't have a timestamp format ID, and
# trying all of the IDs for each row is slow.
_EPOCH_RE = re.compile(
    r'(?:0[1-9]|1[0-2])/\d{2}/\d{4} \d{2}:\d{2} [AP]M|\d{4}-\d{2}-\d{2} \d{2}:\d{2}',
    re.IGNORECASE
)

# a date with the day first, as in e.g. the Australian region. Its other rows
# can look like the ones of the United States region (`10/11/2026  01:13 PM`).
_DAY_FIRST_RE = re.compile(r'(?:1[3-9]|2\d|3[01])/')

# the <DIR> column is padded to this width, followed by one space
_TYPE_COLUMN_WIDTH = 14

# junctions and directory symbolic links have the directory attribute too
# (`dir /AD` lists them)
_DIR_TYPES = {'<DIR>', '<JUNCTION>', '<SYMLINKD>'}

# rows that print the link target in brackets after the name
_LINK_TYPES = {'<JUNCTION>', '<SYMLINKD>', '<SYMLINK>'}

# start of an absolute target: drive letter, UNC, or \??\ (volume mount points)
_TARGET_START_RE = re.compile(r'[A-Za-z]:\\|\\\\|\\\?\?\\')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.10'
    description = '`dir` command parser'
    author = 'Rasheed Elsaleh'
    author_email = 'rasheed@rebelliondefense.com'
    compatible = ['win32']
    tags = ['command']


__version__ = info.version


def _filename(line, match):
    """
    Return the filename that follows the columns matched by _ROW_RE.
    `dir` prints one space after the right-aligned size, or pads the
    <DIR> column to a fixed width, so the filename keeps any whitespace
    it starts with or contains.
    """
    size_start, size_end = match.span(3)
    pad = 1

    if match.group(3).startswith('<'):
        pad = max(size_start + _TYPE_COLUMN_WIDTH - size_end, 0) + 1

    rest = line[size_end:]
    spaces = len(rest) - len(rest.lstrip(' '))
    return rest[min(spaces, pad):]


def _split_link(name):
    """
    Split `name [target]` into the name and the link target. File names
    can't contain a backslash or colon, so the first ` [` followed by an absolute
    path starts the target. Otherwise use the last ` [`.
    """
    if not name.endswith(']'):
        return name, None

    pos = name.find(' [')
    while pos != -1:
        if _TARGET_START_RE.match(name, pos + 2):
            return name[:pos], name[pos + 2:-1]
        pos = name.find(' [', pos + 1)

    pos = name.rfind(' [')
    if pos != -1:
        return name[:pos], name[pos + 2:-1]

    return name, None


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary of Lists) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    day_first = any(_DAY_FIRST_RE.match(entry['date']) for entry in proc_data)

    for entry in proc_data:
        # add timestamps
        dt = entry['date'] + ' ' + entry['time']
        entry['epoch'] = None
        if _EPOCH_RE.fullmatch(dt) and not (day_first and '/' in entry['date']):
            entry['epoch'] = jc.utils.timestamp(dt, format_hint=(1600, 1500)).naive

        # add ints. The size has no decimals, so a period separates thousands
        if entry['size'] is not None:
            entry['size'] = jc.utils.convert_to_int(re.sub(r'\D', '', entry['size']))

    return proc_data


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
    parent_dir = None

    if jc.utils.has_data(data):

        for line in jc.utils.splitlines(data):
            if line.startswith(" Directory of "):
                parent_dir = line[len(" Directory of "):]
                continue
            # skip lines that aren't a row (e.g. the header and the totals)
            match = _ROW_RE.match(line)
            if not match:
                continue

            if parent_dir is None:
                raise ParseError('No "Directory of" line before the first row. Only the output of an English Windows is supported.')

            date, time, size = match.groups()
            filename = _filename(line, match)

            output_line = {
                "date": date,
                "time": " ".join(time.split()),
                "dir": size in _DIR_TYPES,
                "size": None if size == "<DIR>" else size
            }

            if size in _LINK_TYPES:
                filename, link_to = _split_link(filename)
                output_line["filename"] = filename
                output_line["link_to"] = link_to
            else:
                output_line["filename"] = filename

            output_line["parent"] = parent_dir

            raw_output.append(output_line)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
