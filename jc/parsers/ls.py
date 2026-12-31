r"""jc - JSON Convert `ls` and `vdir` command output parser

Options supported:
- `lbaR1Z`
- `--time-style=full-iso`
- `--time-style=long-iso`
- `T` (macOS and BSD)

Block (`b`) and character (`c`) device entries report `major_number` and
`minor_number` instead of `size`, since `ls` prints the device's major and
minor numbers in that column rather than a byte count.

Entries that `ls` cannot stat (e.g. `-????????? ? ? ? ?  ? name`) report
`null` for `links`, `owner`, `group`, `size`, and `date`.

Extended attribute lines (`-@`) and access control list lines (`-e`), which
macOS prints below an entry, are reported in the `extended_attributes` and
`acl` fields of that entry.

A time that `ls` cannot convert to a date is printed as a number of seconds
since the epoch (e.g. `9223372036854775807`). It is reported as is in `date`,
and `epoch` and `epoch_utc` are `null`.

Only symbolic link (`l`) entries have a `link_to` field. The filename is
split at the first ` -> `, so a link whose name contains ` -> ` reports
the rest of its name as part of `link_to`.

`--time-style=iso` is not supported since its date field is a different
width depending on how old each file is, which this parser cannot detect
reliably. Use `--time-style=long-iso` or `--time-style=full-iso` instead.

> Note: The `-b` option of `ls` should be used to correctly parse
> filenames that include newline characters. Since `ls` does not encode
> newlines in filenames when outputting to a pipe it will cause `jc` to see
> multiple files instead of a single file if `-b` is not used. `-l` without
> `-b` handles most of these filenames, but not when only files (no
> directories) are listed, since there is no `total` line to identify the
> output as `ls -l` output. Alternatively, `vdir` can be used, which is the
> same as running `ls -lb`.

> Note: Long listings need the owner and group columns. Listings without
> one or both of them (e.g. `ls -g`, `ls -o`, or `ls -lG` with GNU `ls`)
> raise a `ParseError`. So do long listings with inode numbers or block counts
> (e.g. `ls -li` or `ls -ls`).

The `epoch` calculated timestamp field is naive. (i.e. based on the local
time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is only
available if the timezone field is UTC.

Usage (cli):

    $ ls | jc --ls

or

    $ jc ls

Usage (module):

    import jc
    result = jc.parse('ls', ls_command_output)

Schema:

    [
      {
        "filename":     string,
        "flags":        string,
        "links":        integer,
        "parent":       string,
        "owner":        string,
        "group":        string,
        "file_flags": [              # [0]
                        string
        ],
        "security_context": string,  # [7]
        "size":         integer,
        "size_bytes":   integer,     # [4]
        "major_number": integer,     # [1]
        "minor_number": integer,     # [1]
        "date":         string,
        "epoch":        integer,     # [2]
        "epoch_utc":    integer,     # [3]
        "extended_attributes": [     # [5]
          {
            "name":       string,
            "size":       integer,
            "size_bytes": integer    # [4]
          }
        ],
        "acl": [                     # [6]
                        string
        ]
      }
    ]

    [0] only exists if the file flags column is printed (e.g. `ls -lO`
        on macOS). Empty if the entry has no flags.
    [1] only exists for block (b) and character (c) device entries,
        in place of size. A single device number, as printed on macOS
        (e.g. 0x3000002), is split into both numbers.
    [2] naive timestamp if date field exists and can be converted.
    [3] timezone aware timestamp if date field is in UTC and can
        be converted.
    [4] only exists if the size is printed with a unit (e.g. `ls -lh`),
        since `size` is then only the number before it. This is not the
        exact size, since `ls` rounds it. M and larger units are read as
        powers of 1024, so the value is too high if `--si` is used.
    [5] only exists if extended attributes are printed below the entry
        (`ls -l@` on macOS). size_bytes only exists as described in [4].
    [6] only exists if an access control list is printed below the entry
        (`ls -le` on macOS)
    [7] only exists if the security context column is printed (`ls -lZ` on
        Linux). Null if the entry has no security context.

Examples:

    $ ls /usr/bin | jc --ls -p
    [
      {
        "filename": "apropos"
      },
      {
        "filename": "arch"
      },
      ...
    ]

    $ ls -l /usr/bin | jc --ls -p
    [
      {
        "filename": "apropos",
        "link_to": "whatis",
        "flags": "lrwxrwxrwx.",
        "links": 1,
        "owner": "root",
        "group": "root",
        "size": 6,
        "date": "Aug 15 10:53"
      },
      {
        "filename": "ar",
        "flags": "-rwxr-xr-x.",
        "links": 1,
        "owner": "root",
        "group": "root",
        "size": 62744,
        "date": "Aug 8 16:14"
      },
      ...
    ]

    $ ls -l /usr/bin | jc --ls -p -r
    [
      {
        "filename": "apropos",
        "link_to": "whatis",
        "flags": "lrwxrwxrwx.",
        "links": "1",
        "owner": "root",
        "group": "root",
        "size": "6",
        "date": "Aug 15 10:53"
      },
      {
        "filename": "arch",
        "flags": "-rwxr-xr-x.",
        "links": "1",
        "owner": "root",
        "group": "root",
        "size": "33080",
        "date": "Aug 19 23:25"
      },
      ...
    ]

    $ ls -l /dev | jc --ls -p
    [
      {
        "filename": "null",
        "flags": "crw-rw-rw-",
        "links": 1,
        "owner": "root",
        "group": "root",
        "major_number": 1,
        "minor_number": 3,
        "date": "Sep 16 08:00"
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError

_MISSING_COLUMN_MSG = 'Long listings need the owner and group columns: use ls -l without -g, -o, or -G'
_COUNT_COLUMN_MSG = 'Long listings with inode numbers or block counts are not supported: use ls -l without -i or -s'

_PERM_RE = re.compile(r'[-dclpsbDCMnP?](([-r][-w][-xsS]){2}([-r][-w][-xtT])|\?{9})[+]?')
# entries `ls` cannot stat print '?' for the permissions and every field
_NO_STAT_RE = re.compile(r'[-dclpsbDCMnP?]\?{9}')
# the block count can have a decimal point, digit grouping, and a unit
# (e.g. 'total 4.0K' with -h or 'total 12MiB' with --block-size=MiB).
# FreeBSD prints a space before the unit (e.g. 'total 2.9 MB'), and BusyBox
# pads the value with spaces (e.g. 'total 20K    ')
_TOTAL_RE = re.compile(r"total [0-9]+([.,'\u2019\u00a0\u202f][0-9]+)*(?: ?[kKMGTPEZYRQ]?(?:iB|B)|[kKMGTPEZYRQ])? *\Z")
# an entry that starts with a block count (-s) or an inode number (-i)
_COUNT_FIRST_RE = re.compile(r"[ ]*[0-9]+([.,'\u2019\u00a0\u202f][0-9]+)*[kKMGTPEZYRQ]?(iB|B)? ")
# the block count and inode number columns before the permissions in a long
# listing (`ls -ls`, `ls -li`, or both). They are '?' if `ls` cannot stat the entry
_COUNT_COLUMNS_RE = re.compile(r'(?:' + _COUNT_FIRST_RE.pattern + r'|[ ]*\? ){1,2}[ ]*(?=' + _PERM_RE.pattern + r')')
_LONG_ISO_DATE_RE = re.compile(r'^-?\d{3,}-\d{2}-\d{2}$')
_LONG_ISO_TIME_RE = re.compile(r'^\d{2}:\d{2}$')
# the time and year that `ls -lT` prints on macOS and BSD (e.g. the end of
# 'Dec 26 05:20:00 2020')
_FULL_TIME_RE = re.compile(r'^\d{2}:\d{2}:\d{2}$')
_YEAR_RE = re.compile(r'^-?\d{4,}$')
# the default date formats, which have either a time or a year (e.g.
# 'Dec 6 05:20' or 'Dec 6 2020'), and the same with the day first (e.g. in the
# en_GB locale on macOS)
_DEFAULT_DATE_RE = re.compile(r'[a-zA-Z]{3}\s{1,2}\d{1,2}\s{1,2}[0-9:]{4,5}(?!\d?:)')
_DAY_FIRST_DATE_RE = re.compile(r'\d{1,2} [a-zA-Z]{3} (?:\d{2}:\d{2}|\d{4})\Z')
# a time `ls` cannot convert to a date (the year does not fit in an int) is
# printed as a number of seconds, which then has at least 17 digits. It
# follows the size, or the major and minor numbers of a device entry
_SECONDS_DATE_RE = re.compile(r'(?:[^ \t]+[ \t]+){5}-?\d{17,}(?:[ \t]|$)')
_SECONDS_DATE_DEVICE_RE = re.compile(r'(?:[^ \t]+[ \t]+){6}-?\d{17,}(?:[ \t]|$)')
# the file flags column that `ls -O` prints between the group and the size.
# Only known flag names are accepted, so that a group name containing a space
# is not read as this column
_FILE_FLAG = (r'(?:arch|compressed|dataless|datavault|hidden|nodump|opaque|restricted'
              r'|sappnd|schg|sunlnk|uappnd|uarch|uchg|uunlnk|offline|rdonly|reparse'
              r'|snapshot|sparse|system)')
_FILE_FLAGS_RE = re.compile(
    r'((?:[^ \t]+[ \t]+){4})(-|' + _FILE_FLAG + r'(?:,' + _FILE_FLAG + r')*)[ \t]+(?=[0-9?])'
)
# the security context column that GNU `ls -Z` prints between the group and the
# size: an SELinux context, or `?` if there is none
_CONTEXT_RE = re.compile(
    r'((?:[^ \t]+[ \t]+){4})(\?|[^ \t:]+:[^ \t:]+:[^ \t]+)[ \t]+(?=[0-9])'
)
# the same for an entry `ls` cannot stat. Its fields are all `?`, and the size
# (after the context) is followed by the padding of the date column
_CONTEXT_NO_STAT_RE = re.compile(r'(.\?{9}(?:[ ]+\?){3}[ ]+)(\?)[ ]+(?=\?[ ]{2,}\?[ ])')
# macOS prints a device number as one hex value, and as `0` if it is zero
_SINGLE_DEVICE_RE = re.compile(r'([bc](?:[^ \t]+[ \t]+){4})(0(?:x[0-9a-fA-F]+)?)(?=[ \t])')
# extended attribute (`ls -l@`) and access control list (`ls -le`) lines that
# macOS prints below an entry
_XATTR_LINE_RE = re.compile(r'\t(.*)\t *([0-9][^ \t]*) ?\Z')
_ACL_LINE_RE = re.compile(r' [0-9]+: (.+ (?:allow|deny)(?: .*)?)\Z')

# a size with a unit, as printed with -h, --si or --block-size
_SIZE_UNIT_RE = re.compile(r'([0-9]+)(?:[.,]([0-9]))?([kKMGTPEZY](?:i?B)?|B)\Z')

# parts of a date that starts one or two fields early because the owner or
# group column is missing (see _is_missing_column)
_DAY_RE = re.compile(r'\d{1,2}\Z')
_TIME_OR_YEAR_RE = re.compile(r'\d{1,2}:\d{2}|-?\d{4,}\Z')
_ISO_DATE_OR_TIME_RE = re.compile(r'-?\d{3,}-\d{2}-\d{2}\Z|\d{1,2}:\d{2}')
_NO_DIGIT_RE = re.compile(r'\D+\Z')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.17'
    description = '`ls` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['ls', 'vdir']
    tags = ['command']


__version__ = info.version


def _detect_date_width(sample_line):
    """
    Return the number of whitespace-separated tokens that make up the
    date field: 2 for --time-style=long-iso ("2024-08-15 10:53"), 4 for
    -T on macOS and BSD ("Aug 15 10:53:00 2024"), and 3 for the default
    and --time-style=full-iso formats. `sample_line` must be a data line
    that matches _PERM_RE and not _NO_STAT_RE, and its date must not be a
    number of seconds (see _SECONDS_DATE_RE).
    """
    device = sample_line[0] in ('b', 'c')
    tokens = sample_line.split()
    start = 6 if device else 5

    if len(tokens) > start + 1 \
       and _LONG_ISO_DATE_RE.match(tokens[start]) \
       and _LONG_ISO_TIME_RE.match(tokens[start + 1]):
        return 2

    if len(tokens) > start + 3 \
       and _FULL_TIME_RE.match(tokens[start + 2]) \
       and _YEAR_RE.match(tokens[start + 3]):
        return 4

    return 3


def _size_to_bytes(size):
    """
    Return the number of bytes for a size that is printed with a unit
    (e.g. '1.5K'), or None if there is no unit. A single letter is a power
    of 1024, except for the lowercase 'k', which only --si prints.
    """
    match = _SIZE_UNIT_RE.match(size or '')

    if not match:
        return None

    whole, tenths, unit = match.groups()
    return jc.utils.convert_size_to_int(f'{whole}.{tenths or 0}{unit}', posix_mode=unit != 'k')


def _normalize_entry(line):
    """
    Return an `ls -l` entry line with the columns that only some versions or
    options print changed to the common format, the file flags, and the
    security context. The file flags and security context columns are removed
    from the line (the value is None if there is no such column), and a single
    device number is changed to `major, minor`.
    """
    file_flags = None
    security_context = None
    match = _FILE_FLAGS_RE.match(line)

    if match:
        file_flags = match.group(2)
        line = match.group(1) + line[match.end():]

    match = None

    # most lines have no context: a time and an SELinux context have at least
    # three colons
    if line.count(':') > 2:
        match = _CONTEXT_RE.match(line)

    if not match and '?' in line:
        match = _CONTEXT_RE.match(line) or _CONTEXT_NO_STAT_RE.match(line)

    if match:
        security_context = match.group(2)
        line = match.group(1) + line[match.end():]

    match = _SINGLE_DEVICE_RE.match(line)

    if match:
        number = int(match.group(2), 16)
        line = f'{match.group(1)}{number >> 24}, {number & 0xffffff}{line[match.end():]}'

    return line, file_flags, security_context


def _split_entry(line, field_count):
    """
    Split an `ls -l` entry line into its first `field_count` fields,
    which are separated by runs of spaces, and the filename. `ls` prints
    exactly one space between the date and the filename, so the filename
    is the rest of the line after that space and keeps any leading or
    trailing whitespace. The filename is None if the line ends after the
    last field.
    """
    fields = []
    pos = 0
    length = len(line)

    while len(fields) < field_count:
        while pos < length and line[pos] in ' \t':
            pos += 1

        if pos == length:
            break

        start = pos
        while pos < length and line[pos] not in ' \t':
            pos += 1

        fields.append(line[start:pos])

    filename = line[pos + 1:] if pos < length else None
    return fields, filename


def _is_missing_column(fields, date_start):
    """
    Return True if the date of an `ls -l` entry starts one or two fields
    before `date_start`, its index in `fields` (as returned by
    _split_entry), because the owner or group column is missing (e.g. `ls
    -g` or `ls -o`). The size field then holds an ISO date or a time, or
    the time or year follows the day where a correct line has the month or
    the day ('Dec 28 19:27' or '28 Dec 19:27').
    """
    field_count = len(fields)

    if field_count <= date_start:
        return False

    size = fields[date_start - 1]
    first = fields[date_start]

    if _ISO_DATE_OR_TIME_RE.match(size):
        return True

    # two columns missing
    if _DAY_RE.match(size) and _TIME_OR_YEAR_RE.match(first):
        return True

    if field_count == date_start + 1 or not _TIME_OR_YEAR_RE.match(fields[date_start + 1]):
        return False

    # one column missing: 'Dec 28 19:27' or '28 Dec 19:27' starts at the size
    return bool(_DAY_RE.match(first) or (_DAY_RE.match(size) and _NO_DIGIT_RE.match(first)))


def _is_total(line):
    """
    Return True if the whole line is a 'total 1234' block count line. A
    filename that only starts like one (e.g. 'total 1.php') is not.
    """
    return bool(_TOTAL_RE.match(line))


def _is_section_header(line, prev_line, next_line):
    """
    Return True if `line` is a directory header ("name:") printed for
    globs and -R. `ls` only prints a header as the first line or after a
    blank line. A first line that looks like an entry line must also be
    followed by a 'total 1234' line, since an entry line for a filename
    ending in ':' can be followed by a blank line or the end of the
    output. After a blank line `ls` prints a header and not an entry
    line, so there a header that looks like an entry line can also be
    followed by a blank line or the end of the output: macOS prints no
    'total' line for an empty directory. (Without -b, the entry line
    after a filename that ends in a newline also follows a blank line.
    It is only read as a header if it ends in ':' and is followed by a
    blank line or the end of the output.) `prev_line` and `next_line`
    are None at the start and end of the output.
    """
    if not line.endswith(':'):
        return False

    if prev_line is not None and prev_line != '':
        return False

    if next_line is not None and _is_total(next_line):
        return True

    # header of an empty directory on macOS: no 'total' line follows
    if prev_line is not None and (next_line is None or next_line == ''):
        return True

    return not _PERM_RE.match(line)


def _is_attribute_line(line, entry):
    """
    Return True if `line` is an extended attribute or access control list
    line that belongs to `entry`, the last entry line before it (or None).
    `ls` marks an entry that has extended attributes with '@' after the
    permissions, and one that only has an access control list with '+'.
    Without the mark, the line is part of a filename with newlines.
    """
    mark = entry[10:11] if entry else ''

    if mark == '@' and _XATTR_LINE_RE.match(line):
        return True

    return mark in ('@', '+') and bool(_ACL_LINE_RE.match(line))


def _add_attribute_line(line, output_line):
    """
    Add the data of an extended attribute or access control list line (see
    _is_attribute_line) to `output_line`, the raw output of its entry.
    """
    match = _XATTR_LINE_RE.match(line)

    if match:
        attribute = {'name': match.group(1), 'size': match.group(2)}
        output_line.setdefault('extended_attributes', []).append(attribute)
    else:
        output_line.setdefault('acl', []).append(_ACL_LINE_RE.match(line).group(1))


def _process_sizes(entry):
    """
    Convert the `size` of an entry or extended attribute to an integer, and
    add `size_bytes` if it is printed with a unit.
    """
    size_bytes = _size_to_bytes(entry.get('size'))

    if 'size' in entry:
        entry['size'] = jc.utils.convert_to_int(entry['size'])

    if size_bytes is not None:
        entry['size_bytes'] = size_bytes


def _process_date(entry):
    """
    Add the `epoch` and `epoch_utc` fields of a date that is not in the
    default format. The default formats have no epoch, and trying to convert
    them is slow.
    """
    date = entry.get('date')

    if date is None or _DEFAULT_DATE_RE.match(date):
        return

    if _DAY_FIRST_DATE_RE.match(date):
        entry['epoch'] = None
        entry['epoch_utc'] = None
        return

    ts = jc.utils.timestamp(date, format_hint=(7200, 7100, 7110))
    entry['epoch'] = ts.naive
    entry['epoch_utc'] = ts.utc


def _is_cut_line(line, prev_line, last_entry):
    """
    Return True if `line`, the last line of output that does not end with
    a newline, looks like the start of a line that `ls` was stopped in: a
    directory header (after a blank line), the permissions of an entry, or
    an attribute line. Any other text is the rest of a filename with
    newlines, since a program that runs `ls` can remove the newline at the
    end of complete output.
    """
    if prev_line == '':
        return True

    if len(line) < 10 and _PERM_RE.match(line.ljust(10, '-')):
        return True

    mark = last_entry[10:11] if last_entry else ''
    return mark in ('@', '+') and line[0] in '\t '


def _all_entries_long(linedata, start):
    """
    Return True if every entry line from `start` on matches the `ls -l`
    permissions pattern. Blank lines, directory headers, and 'total 1234'
    lines directly after a header are not entry lines, and neither are the
    attribute lines below an entry.
    """
    after_header = False
    last_entry = None
    line_count = len(linedata)

    for i in range(start, line_count):
        line = linedata[i]
        prev_line = linedata[i - 1] if i > 0 else None
        next_line = linedata[i + 1] if i + 1 < line_count else None

        if line == '':
            after_header = False
            continue

        if _is_section_header(line, prev_line, next_line):
            after_header = True
            continue

        if after_header and _is_total(line):
            after_header = False
            continue

        after_header = False

        if _is_attribute_line(line, last_entry):
            continue

        if not _PERM_RE.match(line):
            return False

        last_entry = line

    return True


def _skip_empty_dirs(linedata, start, parent, has_total):
    """
    Skip the empty directories at the top of a listing (e.g. `ls -l dir1
    dir2` where dir1 is empty). An empty directory has no entry lines:
    its header (and 'total 1234' line) is followed by a blank line and
    the next header. `start`, `parent`, and `has_total` describe the
    first directory: the index of the line after its header and 'total
    1234' line, its name, and if it has a 'total 1234' line. Return the
    same values for the first directory that is not empty, or for the
    last directory if all are.
    """
    line_count = len(linedata)

    while start + 1 < line_count and linedata[start] == '':
        header = linedata[start + 1]
        after_header = linedata[start + 2] if start + 2 < line_count else None

        if not _is_section_header(header, '', after_header):
            break

        parent = header[:-1]
        start += 2
        has_total = after_header is not None and _is_total(after_header)

        if has_total:
            start += 1

    return start, parent, has_total


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'links', 'major_number', 'minor_number'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

        _process_sizes(entry)

        for attribute in entry.get('extended_attributes', []):
            _process_sizes(attribute)

        if 'file_flags' in entry:
            entry['file_flags'] = [] if entry['file_flags'] == '-' else entry['file_flags'].split(',')

        if entry.get('security_context') == '?':
            entry['security_context'] = None

        _process_date(entry)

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
    warned = False
    parent = ''
    next_is_parent = False
    new_section = False

    linedata = jc.utils.splitlines(data)

    if jc.utils.has_data(data):

        start = 0
        line_count = len(linedata)
        has_total = False

        # Look for parent line if glob or -R is used. Otherwise skip the
        # first line if it is a 'total 1234' line
        first_next = linedata[1] if line_count > 1 else None
        if _is_section_header(linedata[0], None, first_next):
            parent = linedata[0][:-1]
            start = 1
            # Skip following total line if it exists
            if first_next is not None and _is_total(first_next):
                start = 2
                has_total = True
        elif _is_total(linedata[0]):
            start = 1
            has_total = True

        # An empty directory has no entry lines, so the first directory
        # that has entries decides the format (e.g. 'ls -l dir1 dir2'
        # where dir1 is empty). Plain 'ls' output is still parsed from
        # `start`, since the lines skipped here can be filenames there
        long_start, long_parent, long_total = start, parent, has_total
        if parent:
            long_start, long_parent, long_total = _skip_empty_dirs(linedata, start, parent, has_total)

        # Check if -l was used to parse extra data. Without a leading
        # 'total 1234' line (e.g. 'ls -l file1 file2') every entry must
        # look like an 'ls -l' line, since a plain 'ls' filename can too
        if long_start < line_count:
            long_format = _PERM_RE.match(linedata[long_start]) \
                and (long_total or _all_entries_long(linedata, long_start))
        else:
            # only empty directories. 'ls -l' prints a 'total 1234' line
            # for each of them, so if the first one has it there are no
            # entries. Otherwise these lines are plain 'ls' filenames
            long_format = has_total

        if not long_format and long_start < line_count and _COUNT_COLUMNS_RE.match(linedata[long_start]):
            counts = [_COUNT_COLUMNS_RE.match(line) for line in linedata]
            entries = [line[count.end():] if count else line for line, count in zip(linedata, counts)]

            if long_total or _all_entries_long(entries, long_start):
                raise ParseError(_COUNT_COLUMN_MSG)

        if long_format:
            start = long_start
            parent = long_parent

            # date field width is detected once for the whole listing
            # from the first entry line: 3 tokens for the default and
            # --time-style=full-iso formats, 2 for --time-style=long-iso,
            # 4 for -T on macOS and BSD (see _detect_date_width)
            date_width = None
            missing_column = None

            # extra lines of a filename with newlines are collected here and
            # joined onto the last entry once, when the entry is complete
            filename_extra = []

            # last entry line, to recognize the attribute lines below it
            last_entry = None

            for i in range(start, line_count):
                entry = linedata[i]
                prev_line = linedata[i - 1] if i > 0 else None
                next_line = linedata[i + 1] if i + 1 < line_count else None
                output_line = {}

                if _is_section_header(entry, prev_line, next_line):
                    parent = entry[:-1]
                    new_section = True

                    # the blank line before the header is not part of the
                    # previous filename. It is only in filename_extra if it
                    # was collected there (macOS prints no 'total' line for
                    # an empty directory, so that blank line is skipped)
                    if filename_extra and filename_extra[-1] == '' and prev_line == '':
                        filename_extra.pop()

                    if raw_output and filename_extra:
                        raw_output[-1]['filename'] += '\n' + '\n'.join(filename_extra)

                    filename_extra = []
                    continue

                # 'total 1234' is only printed directly after a parent line
                if new_section and _is_total(entry):
                    new_section = False
                    continue

                # fix for OSX - doesn't print 'total xx' line if empty directory
                if new_section and entry == '':
                    new_section = False
                    continue

                if _is_attribute_line(entry, last_entry):
                    _add_attribute_line(entry, raw_output[-1])
                    continue

                # fixup for filenames with newlines
                if not new_section \
                   and not _PERM_RE.match(entry):
                    # a killed ls can stop anywhere in the final line,
                    # including inside the permissions or a directory
                    # header. That line is not part of the previous filename
                    if next_line is None and not data.endswith('\n') \
                       and _is_cut_line(entry, prev_line, last_entry):
                        if filename_extra and filename_extra[-1] == '' and prev_line == '':
                            filename_extra.pop()
                        continue
                    if not raw_output:
                        raise IndexError('list index out of range')
                    filename_extra.append(entry)
                    continue

                new_section = False
                last_entry = entry
                entry, file_flags, security_context = _normalize_entry(entry)

                # entries `ls` cannot stat have a single '?' in each field
                # and no link target
                no_stat = bool(_NO_STAT_RE.match(entry))

                # block (b) and character (c) device entries report
                # major,minor instead of a size, which takes one extra
                # whitespace-separated token
                device = entry[0] in ('b', 'c') and not no_stat
                size_width = 2 if device else 1

                # a date printed as a number of seconds is a single token,
                # like the '?' of an entry `ls` cannot stat, and does not show
                # the date format of the listing
                seconds_date_re = _SECONDS_DATE_DEVICE_RE if device else _SECONDS_DATE_RE
                single_token_date = no_stat or bool(seconds_date_re.match(entry))

                if date_width is None and not single_token_date:
                    date_width = _detect_date_width(entry)

                entry_date_width = 1 if single_token_date else date_width
                fixed_width = 4 + size_width + entry_date_width

                parsed_line, filename = _split_entry(entry, fixed_width)

                # all entry lines of a listing have the same columns, so the
                # first one with a date shows if the owner or group is missing
                if missing_column is None and not single_token_date:
                    missing_column = _is_missing_column(parsed_line, 4 + size_width)

                if missing_column:
                    raise ParseError(_MISSING_COLUMN_MSG)

                # a line that has too few fields, or no filename on the last
                # line, is either a truncated last line or the continuation of
                # a filename containing a newline. A killed ls stops mid-line
                # without a trailing newline, while complete output always
                # ends with one: only skip such a line at the end of input
                # that does not end with a newline. Otherwise it belongs to
                # the previous filename, as other non-entry lines do.
                if len(parsed_line) < fixed_width \
                   or (not filename and next_line is None):
                    if next_line is None and not data.endswith('\n'):
                        continue
                    if not raw_output:
                        raise IndexError('list index out of range')
                    filename_extra.append(entry)
                    continue

                # split filenames and links
                if filename is None:
                    # in case of filenames starting with a newline character
                    filename_field = ['']
                elif entry[0] == 'l' and not no_stat:
                    # only symbolic links print ' -> target'. A link name that
                    # contains ' -> ' is ambiguous, so split at the first one
                    filename_field = filename.split(' -> ', 1)
                else:
                    filename_field = [filename]

                # create list of dictionaries
                output_line['filename'] = filename_field[0]

                if len(filename_field) > 1:
                    output_line['link_to'] = filename_field[1]

                if parent:
                    output_line['parent'] = parent

                output_line['flags'] = parsed_line[0]
                output_line['links'] = parsed_line[1]
                output_line['owner'] = parsed_line[2]
                output_line['group'] = parsed_line[3]

                if file_flags is not None:
                    output_line['file_flags'] = file_flags

                if security_context is not None:
                    output_line['security_context'] = security_context

                if device:
                    output_line['major_number'] = parsed_line[4].rstrip(',')
                    output_line['minor_number'] = parsed_line[5]
                else:
                    output_line['size'] = parsed_line[4]

                date_start = 4 + size_width
                output_line['date'] = ' '.join(parsed_line[date_start:date_start + entry_date_width])

                if no_stat:
                    for key in ('links', 'owner', 'group', 'size', 'date'):
                        output_line[key] = None

                if filename_extra:
                    raw_output[-1]['filename'] += '\n' + '\n'.join(filename_extra)
                    filename_extra = []

                raw_output.append(output_line)

            if filename_extra:
                raw_output[-1]['filename'] += '\n' + '\n'.join(filename_extra)
        else:
            # plain `ls` does not print a 'total 1234' line, so the line
            # skipped above is a filename if another filename follows it.
            # `ls -s` and `ls -i` (not supported) print a 'total' line too,
            # and their entries start with a number.
            if has_total and start < line_count and linedata[start] != '' \
                    and not _COUNT_FIRST_RE.match(linedata[start]):
                start -= 1

            for entry in linedata[start:]:
                output_line = {}

                if entry == '':
                    next_is_parent = True
                    continue

                if next_is_parent and entry.endswith(':'):
                    parent = entry[:-1]
                    next_is_parent = False
                    continue

                if not quiet and next_is_parent and not entry.endswith(':') and not warned:
                    jc.utils.warning_message(['Newline characters detected. Filenames probably corrupted. Use ls -l or -b instead.'])
                    warned = True

                output_line['filename'] = entry

                if parent:
                    output_line['parent'] = parent

                raw_output.append(output_line)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
