r"""jc - JSON Convert `lsof` command output parser

Usage (cli):

    $ lsof | jc --lsof

or

    $ jc lsof

Usage (module):

    import jc
    result = jc.parse('lsof', lsof_command_output)

Schema:

    [
      {
        "command":    string,
        "pid":        integer,
        "tid":        integer,
        "taskcmd":    string,
        "ppid":       integer,
        "pgid":       integer,
        "user":       string,
        "fd":         string,
        "type":       string,
        "device":     string,
        "size_off":   integer,
        "node":       integer,
        "name":       string
      }
    ]

Examples:

    $ sudo lsof | jc --lsof -p
    [
      {
        "command": "systemd",
        "pid": 1,
        "tid": null,
        "user": "root",
        "fd": "cwd",
        "type": "DIR",
        "device": "253,0",
        "size_off": 224,
        "node": 64,
        "name": "/"
      },
      {
        "command": "systemd",
        "pid": 1,
        "tid": null,
        "user": "root",
        "fd": "rtd",
        "type": "DIR",
        "device": "253,0",
        "size_off": 224,
        "node": 64,
        "name": "/"
      },
      {
        "command": "systemd",
        "pid": 1,
        "tid": null,
        "user": "root",
        "fd": "txt",
        "type": "REG",
        "device": "253,0",
        "size_off": 1624520,
        "node": 50360451,
        "name": "/usr/lib/systemd/systemd"
      },
      ...
    ]

    $ sudo lsof | jc --lsof -p -r
    [
      {
        "command": "systemd",
        "pid": "1",
        "tid": null,
        "user": "root",
        "fd": "cwd",
        "type": "DIR",
        "device": "8,2",
        "size_off": "4096",
        "node": "2",
        "name": "/"
      },
      {
        "command": "systemd",
        "pid": "1",
        "tid": null,
        "user": "root",
        "fd": "rtd",
        "type": "DIR",
        "device": "8,2",
        "size_off": "4096",
        "node": "2",
        "name": "/"
      },
      {
        "command": "systemd",
        "pid": "1",
        "tid": null,
        "user": "root",
        "fd": "txt",
        "type": "REG",
        "device": "8,2",
        "size_off": "1595792",
        "node": "668802",
        "name": "/lib/systemd/systemd"
      },
      ...
    ]
"""
import re
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`lsof` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'aix', 'freebsd']
    magic_commands = ['lsof']
    tags = ['command']


__version__ = info.version

# columns lsof prints right-aligned before USER. The others it can print
# there (TASKCMD, ZONE, SECURITY-CONTEXT) are left-aligned.
_NUMBER_COLUMNS = {'pid', 'tid', 'ppid', 'pgid'}

# the ASCII characters str.split() and str.strip() treat as whitespace
_SPACE = ' \t\n\r\x0b\x0c\x1c\x1d\x1e\x1f'
_WORD_RE = re.compile('[^' + _SPACE + ']+')


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'pid', 'tid', 'ppid', 'pgid', 'size_off', 'node'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

    return proc_data


def _to_bytes(text):
    """Return text as a string with one character per UTF-8 byte."""
    return text.encode('utf-8', 'surrogatepass').decode('latin-1')


def _from_bytes(text):
    """Reverse _to_bytes()."""
    return text.encode('latin-1').decode('utf-8', 'surrogatepass')


def _user_cut(row, start, end, number):
    """
    Return the index of the blank that ends the column before USER, or None
    if there is none. A number column ends where its header ends, a name
    column ends at the first blank after its value.
    """
    i = end - 1 if number else start

    if i < len(row) and row[i] not in _SPACE:
        while i < len(row) and row[i] not in _SPACE:
            i += 1
    else:
        i = end

    if i < len(row) and row[i] in _SPACE:
        return i

    return None


def _table_parse(data):
    """
    Parse the lsof table like jc.parsers.universal.sparse_table_parse(), but
    measure the columns in UTF-8 bytes, as lsof pads them, and take USER
    as everything between the column before it and the end of its header
    (lsof right-aligns USER), so a user name with blanks stays whole.
    """
    output = []
    header = _to_bytes(data[0])
    header_list = _WORD_RE.findall(header)
    header_names = [_from_bytes(name) for name in header_list]

    starts = []
    pos = 0
    for column in header_list:
        pos = header.find(column, pos)
        starts.append(pos)
        pos += len(column)

    user = None
    if 'user' in header_list[1:]:
        user = header_list.index('user', 1)

    for entry in data[1:]:
        row = _to_bytes(entry)
        row_len = len(row)
        cuts = []

        # positions past the end of the line give blank cells at the end
        trailing_cuts = 0

        # find the cut positions from the right
        for i in reversed(range(len(header_list) - 1)):
            h_end = starts[i + 1] - 1

            if h_end >= row_len:
                trailing_cuts += 1
                continue

            if i + 1 == user:
                cut = _user_cut(row, starts[i], starts[i] + len(header_list[i]),
                                header_list[i] in _NUMBER_COLUMNS)
                if cut is not None and (not cuts or cut < cuts[-1]):
                    cuts.append(cut)
                    continue

            if cuts and h_end >= cuts[-1]:
                h_end = cuts[-1]
                if h_end > 0:
                    h_end -= 1

            while h_end > 0 and row[h_end] not in _SPACE:
                h_end -= 1

            if h_end == 0 and row[0] not in _SPACE:
                h_end = -1

            if not cuts or h_end != cuts[-1]:
                cuts.append(h_end)

        entry_list = []
        col_start = 0
        for h_end in reversed(cuts):
            entry_list.append(row[col_start:h_end] if h_end >= 0 else '')
            col_start = h_end + 1
        entry_list.append(row[col_start:])
        entry_list.extend([''] * trailing_cuts)

        clean_entry_list = []
        for col in entry_list:
            clean_entry_list.append(_from_bytes(col.strip(_SPACE)) or None)

        output.append(dict(zip(header_names, clean_entry_list)))

    return output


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

    if jc.utils.has_data(data):

        cleandata[0] = cleandata[0].lower()
        cleandata[0] = cleandata[0].replace('/', '_')

        raw_output = _table_parse(cleandata)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
