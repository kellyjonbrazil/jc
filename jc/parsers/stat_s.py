r"""jc - JSON Convert `stat` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

The `xxx_epoch` calculated timestamp fields are naive. (i.e. based on the
local time of the system the parser is run on).

The `xxx_epoch_utc` calculated timestamp fields are timezone-aware and are
only available if the timezone field is UTC.

Only symbolic links (`type` is `symbolic link`) have a `link_to` field. The
`File:` line is split at the first ` -> `, so a link whose name contains
` -> ` reports the rest of its name as part of `link_to`.

Older versions of `stat` print names inside curly quotes (U+2018 and
U+2019), and that pair is removed. With versions that print names without
quotes, a name that starts with U+2018 and ends with U+2019 loses those two
characters.

The FreeBSD/macOS `stat -x` format has no `blocks`, `io_blocks` or `link_to`
fields, and prints the `type` in title case (e.g. `Regular File`).

> Note: `stat` prints newlines in file names as is. jc warns when it detects
> such a name, but a name that contains whole, well-formed `stat` records
> cannot be detected.

> Note: `stat -f` prints the status of the file system instead of the file,
> which raises a `ParseError`.

Usage (cli):

    $ stat * | jc --stat-s

Usage (module):

    import jc

    result = jc.parse('stat_s', stat_command_output.split('\n'))
    for item in result:
        # do something

Schema:

    {
      "file":                     string,
      "link_to"                   string,
      "size":                     integer,
      "blocks":                   integer,
      "io_blocks":                integer,
      "type":                     string,
      "device":                   string,
      "inode":                    integer,
      "links":                    integer,
      "access":                   string,
      "flags":                    string,
      "uid":                      integer,
      "user":                     string,
      "gid":                      integer,
      "group":                    string,
      "access_time":              string,    # - = null
      "access_time_epoch":        integer,   # naive timestamp
      "access_time_epoch_utc":    integer,   # timezone-aware timestamp
      "modify_time":              string,    # - = null
      "modify_time_epoch":        integer,   # naive timestamp
      "modify_time_epoch_utc":    integer,   # timezone-aware timestamp
      "change_time":              string,    # - = null
      "change_time_epoch":        integer,   # naive timestamp
      "change_time_epoch_utc":    integer,   # timezone-aware timestamp
      "birth_time":               string,    # - = null
      "birth_time_epoch":         integer,   # naive timestamp
      "birth_time_epoch_utc":     integer,   # timezone-aware timestamp
      "unix_device":              integer,
      "rdev":                     integer,
      "block_size":               integer,
      "unix_flags":               string,

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":                boolean,   # false if error parsing
        "error":                  string,    # exists if "success" is false
        "line":                   string     # exists if "success" is false
      }
    }

Examples:

    $ stat | jc --stat-s
    {"file":"(stdin)","unix_device":1027739696,"inode":1155,"flags":"cr...}

    $ stat | jc --stat-s -r
    {"file":"(stdin)","unix_device":"1027739696","inode":"1155","flag...}
"""
import re
import jc.utils
from jc.streaming import (
    add_jc_meta, streaming_input_type_check, streaming_line_input_type_check, raise_or_yield
)
from typing import Dict, Iterable, List, Set
from jc.jc_types import JSONDictType, StreamingOutputType
from jc.exceptions import ParseError
from jc.parsers.stat import _check_file_system

# The default FreeBSD/macOS `stat` format: device, inode, mode, links, user,
# group, rdev, size, four quoted timestamps, block size, blocks, flags, then
# the file name, which is printed as is and can contain any character. User
# names cannot contain blanks, but group names can (`CORP\Domain Users`), so
# the user is the first word and the group runs up to rdev and size.
_BSD_STAT_RE = re.compile(
    r'(\d+) (\d+) (\S+) (\S+) (\S+) (.+?) (\S+) (\S+)'
    r' "([^"]*)" "([^"]*)" "([^"]*)" "([^"]*)"'
    r' (\S+) (\S+) (\S+) (.*)\Z'
)

# The FreeBSD/macOS `stat -r` format: the same fields as numbers (numeric
# mode, uid, gid and epoch times) and the file name. Its numeric mode never
# matches the symbolic mode of the default format.
_BSD_STAT_RAW_RE = re.compile(
    r'(\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)'
    r' (-?\d+) (-?\d+) (-?\d+) (-?\d+)'
    r' (\d+) (\d+) (\d+) (.*)\Z'
)

# The owner line of the Linux `stat` format:
#   Access: (0644/-rw-r--r--)  Uid: ( 1000/ kbrazil)   Gid: ( 1000/ kbrazil)
# The user and group names are printed as is and can contain any character,
# so they are delimited by the text around them and not by whitespace. The
# group name is the rest of the line up to its closing parenthesis. The line
# starts with `  Mode:` in the FreeBSD/macOS `stat -x` format, which prints
# the setuid, setgid and sticky digit twice (e.g. `44755`).
_LINUX_ACCESS_RE = re.compile(
    r'(?:Access|  Mode): \(\d*?(\d{1,4})/(\S+)\)[ \t]+Uid: \([ \t]*(\d+)/(.*?)'
    r'\)[ \t]+Gid: \([ \t]*(\d+)/'
)

# The `File:` field of a symbolic link in uutils `stat`: "name" -> "target"
_UUTILS_LINK_RE = re.compile(r'".*?" -> ".*"\Z', re.DOTALL)

# The second line of the Linux format. uutils `stat` prints `  size:`.
_SIZE_LABELS = ('  Size: ', '  size: ')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.7'
    description = '`stat` command streaming parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    tags = ['command']
    streaming = True


__version__ = info.version


def _strip_quotes(name: str) -> str:
    """
    Remove the pair of curly quotes older versions of `stat` print around
    names. A curly quote at only one end is part of the name.
    """
    if len(name) > 2 and name.startswith('\u2018') and name.endswith('\u2019'):
        return name[1:-1]

    return name


def _add_link_to(output_line: Dict, file_field: str, quoted: bool = False) -> Dict:
    """
    Split the `File:` field of a symbolic link into `file` and `link_to`.
    `stat` prints 'name -> target'. A link name that contains ' -> ' is
    ambiguous, so the field is split at the first ' -> '. uutils `stat`
    prints '"name" -> "target"' (`quoted`) and does not escape the names.
    Returns a new dictionary with `link_to` directly after `file`.
    """
    if quoted and _UUTILS_LINK_RE.match(file_field):
        filename, link = file_field[1:-1].split('" -> "', 1)
        new_line = {'file': filename, 'link_to': link}

    elif ' -> ' in file_field:
        filename, link = file_field.split(' -> ', 1)
        new_line = {'file': _strip_quotes(filename), 'link_to': _strip_quotes(link)}

    else:
        return output_line

    for key, value in output_line.items():
        if key != 'file':
            new_line[key] = value

    return new_line


def _parse_access(line: str) -> Dict:
    """
    Parse the `Access: (mode/flags)  Uid: (uid/user)   Gid: (gid/group)` line
    of the Linux format. A user name that contains ')   Gid: (<number>/' is
    ambiguous, so the line is split at the first one. `stat` pads short
    names on the left with spaces, which are removed.
    """
    line = line.rstrip()
    match = _LINUX_ACCESS_RE.match(line)

    if not match or not line.endswith(')'):
        raise ParseError('Not stat data')

    return {
        'access': match.group(1),
        'flags': match.group(2),
        'uid': match.group(3),
        'user': match.group(4).lstrip(' '),
        'gid': match.group(5),
        'group': line[match.end():-1].lstrip(' ')
    }


def _add_label(labels: Set[str], label: str) -> bool:
    """
    Record that a line of the Linux format was seen. Returns True if the
    record already had that line.
    """
    repeated = label in labels
    labels.add(label)
    return repeated


def _linux_record_changed(changed: bool, labels: Set[str]) -> bool:
    """
    Returns True if a Linux record had a name with a newline, a repeated
    line, or is missing the Size:, Device: or Access: (permissions) line.
    """
    return changed or not {'size', 'device', 'access'} <= labels


def _join_name(output_line: Dict, name_lines: List[str]) -> str:
    """
    Set `file` from the lines of a Linux `File:` field. Returns the field.
    """
    file_field = '\n'.join(name_lines)
    output_line['file'] = _strip_quotes(file_field)
    return file_field


def _warn_changed(idx: int, record: Dict, quiet: bool) -> None:
    """
    Warn that the file name of a record contains a newline or that its
    lines were changed. A newline in the name is shown as \\n.
    """
    if not quiet:
        name = record.get('file', '').replace('\n', '\\n')
        jc.utils.warning_message([
            f'item[{idx}]: the file name contains a newline or the output was changed: "{name}"'
        ])


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    int_list: Set[str] = {'size', 'blocks', 'io_blocks', 'inode', 'links', 'uid', 'gid',
                'unix_device', 'rdev', 'block_size'}

    null_list: Set[str] = {'access_time', 'modify_time', 'change_time', 'birth_time'}

    for key in proc_data.copy():
        if key in int_list:
            proc_data[key] = jc.utils.convert_to_int(proc_data[key])

        # turn - into null for time fields and add calculated timestamp fields
        if key in null_list:
            if proc_data[key] == '-':
                proc_data[key] = None

            ts_string = proc_data[key]
            if isinstance(ts_string, str) or ts_string is None:
                ts = jc.utils.timestamp(ts_string, format_hint=(7100, 7200))
                proc_data[key + '_epoch'] = ts.naive
                proc_data[key + '_epoch_utc'] = ts.utc

    return proc_data


@add_jc_meta
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> StreamingOutputType:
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
    os_type = ''
    file_field = ''
    name_lines: List[str] = []
    in_name = False
    changed = False
    labels: Set[str] = set()
    idx = 0

    for line in data:
        try:
            streaming_line_input_type_check(line)
            # only the line terminator is dropped from the `File:` line, as
            # the name can end with, or consist of, whitespace
            file_line = line.rstrip('\r\n')
            line = line.rstrip()

            # ignore blank lines, except in a Linux file name
            if not line.strip() and not in_name:
                continue

            # linux output. The format is decided once, by the first line
            # that parses: a FreeBSD/OSX file name is printed as is, so it can
            # contain a newline followed by '  File: '.
            if not os_type and file_line.startswith('  File: '):
                os_type = 'linux'

            if os_type == 'linux':
                # stats output contains 9 lines
                # line #1
                if file_line.startswith('  File: '):
                    if output_line:
                        if in_name:
                            _check_file_system(name_lines)
                            _join_name(output_line, name_lines)

                        if _linux_record_changed(changed, labels):
                            _warn_changed(idx, output_line, quiet)

                        idx += 1
                        yield output_line if raw else _process(output_line)

                    output_line = {}
                    file_field = file_line[len('  File: '):]
                    name_lines = [file_field]

                    # link_to is split off once the file type is known
                    output_line['file'] = _strip_quotes(file_field)
                    in_name = True
                    changed = False
                    labels = set()
                    continue

                # stat prints nothing between the File: and Size: lines, so a
                # line there is the rest of a file name that contains a newline
                if in_name:
                    if not line.startswith(_SIZE_LABELS):
                        name_lines.append(file_line)
                        changed = True
                        continue

                    file_field = _join_name(output_line, name_lines)
                    in_name = False

                # line #2
                if line.startswith(_SIZE_LABELS):
                    changed |= _add_label(labels, 'size')
                    line_list = line.split(maxsplit=7)

                    # FreeBSD/macOS `stat -x` prints the type here instead of the
                    # blocks, and double quotes around the name
                    if line_list[2] == 'FileType:':
                        output_line['file'] = file_field[1:-1]
                        output_line['size'] = line_list[1]
                        output_line['type'] = line.split(maxsplit=3)[3]
                        continue

                    output_line['size'] = line_list[1]
                    output_line['blocks'] = line_list[3]
                    output_line['io_blocks'] = line_list[6]
                    output_line['type'] = line_list[7]

                    if output_line['type'] == 'symbolic link':
                        uutils = line.startswith('  size:')
                        output_line = _add_link_to(output_line, file_field, uutils)

                    continue

                # line #3
                if line.startswith('Device: '):
                    changed |= _add_label(labels, 'device')
                    line_list = line.split()
                    output_line['device'] = line_list[1]
                    output_line['inode'] = line_list[3]
                    output_line['links'] = line_list[5]
                    continue

                # line #4
                if line.startswith(('Access: (', '  Mode: (')):
                    changed |= _add_label(labels, 'access')
                    output_line.update(_parse_access(line))
                    continue

                # line #5
                # not implemented
                if line.startswith('Context: '):
                    continue

                # line #6
                # the permissions line is matched above, so this is the access
                # time. Match the label only: the year can be before 2000.
                if line.startswith('Access: '):
                    changed |= _add_label(labels, 'access_time')
                    line_list = line.split(maxsplit=1)
                    output_line['access_time'] = line_list[1]
                    continue

                # line #7
                if line.startswith('Modify: '):
                    changed |= _add_label(labels, 'modify_time')
                    line_list = line.split(maxsplit=1)
                    output_line['modify_time'] = line_list[1]
                    continue

                # line #8
                if line.startswith('Change: '):
                    changed |= _add_label(labels, 'change_time')
                    line_list = line.split(maxsplit=1)
                    output_line['change_time'] = line_list[1]
                    continue

                # line #9
                if line.startswith(' Birth: '):
                    changed |= _add_label(labels, 'birth_time')
                    line_list = line.split(maxsplit=1)
                    output_line['birth_time'] = line_list[1]
                    continue

                # catch non-stat data
                raise ParseError('Not stat data')

            # FreeBSD/OSX output. A record is yielded once the next line
            # shows that its file name does not continue.
            if os_type != 'linux':
                match = _BSD_STAT_RAW_RE.match(file_line) or _BSD_STAT_RE.match(file_line)
                if not match:
                    # an error message from stat (e.g. with 2>&1) and a line
                    # before the first record are not stat data. A line after
                    # a record is the rest of a file name that contains a
                    # newline.
                    if file_line.startswith('stat: ') or not output_line:
                        raise ParseError('Not stat data')

                    name_lines.append(file_line)
                    changed = True
                    continue

                value = match.groups()

                if output_line:
                    if changed:
                        output_line['file'] = '\n'.join(name_lines)
                        _warn_changed(idx, output_line, quiet)

                    idx += 1
                    yield output_line if raw else _process(output_line)

                output_line = {
                    'file': value[15],
                    'unix_device': value[0],
                    'inode': value[1],
                    'flags': value[2],
                    'links': value[3],
                    'user': value[4],
                    'group': value[5],
                    'rdev': value[6],
                    'size': value[7],
                    'access_time': value[8],
                    'modify_time': value[9],
                    'change_time': value[10],
                    'birth_time': value[11],
                    'block_size': value[12],
                    'blocks': value[13],
                    'unix_flags': value[14]
                }
                os_type = 'bsd'
                name_lines = [value[15]]
                changed = False

        except Exception as e:
            idx += 1
            yield raise_or_yield(ignore_exceptions, e, line)

    # gather final item
    try:
        if output_line:
            if os_type == 'linux':
                if in_name:
                    _check_file_system(name_lines)
                    _join_name(output_line, name_lines)

                if _linux_record_changed(changed, labels):
                    _warn_changed(idx, output_line, quiet)

            elif changed:
                output_line['file'] = '\n'.join(name_lines)
                _warn_changed(idx, output_line, quiet)

            yield output_line if raw else _process(output_line)

    except Exception as e:
        yield raise_or_yield(ignore_exceptions, e, '')
