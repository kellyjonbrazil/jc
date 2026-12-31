r"""jc - JSON Convert `stat` command output parser

The `xxx_epoch` calculated timestamp fields are naive. (i.e. based on the
local time of the system the parser is run on)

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

    $ stat * | jc --stat

or

    $ jc stat *

Usage (module):

    import jc
    result = jc.parse('stat', stat_command_output)

Schema:

    [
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
        "unix_flags":               string
      }
    ]

Examples:

    $ stat /bin/* | jc --stat -p
    [
      {
        "file": "/bin/bash",
        "size": 1113504,
        "blocks": 2176,
        "io_blocks": 4096,
        "type": "regular file",
        "device": "802h/2050d",
        "inode": 131099,
        "links": 1,
        "access": "0755",
        "flags": "-rwxr-xr-x",
        "uid": 0,
        "user": "root",
        "gid": 0,
        "group": "root",
        "access_time": "2019-11-14 08:18:03.509681766 +0000",
        "modify_time": "2019-06-06 22:28:15.000000000 +0000",
        "change_time": "2019-08-12 17:21:29.521945390 +0000",
        "birth_time": null,
        "access_time_epoch": 1573748283,
        "access_time_epoch_utc": 1573719483,
        "modify_time_epoch": 1559885295,
        "modify_time_epoch_utc": 1559860095,
        "change_time_epoch": 1565655689,
        "change_time_epoch_utc": 1565630489,
        "birth_time_epoch": null,
        "birth_time_epoch_utc": null
      },
      {
        "file": "/bin/btrfs",
        "size": 716464,
        "blocks": 1400,
        "io_blocks": 4096,
        "type": "regular file",
        "device": "802h/2050d",
        "inode": 131100,
        "links": 1,
        "access": "0755",
        "flags": "-rwxr-xr-x",
        "uid": 0,
        "user": "root",
        "gid": 0,
        "group": "root",
        "access_time": "2019-11-14 08:18:28.990834276 +0000",
        "modify_time": "2018-03-12 23:04:27.000000000 +0000",
        "change_time": "2019-08-12 17:21:29.545944399 +0000",
        "birth_time": null,
        "access_time_epoch": 1573748308,
        "access_time_epoch_utc": 1573719508,
        "modify_time_epoch": 1520921067,
        "modify_time_epoch_utc": 1520895867,
        "change_time_epoch": 1565655689,
        "change_time_epoch_utc": 1565630489,
        "birth_time_epoch": null,
        "birth_time_epoch_utc": null
      },
      ...
    ]

    $ stat /bin/* | jc --stat -p -r
    [
      {
        "file": "/bin/bash",
        "size": "1113504",
        "blocks": "2176",
        "io_blocks": "4096",
        "type": "regular file",
        "device": "802h/2050d",
        "inode": "131099",
        "links": "1",
        "access": "0755",
        "flags": "-rwxr-xr-x",
        "uid": "0",
        "user": "root",
        "gid": "0",
        "group": "root",
        "access_time": "2019-11-14 08:18:03.509681766 +0000",
        "modify_time": "2019-06-06 22:28:15.000000000 +0000",
        "change_time": "2019-08-12 17:21:29.521945390 +0000",
        "birth_time": null
      },
      {
        "file": "/bin/btrfs",
        "size": "716464",
        "blocks": "1400",
        "io_blocks": "4096",
        "type": "regular file",
        "device": "802h/2050d",
        "inode": "131100",
        "links": "1",
        "access": "0755",
        "flags": "-rwxr-xr-x",
        "uid": "0",
        "user": "root",
        "gid": "0",
        "group": "root",
        "access_time": "2019-11-14 08:18:28.990834276 +0000",
        "modify_time": "2018-03-12 23:04:27.000000000 +0000",
        "change_time": "2019-08-12 17:21:29.545944399 +0000",
        "birth_time": null
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError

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

# The second line of a `stat -f` record, which has no `  Size:` line
_FILE_SYSTEM_RE = re.compile(r'    ID: \S+ +Namelen: ')

# The second line of the Linux format. uutils `stat` prints `  size:`.
_SIZE_LABELS = ('  Size:', '  size:')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.17'
    description = '`stat` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    magic_commands = ['stat']
    tags = ['command']


__version__ = info.version


def _strip_quotes(name):
    """
    Remove the pair of curly quotes older versions of `stat` print around
    names. A curly quote at only one end is part of the name.
    """
    if len(name) > 2 and name.startswith('\u2018') and name.endswith('\u2019'):
        return name[1:-1]

    return name


def _add_link_to(output_line, file_field, quoted=False):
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


def _parse_access(line):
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


def _add_label(labels, label):
    """
    Record that a line of the Linux format was seen. Returns True if the
    record already had that line.
    """
    repeated = label in labels
    labels.add(label)
    return repeated


def _linux_record_changed(changed, labels):
    """
    Returns True if a Linux record had a name with a newline, a repeated
    line, or is missing the Size:, Device: or Access: (permissions) line.
    """
    return changed or not {'size', 'device', 'access'} <= labels


def _check_file_system(name_lines):
    """
    Raise a ParseError if a Linux record without a Size: line is the output
    of `stat -f`. `name_lines` are the lines from its `File:` line on.
    """
    if any(_FILE_SYSTEM_RE.match(line) for line in name_lines[1:]):
        raise ParseError('The output of `stat -f` (file system status) is not supported.')


def _join_name(output_line, name_lines):
    """
    Set `file` from the lines of a Linux `File:` field. Returns the field.
    """
    file_field = '\n'.join(name_lines)
    output_line['file'] = _strip_quotes(file_field)
    return file_field


def _warn_changed(idx, record, quiet):
    """
    Warn that the file name of a record contains a newline or that its
    lines were changed. A newline in the name is shown as \\n.
    """
    if not quiet:
        name = record.get('file', '').replace('\n', '\\n')
        jc.utils.warning_message([
            f'item[{idx}]: the file name contains a newline or the output was changed: "{name}"'
        ])


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    for entry in proc_data:
        int_list = {'size', 'blocks', 'io_blocks', 'inode', 'links', 'uid', 'gid',
                    'unix_device', 'rdev', 'block_size'}

        null_list = {'access_time', 'modify_time', 'change_time', 'birth_time'}

        for key in entry.copy():
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

            # turn - into null for time fields and add calculated timestamp fields
            if key in null_list:
                if entry[key] == '-':
                    entry[key] = None
                ts = jc.utils.timestamp(entry[key], format_hint=(7100, 7200))
                entry[key + '_epoch'] = ts.naive
                entry[key + '_epoch_utc'] = ts.utc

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

    # Clear any blank lines
    cleandata = list(filter(None, jc.utils.splitlines(data)))

    if not jc.utils.has_data(data):
        return raw_output

    # linux output
    if cleandata[0].startswith('  File: '):
        output_line = {}
        file_field = ''
        name_lines = []
        in_name = False
        changed = False
        labels = set()

        # stats output contains 8 lines. Blank lines are kept, as they can
        # be part of a file name.
        for line in jc.utils.splitlines(data):
            # line #1
            if line.find('File:') == 2:
                if output_line:  # Reached a new file stat info.
                    if in_name:
                        _check_file_system(name_lines)
                        _join_name(output_line, name_lines)

                    if _linux_record_changed(changed, labels):
                        _warn_changed(len(raw_output), output_line, quiet)

                    raw_output.append(output_line)
                    output_line = {}

                # the name can be only whitespace, so slice after the prefix
                file_field = line[len('  File: '):]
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
                    name_lines.append(line)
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
            if line.startswith('Device:'):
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
            # the permissions line is matched above, so this is the access
            # time. Match the label only: the year can be before 2000.
            if line.startswith('Access: '):
                changed |= _add_label(labels, 'access_time')
                output_line['access_time'] = line[len('Access: '):]
                continue

            # line #6
            if line.startswith('Modify:'):
                changed |= _add_label(labels, 'modify_time')
                line_list = line.split(maxsplit=1)
                output_line['modify_time'] = line_list[1]
                continue

            # line #7
            if line.startswith('Change:'):
                changed |= _add_label(labels, 'change_time')
                line_list = line.split(maxsplit=1)
                output_line['change_time'] = line_list[1]
                continue

            # line #8
            if line.startswith(' Birth:'):
                changed |= _add_label(labels, 'birth_time')
                line_list = line.split(maxsplit=1)
                output_line['birth_time'] = line_list[1]
                continue

        if output_line:
            if in_name:
                _check_file_system(name_lines)
                _join_name(output_line, name_lines)

            if _linux_record_changed(changed, labels):
                _warn_changed(len(raw_output), output_line, quiet)

            raw_output.append(output_line)

    # FreeBSD/OSX output
    else:
        name_lines = {}

        for line in cleandata:
            match = _BSD_STAT_RAW_RE.match(line) or _BSD_STAT_RE.match(line)
            if not match:
                # an error message from stat (e.g. with 2>&1), as in the
                # Linux output: not part of a file name
                if line.startswith('stat: '):
                    continue

                # a line after a record is the rest of a file name that
                # contains a newline
                if not raw_output:
                    raise ParseError('Not stat data')

                idx = len(raw_output) - 1
                name_lines.setdefault(idx, [raw_output[idx]['file']]).append(line)
                continue

            value = match.groups()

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

            raw_output.append(output_line)

        for idx in sorted(name_lines):
            raw_output[idx]['file'] = '\n'.join(name_lines[idx])
            _warn_changed(idx, raw_output[idx], quiet)

    return raw_output if raw else _process(raw_output)
