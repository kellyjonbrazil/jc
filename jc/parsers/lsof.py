r"""jc - JSON Convert `lsof` command output parser

> Note: The `lsof` command of BusyBox (e.g. on Alpine) is not supported since
> it does not print a header row.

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
        "tid":        integer/null,
        "taskcmd":    string/null,
        "ppid":       integer,
        "pgid":       integer,
        "user":       string,
        "fd":         string,
        "type":       string/null,
        "device":     string/null,
        "size_off":   integer/null,
        "node":       integer/null,
        "protocol":   string/null,
        "size":       string/null,    # -s option
        "offset":     string/null,    # -o option
        "nlink":      string/null,    # +L option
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
        "protocol": null,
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
        "protocol": null,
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
        "protocol": null,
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
import jc.parsers.universal
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.9'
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
_NUMBER_RE = re.compile('[0-9]+')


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
        # the NODE column of a network file holds its protocol (TCP, UDP)
        # and not a number
        protocol = None
        if entry.get('node') and not _NUMBER_RE.fullmatch(entry['node']):
            protocol = entry['node']
            entry['node'] = None

        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

        # add the protocol field after the node field
        if 'node' in entry:
            fields = list(entry.items())
            entry.clear()
            for key, value in fields:
                entry[key] = value
                if key == 'node':
                    entry['protocol'] = protocol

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


def _join_user_names(data):
    """
    Return the table with the blanks inside each user name changed to NUL
    (lsof never prints one), so the table parser keeps the name in one
    cell, and the indexes of the rows that were changed. lsof right-aligns
    USER, so the name is the text between the end of the column before it
    and the end of the USER header.
    """
    header = _to_bytes(data[0])
    words = list(_WORD_RE.finditer(header))
    names = [word.group() for word in words]

    if 'user' not in names[1:]:
        return data, []

    user = names.index('user', 1)
    before = words[user - 1]
    user_end = words[user].end()
    number = before.group() in _NUMBER_COLUMNS

    table = [data[0]]
    joined = []
    for i, entry in enumerate(data[1:]):
        row = _to_bytes(entry)
        cut = _user_cut(row, before.start(), before.end(), number)

        # only a name that ends at the end of the USER header (or a row
        # that is cut short inside the USER column) is joined
        lined_up = (len(row) < user_end
                    or (row[user_end - 1] not in _SPACE
                        and (user_end == len(row) or row[user_end] in _SPACE)))

        if cut is not None and lined_up and '\x00' not in row:
            name = row[cut + 1:user_end].strip(_SPACE)

            if ' ' in name:
                start = row.index(name, cut + 1)
                row = row[:start] + name.replace(' ', '\x00') + row[start + len(name):]
                entry = _from_bytes(row)
                joined.append(i)

        table.append(entry)

    return table, joined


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

        if not cleandata[0].lstrip().startswith('COMMAND'):
            raise ParseError('No lsof header row found. BusyBox lsof is not supported.')

        cleandata[0] = cleandata[0].lower()
        cleandata[0] = cleandata[0].replace('/', '_')

        # lsof pads its columns to a number of bytes
        table, joined = _join_user_names(cleandata)
        raw_output = jc.parsers.universal.sparse_table_parse(table, byte_columns=True)

        for i in joined:
            for key, value in raw_output[i].items():
                if value:
                    raw_output[i][key] = value.replace('\x00', ' ')

    if raw:
        return raw_output
    else:
        return _process(raw_output)
