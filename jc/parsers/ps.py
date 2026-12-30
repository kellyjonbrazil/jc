r"""jc - JSON Convert `ps` command output parser

`ps` options supported:
- `ef`
- `axu`
- `M` (macOS)

`ps -M` on macOS prints a row for each thread, and leaves the user, terminal,
and command blank after the first thread of a process. `user`, `tt`, and
`command` are `null` in those rows.

Usage (cli):

    $ ps | jc --ps

or

    $ jc ps

Usage (module):

    import jc
    result = jc.parse('ps', ps_command_output)

Schema:

    [
      {
        "label":         string,    # e.g. "firefox (enforce)" for AppArmor
        "uid":           string,
        "pid":           integer,
        "ppid":          integer,
        "c":             integer,
        "stime":         string,
        "tty":           string,    # ? or ?? = Null
        "tt":            string,    # ?? = Null
        "time":          string,
        "cmd":           string,
        "user":          string,
        "cpu_percent":   float,
        "mem_percent":   float,
        "vsz":           integer,
        "rss":           integer,
        "stat":          string,
        "start":         string,
        "started":       string,    # e.g. "Thu Dec 24 20:36:57 2026" for lstart
        "command":       string
      }
    ]

Examples:

    $ ps -ef | jc --ps -p
    [
      {
        "uid": "root",
        "pid": 1,
        "ppid": 0,
        "c": 0,
        "stime": "Nov01",
        "tty": null,
        "time": "00:00:11",
        "cmd": "/usr/lib/systemd/systemd --switched-root --system --dese..."
      },
      {
        "uid": "root",
        "pid": 2,
        "ppid": 0,
        "c": 0,
        "stime": "Nov01",
        "tty": null,
        "time": "00:00:00",
        "cmd": "[kthreadd]"
      },
      {
        "uid": "root",
        "pid": 4,
        "ppid": 2,
        "c": 0,
        "stime": "Nov01",
        "tty": null,
        "time": "00:00:00",
        "cmd": "[kworker/0:0H]"
      },
      ...
    ]

    $ ps -ef | jc --ps -p -r
    [
      {
        "uid": "root",
        "pid": "1",
        "ppid": "0",
        "c": "0",
        "stime": "Nov01",
        "tty": "?",
        "time": "00:00:11",
        "cmd": "/usr/lib/systemd/systemd --switched-root --system --dese..."
      },
      {
        "uid": "root",
        "pid": "2",
        "ppid": "0",
        "c": "0",
        "stime": "Nov01",
        "tty": "?",
        "time": "00:00:00",
        "cmd": "[kthreadd]"
      },
      {
        "uid": "root",
        "pid": "4",
        "ppid": "2",
        "c": "0",
        "stime": "Nov01",
        "tty": "?",
        "time": "00:00:00",
        "cmd": "[kworker/0:0H]"
      },
      ...
    ]

    $ ps axu | jc --ps -p
    [
      {
        "user": "root",
        "pid": 1,
        "cpu_percent": 0.0,
        "mem_percent": 0.1,
        "vsz": 128072,
        "rss": 6784,
        "tty": null,
        "stat": "Ss",
        "start": "Nov09",
        "time": "0:08",
        "command": "/usr/lib/systemd/systemd --switched-root --system --..."
      },
      {
        "user": "root",
        "pid": 2,
        "cpu_percent": 0.0,
        "mem_percent": 0.0,
        "vsz": 0,
        "rss": 0,
        "tty": null,
        "stat": "S",
        "start": "Nov09",
        "time": "0:00",
        "command": "[kthreadd]"
      },
      {
        "user": "root",
        "pid": 4,
        "cpu_percent": 0.0,
        "mem_percent": 0.0,
        "vsz": 0,
        "rss": 0,
        "tty": null,
        "stat": "S<",
        "start": "Nov09",
        "time": "0:00",
        "command": "[kworker/0:0H]"
      },
      ...
    ]

    $ ps axu | jc --ps -p -r
    [
      {
        "user": "root",
        "pid": "1",
        "cpu_percent": "0.0",
        "mem_percent": "0.1",
        "vsz": "128072",
        "rss": "6784",
        "tty": "?",
        "stat": "Ss",
        "start": "Nov09",
        "time": "0:08",
        "command": "/usr/lib/systemd/systemd --switched-root --system --..."
      },
      {
        "user": "root",
        "pid": "2",
        "cpu_percent": "0.0",
        "mem_percent": "0.0",
        "vsz": "0",
        "rss": "0",
        "tty": "?",
        "stat": "S",
        "start": "Nov09",
        "time": "0:00",
        "command": "[kthreadd]"
      },
      {
        "user": "root",
        "pid": "4",
        "cpu_percent": "0.0",
        "mem_percent": "0.0",
        "vsz": "0",
        "rss": "0",
        "tty": "?",
        "stat": "S<",
        "start": "Nov09",
        "time": "0:00",
        "command": "[kworker/0:0H]"
      },
      ...
    ]
"""
import re
import unicodedata
import jc.utils
import jc.parsers.universal


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.11'
    description = '`ps` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['ps']
    tags = ['command']


__version__ = info.version

# `USER  PID` or `UID  PID` as the first two (padded) header columns
_USER_PID_HEADER = re.compile(r' *(?:user|uid) {2,}pid(?= |$)')
_DIGITS = '0123456789'

# STARTED values with spaces: the full time of `lstart` (`Thu Dec 24 20:36:57 2026`)
# and the date that `start` prints on Linux after a day (`Dec 24`)
_STARTED = re.compile(
    r'(?:[^\W\d]+ (?:[^\W\d]+ {1,2}\d{1,2}|\d{1,2} [^\W\d]+) \d\d:\d\d:\d\d \d{4}'
    r'|[^\W\d]+ \d{1,2})(?= |$)'
)

# headers of the security context (`ps -Z`, `ps -M`)
_LABEL_HEADERS = ('label', 'context', 'zone')

# AppArmor prints the mode after the profile name, which can contain spaces
# (e.g. `MongoDB Compass (unconfined)`). A label without a mode is padded with
# more than one space, so its row does not match. An SELinux context
# (user:role:type:level) has no mode and can be longer than its column.
_APPARMOR_LABEL = re.compile(
    r'(?![\w.-]+:[\w.-]+:[\w.-]+(?::[^ ]*)? )'
    r'[^ ]+(?: [^ ]+)*? \((?:enforce|complain|kill|unconfined|mixed|prompt)\)(?= |$)'
)

# headers of the columns that hold a process name or command line, which can
# contain spaces (procps prints COMMAND or CMD for comm, ucmd, args and cmd)
_NAME_HEADERS = {'command', 'cmd', 'comm', 'ucomm', 'args'}

# columns that `ps -M` on macOS only prints for the first thread of a process
_THREAD_BLANK_HEADERS = {'user', 'tt', 'command'}


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'pid', 'ppid', 'c', 'vsz', 'rss'}
    float_list = {'cpu_percent', 'mem_percent'}

    for entry in proc_data:
        # change key name '%cpu' to 'cpu_percent'
        if '%cpu' in entry:
            entry['cpu_percent'] = entry.pop('%cpu')

        # change key name '%mem' to 'mem_percent'
        if '%mem' in entry:
            entry['mem_percent'] = entry.pop('%mem')

        # convert ints and floats
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

            if key in float_list:
                entry[key] = jc.utils.convert_to_float(entry[key])

        # clean up other fields
        if 'tty' in entry:
            if entry['tty'] == '?' or entry['tty'] == '??':
                entry['tty'] = None

        if 'tt' in entry:
            if entry['tt'] == '??':
                entry['tt'] = None

    return proc_data


def _split_fields(text, headers):
    """
    Split text at whitespace into one field per header. The last field keeps
    its spaces, and so does the start time in a STARTED column.
    """
    fields = []
    text = text.strip()

    if 'started' in headers:
        before = headers.index('started')
        parts = text.split(None, before)
        started = _STARTED.match(parts[-1]) if len(parts) > before else None
        if started:
            fields = parts[:before] + [started.group()]
            text = parts[-1][started.end():].strip()
            headers = headers[before + 1:]

    if text and headers:
        fields.extend(_name_fields(text, headers) or text.split(None, len(headers) - 1))

    return fields


def _name_column(headers):
    """
    Returns the index of the name column (e.g. COMMAND for `comm`) if other
    columns follow it. Returns None if the columns after it cannot be told
    from the name: a second name column, or a start time with spaces.
    """
    found = [i for i, header in enumerate(headers) if header in _NAME_HEADERS]

    if len(found) != 1 or found[0] == len(headers) - 1 or 'started' in headers:
        return None

    return found[0]


def _name_fields(text, headers):
    """
    Split a row that has more words than headers because of spaces in its
    process name (`Web Content`), when the name is not the last column. The
    columns after the name are single words, so they are taken from the
    right end of the row and the name is the text left in between. Returns
    None for other rows.
    """
    name = _name_column(headers)

    if name is None or len(text.split()) <= len(headers):
        return None

    parts = text.split(None, name)
    return parts[:name] + parts[name].rsplit(None, len(headers) - name - 1)


def _label_row(row, headers, label):
    """
    Split a row with an AppArmor label and mode (`firefox (enforce)`) in the
    column with the index `label`. Returns None for other rows.
    """
    parts = row.split(None, label)
    if len(parts) <= label:
        return None

    match = _APPARMOR_LABEL.match(parts[label])
    if not match:
        return None

    rest = parts[label][match.end():]
    return parts[:label] + [match.group()] + _split_fields(rest, headers[label + 1:])


def _user_pid_row(row, pid_end, headers):
    """
    Split a row whose first two columns are the user and the pid. The user
    name can contain spaces: the pid is the number that ends at the right
    edge of the PID header (ps right-aligns it). Returns None if there is no
    such number or no user before it.
    """
    if len(row) < pid_end or row[pid_end - 1] not in _DIGITS:
        return None

    # wide characters in the name move the pid away from the header edge
    if any(unicodedata.east_asian_width(c) in 'WF' for c in row[:pid_end]):
        return None

    start = pid_end - 1
    while start > 0 and row[start - 1] in _DIGITS:
        start -= 1

    end = pid_end
    while end < len(row) and row[end] in _DIGITS:
        end += 1

    if start == 0 or row[start - 1] != ' ' or (end < len(row) and row[end] != ' '):
        return None

    user = row[:start].strip()
    if not user:
        return None

    fields = [user, row[start:end]]
    rest = row[end:].strip()
    if rest:
        fields.extend(_split_fields(rest, headers[2:]))

    return fields


def _thread_row(row, headers):
    """
    Split a row for a single thread of `ps -M` on macOS, which leaves the
    USER, TT, and COMMAND columns blank. They are None in the result. Returns
    None for other rows.
    """
    if headers[:3] != ['user', 'pid', 'tt'] or not row.startswith(' '):
        return None

    values = row.split()

    if len(values) != sum(header not in _THREAD_BLANK_HEADERS for header in headers):
        return None

    return [None if header in _THREAD_BLANK_HEADERS else values.pop(0) for header in headers]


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

    cleandata = jc.utils.splitlines(data)
    raw_output = []

    if jc.utils.has_data(data):

        cleandata[0] = cleandata[0].lower()
        raw_output = jc.parsers.universal.simple_table_parse(cleandata)

        headers = cleandata[0].split()
        if 'started' in headers:
            raw_output = [dict(zip(headers, _split_fields(row, headers))) for row in cleandata[1:]]

        if _name_column(headers) is not None:
            for i, row in enumerate(cleandata[1:]):
                fields = _name_fields(row, headers)
                if fields:
                    raw_output[i] = dict(zip(headers, fields))

        label = next((i for i, header in enumerate(headers) if header in _LABEL_HEADERS), None)
        # columns with spaces before the label would move it
        if label is not None and not (_NAME_HEADERS | {'started'}) & set(headers[:label]):
            for i, row in enumerate(cleandata[1:]):
                fields = _label_row(row, headers, label)
                if fields:
                    raw_output[i] = dict(zip(headers, fields))

        header_match = _USER_PID_HEADER.match(cleandata[0])
        if header_match:
            for i, row in enumerate(cleandata[1:]):
                fields = _user_pid_row(row, header_match.end(), headers) or _thread_row(row, headers)
                if fields:
                    raw_output[i] = dict(zip(headers, fields))

    if raw:
        return raw_output
    else:
        return _process(raw_output)
