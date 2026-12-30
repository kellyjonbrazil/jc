r"""jc - JSON Convert `df` command output parser

Values are normalized to bytes when using `df -h`.

> Note: `df -h` and `df -H` print the same layout. The sizes of GNU `df -H`
> (`--si`), and of FreeBSD `df -h` when none has the unit `K`, are read
> with the wrong base and are off by up to 7%.

Usage (cli):

    $ df | jc --df

or

    $ jc df

Usage (module):

    import jc
    result = jc.parse('df', df_command_output)

Schema:

    [
      {
        "filesystem":        string,
        "size":              integer,
        "1k_blocks":         integer,
        "512_blocks":        integer,
        "used":              integer,
        "available":         integer,
        "capacity_percent":  integer,
        "inodes":            integer,
        "ifree":             integer,
        "iused":             integer,
        "use_percent":       integer,
        "iused_percent":     integer/null,
        "iuse%":             string,          # [0]
        "mounted_on":        string
      }
    ]

    [0] only for `df -i` on Linux. Use iused_percent instead

Examples:

    $ df | jc --df -p
    [
      {
        "filesystem": "devtmpfs",
        "1k_blocks": 1918820,
        "used": 0,
        "available": 1918820,
        "use_percent": 0,
        "mounted_on": "/dev"
      },
      {
        "filesystem": "tmpfs",
        "1k_blocks": 1930668,
        "used": 0,
        "available": 1930668,
        "use_percent": 0,
        "mounted_on": "/dev/shm"
      },
      {
        "filesystem": "tmpfs",
        "1k_blocks": 1930668,
        "used": 11800,
        "available": 1918868,
        "use_percent": 1,
        "mounted_on": "/run"
      },
      ...
    ]

    $ df | jc --df -p -r
    [
      {
        "filesystem": "devtmpfs",
        "1k_blocks": "1918820",
        "used": "0",
        "available": "1918820",
        "use_percent": "0%",
        "mounted_on": "/dev"
      },
      {
        "filesystem": "tmpfs",
        "1k_blocks": "1930668",
        "used": "0",
        "available": "1930668",
        "use_percent": "0%",
        "mounted_on": "/dev/shm"
      },
      {
        "filesystem": "tmpfs",
        "1k_blocks": "1930668",
        "used": "11800",
        "available": "1918868",
        "use_percent": "1%",
        "mounted_on": "/run"
      },
      ...
    ]
"""
import re
import hashlib
import jc.utils
import jc.parsers.universal


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '2.6'
    description = '`df` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    magic_commands = ['df']
    tags = ['command']


__version__ = info.version

_BSD_KILO_SIZE = re.compile(r'[0-9]+(?:\.[0-9]+)?K')


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema:
    """
    int_list = {'use_percent', 'capacity_percent', 'inodes', 'ifree', 'iused', 'iused_percent'}
    size_list = {'size', 'used', 'available'}
    inode_list = {'inodes', 'ifree', 'iused'}
    posix_mode = False

    # FreeBSD `df -h` prints powers of 1024 with the units `B K M G` and
    # `df -H` powers of 1000 with `B k M G`, under the same header. Only
    # `df -h` prints a size with the unit `K`. (macOS `df -h` prints `Ki`)
    bsd_binary = any(
        'avail' in entry and 'capacity' in entry
        and any(_BSD_KILO_SIZE.fullmatch(entry.get(key) or '') for key in ('size', 'used', 'avail'))
        for entry in proc_data
    )

    for entry in proc_data:
        # BusyBox `df -P` has `Available` and `Capacity` columns and, like
        # BusyBox `df -h`, prints the sizes of `-h` in powers of 1024. BSD and
        # macOS `df` print `Avail`.
        if 'available' in entry and 'capacity' in entry:
            posix_mode = True

        if 'avail' in entry:
            entry['available'] = entry.pop('avail')

        if 'use%' in entry:
            entry['use_percent'] = entry.pop('use%')
            posix_mode = True

        # GNU `df -i` has an `IUse%` column instead of `Use%`
        if 'iuse%' in entry:
            # keep `iuse%`, which was the only field for this value before 1.27.2
            entry['iused_percent'] = entry['iuse%']
            posix_mode = True

        if 'capacity' in entry:
            entry['capacity_percent'] = entry.pop('capacity')

        if '%iused' in entry:
            entry['iused_percent'] = entry.pop('%iused')

        # change any entry for key with '_blocks' in the name to int
        for k in entry:
            if '_blocks' in str(k):
                entry[k] = jc.utils.convert_to_int(entry[k])

        # remove percent sign from 'use_percent', 'capacity_percent', and 'iused_percent'
        # a row shorter than the header leaves the trailing fields as None
        if entry.get('use_percent') is not None:
            entry['use_percent'] = entry['use_percent'].rstrip('%')

        if entry.get('capacity_percent') is not None:
            entry['capacity_percent'] = entry['capacity_percent'].rstrip('%')

        if entry.get('iused_percent') is not None:
            entry['iused_percent'] = entry['iused_percent'].rstrip('%')

        # parse the size, used, and available fields to bytes
        for key in entry:
            if key in size_list and entry[key] is not None:
                entry[key] = jc.utils.convert_size_to_int(entry[key], posix_mode=posix_mode or bsd_binary)

        # inode counts have a unit suffix with `df -ih`: powers of 1024 for
        # GNU df and powers of 1000 for BSD and macOS. Counts without a
        # suffix are converted with the integers below.
        for key in inode_list:
            if entry.get(key) and entry[key][-1].isalpha():
                entry[key] = jc.utils.convert_size_to_int(entry[key], posix_mode=posix_mode)

        # convert integers
        for key in entry:
            if key in int_list and entry[key] is not None and not isinstance(entry[key], int):
                entry[key] = jc.utils.convert_to_int(entry[key])

    return proc_data


def _filesystem_col_len(header):
    """
    Returns the length of the filesystem column, derived from the header.
    """
    space_count = 0
    for char in header[10:]:
        if char == ' ':
            space_count += 1
            continue

        break

    return space_count + 9


_PERCENT_CELL = re.compile(r'[0-9]+%|-')
_VALUE_CELL = re.compile(r'-?[0-9][0-9.,]*[A-Za-z]{0,2}%?|-')


def _display_width(text):
    """
    Returns the number of display cells of the text, measured the same way
    jc.parsers.universal.sparse_table_parse() measures the rows.
    """
    return sum(jc.utils.char_width(char) for char in text)


def _filesystem_field(columns, line):
    """
    Returns the filesystem field of a row. The field can contain blanks, so
    its end is found from the percent value that is followed by the mount
    point: going left from there, each column up to the filesystem column
    has one word. If there is no such pair, the field is the first word.
    """
    words = list(re.finditer(r'[^ \t]+', line))

    if columns[0] == 'filesystem' and columns[-1] == 'mounted_on':
        # number of columns between the filesystem and the mount point
        num_values = len(columns) - 2

        for idx in range(num_values, len(words) - 1):
            if _PERCENT_CELL.fullmatch(words[idx].group()) and words[idx + 1].group().startswith('/'):
                return line[words[0].start():words[idx - num_values].end()]

    return words[0].group()


def _long_filesystem_hash(filesystem_col_len, columns, line):
    """
    Returns truncated hash and value of the filesystem field if it is too
    long for the column.
    """
    filesystem_field = _filesystem_field(columns, line)

    # return the hash and value if the field data is wider than the column
    if _display_width(filesystem_field) > filesystem_col_len:
        truncated_hash = hashlib.sha256(filesystem_field.encode('utf-8')).hexdigest()[:filesystem_col_len]
        return truncated_hash, filesystem_field

    return None, None


def _split_row(columns, line, mount_offset=None):
    """
    Returns the fields of a row, or None if it can't be split without the
    column positions. The filesystem and the mount point can contain blanks,
    so the fields are found from the percent value that is followed by the
    mount point: each column between them has one word. If a row has more
    than one such pair, the one whose mount point starts below the header
    of its column is used.
    """
    if columns[0] != 'filesystem' or columns[-1] != 'mounted_on':
        return None

    # number of columns between the filesystem and the mount point
    num_values = len(columns) - 2
    words = list(re.finditer(r'[^ \t]+', line))
    found = []

    for idx in range(num_values, len(words) - 1):
        if _PERCENT_CELL.fullmatch(words[idx].group()) and words[idx + 1].group().startswith('/'):
            found.append(idx)

    if not found:
        return None

    idx = found[0]

    if len(found) > 1 and mount_offset is not None:
        for candidate in found:
            if _display_width(line[:words[candidate + 1].start()]) == mount_offset:
                idx = candidate
                break

    values = [word.group() for word in words[idx - num_values + 1:idx + 1]]

    # a blank column would move a word of the filesystem here
    if not all(_VALUE_CELL.fullmatch(value) for column, value in zip(columns[1:], values)
               if column != 'type'):
        return None

    filesystem = line[words[0].start():words[idx - num_values].end()]
    return [filesystem] + values + [line[words[idx + 1].start():].rstrip(' \t')]


def _join_wrapped_rows(columns, lines, mount_offset=None):
    """
    Join the rows that BusyBox and older versions of GNU df print on two
    lines: a long filesystem, and the values on the next, indented line.
    """
    rows = []
    for line in lines:
        if rows and line[0] in ' \t' and rows[-1][0] not in ' \t' \
                and not _split_row(columns, rows[-1], mount_offset):
            joined = f'{rows[-1]} {line}'
            if _split_row(columns, joined, mount_offset):
                rows[-1] = joined
                continue

        rows.append(line)

    return rows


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

    # remove blank and whitespace-only lines
    cleandata = [x for x in jc.utils.splitlines(data) if x.strip()]

    fix_data = []
    raw_output = []
    filesystem_values = []

    if jc.utils.has_data(data):

        # fix headers
        cleandata[0] = cleandata[0].lower()
        cleandata[0] = cleandata[0].replace('-', '_')
        cleandata[0] = cleandata[0].replace('mounted on', 'mounted_on')

        # fix long filesystem data in some older versions of df
        header = cleandata[0]
        fix_data.append(header)
        filesystem_col_len = _filesystem_col_len(header)
        columns = header.split()
        mount_offset = None
        if 'mounted_on' in header:
            mount_offset = _display_width(header[:header.index('mounted_on')])

        rows = _join_wrapped_rows(columns, cleandata[1:], mount_offset)
        split_rows = [_split_row(columns, row, mount_offset) for row in rows]

        # rows that can't be split (e.g. with blank columns) are cut at the
        # positions of the header
        for line, fields in zip(rows, split_rows):
            if fields:
                continue

            field_hash, field_value = _long_filesystem_hash(filesystem_col_len, columns, line)
            if field_hash:
                # the placeholder fills the column so the rest of the row stays in place
                newline = line.replace(field_value, field_hash.ljust(filesystem_col_len), 1)
                fix_data.append(newline)
                filesystem_values.append(field_value)
            else:
                fix_data.append(line)
                filesystem_values.append(None)

        # parse the data
        sparse_output = jc.parsers.universal.sparse_table_parse(fix_data)

        # replace placeholders with the real values to fix long filesystem
        # data in some older versions of df. Each value goes back only into
        # the row it came from.
        for item, field_value in zip(sparse_output, filesystem_values):
            if field_value is not None and 'filesystem' in item:
                item['filesystem'] = field_value

        sparse_rows = iter(sparse_output)
        raw_output = [
            dict(zip(columns, fields)) if fields else next(sparse_rows)
            for fields in split_rows
        ]

    return raw_output if raw else _process(raw_output)
