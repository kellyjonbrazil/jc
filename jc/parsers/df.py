r"""jc - JSON Convert `df` command output parser

Values are normalized to bytes when using `df -h`.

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
        "ifree":             integer,
        "iused":             integer,
        "use_percent":       integer,
        "iused_percent":     integer,
        "mounted_on":        string
      }
    ]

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
    version = '2.5'
    description = '`df` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    magic_commands = ['df']
    tags = ['command']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema:
    """
    int_list = {'use_percent', 'capacity_percent', 'ifree', 'iused', 'iused_percent'}
    size_list = {'size', 'used', 'available'}
    inode_list = {'ifree', 'iused'}
    posix_mode = False

    for entry in proc_data:
        if 'avail' in entry:
            entry['available'] = entry.pop('avail')

        if 'use%' in entry:
            entry['use_percent'] = entry.pop('use%')
            posix_mode = True

        # GNU `df -i` has an `IUse%` column instead of `Use%`
        if 'iuse%' in entry:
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
                entry[key] = jc.utils.convert_size_to_int(entry[key], posix_mode=posix_mode)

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


def _has_percent_and_mount(line):
    """Returns True if the line holds a percent value and a mount point."""
    # fields are separated by spaces and tabs
    words = re.findall(r'[^ \t]+', line)
    for idx in range(len(words) - 1):
        if _PERCENT_CELL.fullmatch(words[idx]) and words[idx + 1].startswith('/'):
            return True
    return False


def _wrapped_filesystem_row(header, columns, filesystem_col_len, line, next_line):
    """
    Returns (row, filesystem) if the two lines are one wrapped record,
    else None.

    GNU df without -P prints a filesystem name that does not fit its
    column on its own line, with the remaining values on the next,
    indented line. The two lines are joined into one row with a
    placeholder in the filesystem column, keeping the alignment of
    the values line so sparse_table_parse() reads the values from
    the right columns. The mount point is the last field and may
    contain blanks.
    """
    if columns[0] != 'filesystem' or columns[-1] != 'mounted_on':
        return None
    if len(columns) < 3 or line[:1] in (' ', '\t') or next_line[:1] not in (' ', '\t'):
        return None

    filesystem = line.rstrip(' \t')
    if _display_width(filesystem) < filesystem_col_len:
        return None
    if _has_percent_and_mount(line):
        return None

    # the values line holds one word per remaining column, except the
    # mount point, which may contain blanks
    fields = next_line.strip(' \t').split(None, len(columns) - 2)
    if len(fields) != len(columns) - 1:
        return None
    if not _PERCENT_CELL.fullmatch(fields[-2]):
        return None

    # header column start positions, found in order like sparse_table_parse
    starts = []
    pos = 0
    for column in columns:
        pos = header.find(column, pos)
        starts.append(pos)
        pos += len(column)

    placeholder = hashlib.sha256(filesystem.encode('utf-8')).hexdigest()[:filesystem_col_len]

    # The values line is already aligned under the header columns, so
    # keep its alignment and only fill the filesystem column.
    first_value = re.search(r'[^ \t]', next_line)
    if first_value.start() >= filesystem_col_len:
        return placeholder.ljust(filesystem_col_len) + next_line[filesystem_col_len:], filesystem

    # A value wider than its column starts inside the filesystem
    # column. Rebuild the row with each value right-aligned at the
    # end of its header name, as df prints it, except the type and
    # mount point, which are left-aligned.
    row = list(placeholder.ljust(filesystem_col_len))
    for idx, field in enumerate(fields, start=1):
        if idx == len(columns) - 1 or columns[idx] == 'type':
            start = starts[idx]
        else:
            start = starts[idx] + len(columns[idx]) - _display_width(field)
        if len(row) < start:
            row.extend(' ' * (start - len(row)))
        row[start:start + len(field)] = list(field)

    return ''.join(row), filesystem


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
        lines = cleandata[1:]
        idx = 0
        while idx < len(lines):
            line = lines[idx]
            if idx + 1 < len(lines):
                wrapped = _wrapped_filesystem_row(
                    header, columns, filesystem_col_len, line, lines[idx + 1])
                if wrapped is not None:
                    newline, field_value = wrapped
                    fix_data.append(newline)
                    filesystem_values.append(field_value)
                    idx += 2
                    continue
            idx += 1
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
        raw_output = jc.parsers.universal.sparse_table_parse(fix_data)

        # replace placeholders with the real values to fix long filesystem
        # data in some older versions of df. Each value goes back only into
        # the row it came from.
        for item, field_value in zip(raw_output, filesystem_values):
            if field_value is not None and 'filesystem' in item:
                item['filesystem'] = field_value

    return raw_output if raw else _process(raw_output)
