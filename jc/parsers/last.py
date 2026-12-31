r"""jc - JSON Convert `last` and `lastb` command output parser

Supports `-w`, `-F`, and `-x` options, and `-y` and `-s` on macOS and
FreeBSD.

> Note: The `-a`, `--time-format=iso`, and `--time-format=notime` options are
> not supported.

Calculated epoch time fields are naive (i.e. based on the local time of the
system the parser is run on) since there is no timezone information in the
`last` command output.

Usage (cli):

    $ last | jc --last

or

    $ jc last

Usage (module):

    import jc
    result = jc.parse('last', last_command_output)

Schema:

    [
      {
        "user":             string,
        "tty":              string/null,
        "hostname":         string/null,
        "login":            string,
        "logout":           string,
        "duration":         string,
        "login_epoch":      integer,  # (naive) available w/last -F option
        "logout_epoch":     integer,  # (naive) available w/last -F option
        "duration_seconds": integer   # available w/last -F or -s option
      }
    ]

Examples:

    $ last -F | jc --last -p
    [
      {
        "user": "kbrazil",
        "tty": "ttys002",
        "hostname": null,
        "login": "Mon Dec 28 17:24:10 2020",
        "logout": "still logged in"
      },
      {
        "user": "kbrazil",
        "tty": "ttys003",
        "hostname": null,
        "login": "Mon Dec 28 17:24:10 2020",
        "logout": "Mon Dec 28 17:25:01 2020",
        "duration": "00:00",
        "login_epoch": 1565891826,
        "logout_epoch": 1565895404,
        "duration_seconds": 3578
      },
      {
        "user": "kbrazil",
        "tty": "ttys003",
        "hostname": null,
        "login": "Mon Dec 28 17:24:10 2020",
        "logout": "Mon Dec 28 17:25:01 2020",
        "duration": "00:00",
        "login_epoch": 1565891826,
        "logout_epoch": 1565895404,
        "duration_seconds": 3578
      },
      ...
    ]

    $ last | jc --last -p -r
    [
      {
        "user": "kbrazil",
        "tty": "ttys002",
        "hostname": "-",
        "login": "Thu Feb 27 14:31",
        "logout": "still_logged_in"
      },
      {
        "user": "kbrazil",
        "tty": "ttys003",
        "hostname": "-",
        "login": "Thu Feb 27 10:38",
        "logout": "10:38",
        "duration": "00:00"
      },
      {
        "user": "kbrazil",
        "tty": "ttys003",
        "hostname": "-",
        "login": "Thu Feb 27 10:18",
        "logout": "10:18",
        "duration": "00:00"
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError

# macOS and FreeBSD print the day before the month in some locales (e.g. en_GB)
DATE_RE = re.compile(r'[MTWFS][ouerha][nedritnu] (?: ?\d{1,2} )?[JFMASOND][aepuco][nbrynlgptvc]')
LAST_F_DATE_RE = re.compile(r'\d\d:\d\d:\d\d \d\d\d\d')
# a console or X display such as `:0`, `:0.0` or `:pts/0:S.0`, not an IPv6
# address such as `::1` or `::ffff:203.0.113.5`
CONSOLE_HOST_RE = re.compile(r':(?!:)')
LOGIN_LOGOUT_EPOCH_RE = re.compile(r'.*\d\d:\d\d:\d\d \d\d\d\d.*')
LOGOUT_IGNORED_EVENTS = ['down', 'crash']
# wtmpdb's `last` (e.g. Debian 13) prints `- still logged in` where
# util-linux pads the same text with spaces only. With -F, spaces follow it.
WTMPDB_STILL_RE = re.compile(r' - still (?=(?:logged in|running) *\r?$)', re.MULTILINE)
# `last -s` on macOS and FreeBSD prints the duration as a number of seconds
# that is padded with spaces inside of the parentheses, e.g. `(    3600)`
BSD_SECONDS_RE = re.compile(r'\( +(?=-?\d+\) *\r?$)', re.MULTILINE)

# util-linux login row: "%-8s %-12.12s %-16s " followed by the login time,
# the logout time and the duration. The user and hostname columns are free
# text, so the row is read from the login time at the end of the line.
_DAYS = {'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'}
_MONTHS = {'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'}
_DAY_NUM_RE = re.compile(r'\d{1,2}\Z')
_HM_RE = re.compile(r'\d\d:\d\d\Z')
_HMS_RE = re.compile(r'\d\d:\d\d:\d\d\Z')
_YEAR_RE = re.compile(r'\d{4}\Z')
_DURATION_RE = re.compile(r'\([^()\s]+\)\Z')
_LOGOUT_WORDS = (['still', 'logged', 'in'], ['gone', '-', 'no', 'logout'], ['still', 'running'])
# `last -a` prints the hostname after the login time, the logout time and the
# duration. The tty column in front of the login time is 12 characters wide.
_HOST_LAST_RE = re.compile(
    r'.{1,128} .{12} [A-Z][a-z]{2} [A-Z][a-z]{2} [ \d]\d \d\d:\d\d(?::\d\d \d{4})?[ -]+'
    r'(?:still logged in|still running|gone - no logout|[^()]{4,30}\([^()\s]+\)) +\S'
)
# `last --time-format=iso`, and the end of a row of `last --time-format=notime`
_ISO_TIME_RE = re.compile(r' \d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:?\d\d +(?:- |still |gone )')
_NO_TIME_RE = re.compile(r'  (?:-|no logout|logged in|running|\(\d[\d:+]*\))\Z')
_MAX_TAIL_WORDS = 12  # full login time, '-', full logout time, duration
_UT_USER_LEN = 32  # bytes of a user name in utmp, wtmp and btmp


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.13'
    description = '`last` and `lastb` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Enhancements by https://github.com/zerolagtime'
    compatible = ['linux', 'darwin', 'aix', 'freebsd']
    magic_commands = ['last', 'lastb']
    tags = ['command']


__version__ = info.version


class _BootTimeRow(dict):
    """A row read from a FreeBSD/macOS `boot time`, `reboot time`, or
    `shutdown time` line."""


_BSD_TIME_USERS = {
    'boot_time': 'boot time',
    'reboot_time': 'reboot time',
    'shutdown_time': 'shutdown time'
}


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    for entry in proc_data:
        if isinstance(entry, _BootTimeRow):
            entry['user'] = _BSD_TIME_USERS[entry['user']]

        if 'tty' in entry and entry['tty'] in ('~', ''):
            entry['tty'] = None

        if 'hostname' in entry and entry['hostname'] == '-':
            entry['hostname'] = None

        if 'hostname' in entry and entry['hostname'] is not None and CONSOLE_HOST_RE.match(entry['hostname']):
            entry['hostname'] = f'CONSOLE{entry["hostname"]}'

        if 'logout' in entry and entry['logout'] == 'still_logged_in':
            entry['logout'] = 'still logged in'

        if 'logout' in entry and entry['logout'] == 'gone_-_no_logout':
            entry['logout'] = 'gone - no logout'

        if 'login' in entry and LOGIN_LOGOUT_EPOCH_RE.match(entry['login']):
            timestamp = jc.utils.timestamp(entry['login'])
            entry['login_epoch'] = timestamp.naive

        if 'logout' in entry and LOGIN_LOGOUT_EPOCH_RE.match(entry['logout']):
            timestamp = jc.utils.timestamp(entry['logout'])
            entry['logout_epoch'] = timestamp.naive

        if 'login_epoch' in entry and 'logout_epoch' in entry:
            entry['duration_seconds'] = entry['logout_epoch'] - entry['login_epoch']

        if 'duration' in entry and re.match(r'^\d+\+', entry['duration']):
            m = re.match(r'^(?P<days>\d+)\+(?P<hours>\d\d):(?P<minutes>\d\d)', entry['duration'])
            days, hours, minutes = m.groups()
            entry['duration'] = f'{int(days)*24 + int(hours)}:{minutes}'

        # last -s
        if 'duration' in entry and re.match(r'^-?\d+$', entry['duration']):
            entry['duration_seconds'] = int(entry['duration'])

    return proc_data


def _time_len(words, i, full=None):
    """Number of words of the login/logout time at words[i] (4, 5 or 0)"""
    if len(words) < i + 4 or words[i] not in _DAYS:
        return 0

    month, day = words[i + 1:i + 3]
    if month not in _MONTHS:  # the day is first in some locales
        month, day = day, month

    if month not in _MONTHS or not _DAY_NUM_RE.match(day):
        return 0

    if full is not True and _HM_RE.match(words[i + 3]):
        return 4

    if full is not False and len(words) >= i + 5 and _HMS_RE.match(words[i + 3]) \
            and _YEAR_RE.match(words[i + 4]):
        return 5

    return 0


def _is_login_tail(words):
    """True if words are a login time, logout time and duration"""
    n = _time_len(words, 0)
    if not n:
        return False

    rest = words[n:]
    if rest in _LOGOUT_WORDS:
        return True

    if rest and _DURATION_RE.match(rest[-1]):
        rest = rest[:-1]

    if len(rest) < 2 or rest[0] != '-':
        return False

    if len(rest) == 2 and (rest[1] in LOGOUT_IGNORED_EVENTS or (n == 4 and _HM_RE.match(rest[1]))):
        return True

    return n == 5 and len(rest) == 6 and _time_len(rest, 1, full=True) == 5


def _linux_columns(entry):
    """
    Split a util-linux `last` row into user, tty, hostname and the text
    from the login time on. Returns None for other layouts.
    """
    # the last words of the line with their start positions
    words = []
    end = len(entry)
    while len(words) < _MAX_TAIL_WORDS:
        while end > 0 and entry[end - 1] in ' \t':
            end -= 1
        if end == 0:
            break
        start = end
        while start > 0 and entry[start - 1] not in ' \t':
            start -= 1
        words.append((start, entry[start:end]))
        end = start
    words.reverse()

    # the rightmost login time that is followed by a valid logout part
    tail_words = [w for _, w in words]
    login_start = None
    for i in range(len(words) - 1, -1, -1):
        if _is_login_tail(tail_words[i:]):
            login_start = words[i][0]
            break

    if login_start is None or login_start < 1 or entry[login_start - 1] != ' ':
        return None

    prefix = entry[:login_start - 1]
    tail = entry[login_start:]
    length = len(prefix)

    # 8 + 1 + 12 + 1 + 16 characters: the user name has up to 8 and the
    # hostname up to 16 characters, so the columns are at fixed positions
    # whatever they contain (e.g. a blank tty or a hostname that starts with
    # a space).
    if length == 38 and prefix[8] == ' ' and prefix[21] == ' ':
        return (prefix[:8].rstrip(' '), prefix[9:21].rstrip(' '), prefix[22:].rstrip(' '), tail)

    # The hostname column is 16 wide, or wider with -w for a longer name.
    # Try that first so that spaces in the user name do not move it.
    last_word = prefix[prefix.rfind(' ') + 1:]
    host_start = length - len(last_word) if len(last_word) > 16 else length - 16
    tty_start = host_start - 13

    # a tty name has no run of spaces inside of it
    tty = prefix[tty_start:host_start - 1].rstrip(' ') if tty_start >= 9 else ''

    right = None
    if tty and prefix[tty_start - 1] == ' ' and prefix[tty_start] != ' ' and '  ' not in tty \
            and prefix[host_start - 1] == ' ' \
            and (prefix[host_start] != ' ' or not prefix[host_start:].strip(' ')):
        right = (prefix[:tty_start - 1].rstrip(' '), tty, prefix[host_start:].rstrip(' '), tail)

    # Read from the left: a user name without spaces and a long hostname with
    # spaces (also one that starts with a space), or a blank tty. Such a row
    # can also pass the checks above when the cut falls inside of the
    # hostname and the 12 characters in front of it fill the tty column (e.g.
    # `192.168.1.20 via mosh [12345]`). This reading wins unless its hostname
    # has a run of spaces or ends with a space: that is the padding of the
    # tty or hostname column, so the cut above is the right one.
    user_end = prefix.find(' ')
    if user_end == -1:
        return None
    user_end = max(user_end, 8)
    tty_start = user_end + 1
    host_start = tty_start + 13
    blank_tty = not prefix[tty_start:host_start].strip(' ')

    if length - host_start >= 16 and prefix[user_end] == ' ' \
            and (prefix[tty_start] != ' ' or blank_tty) and prefix[host_start - 1] == ' ' \
            and (prefix[host_start:].strip(' ') or blank_tty):
        host = prefix[host_start:]
        if right is None or ('  ' not in host and not host.endswith(' ')):
            return (prefix[:user_end].rstrip(' '), prefix[tty_start:host_start - 1].rstrip(' '),
                    host.rstrip(' '), tail)

    return right


def _check_options(entry):
    """Raise a ParseError if the row has the layout of an unsupported option"""
    if _HOST_LAST_RE.match(entry):
        raise ParseError('The -a option of last is not supported')

    if _ISO_TIME_RE.search(entry):
        raise ParseError('The --time-format=iso option of last is not supported')

    if _NO_TIME_RE.search(entry.rstrip(' ')) and not DATE_RE.search(entry):
        raise ParseError('The --time-format=notime option of last is not supported')


def _fits_user(lines):
    """True if lines, with a line feed after each, fit in a user name"""
    # util-linux prints a byte as it is, as 2 characters (e.g. `*A`) or as
    # 4 characters (e.g. `\377`)
    text = '\n'.join(lines)
    size = len(text) + 1
    return size <= 4 * _UT_USER_LEN \
        and size - text.count('*') - 3 * text.count('\\') <= _UT_USER_LEN


def _rows(data):
    """
    Split data into rows. Returns a list of (row, columns) tuples, where
    columns is the result of `_linux_columns()`.

    util-linux prints a line feed in a user name (e.g. the user name of a
    failed login in lastb output) as it is, so such a row is spread over
    several lines. The lines before the one with the login time are the
    start of the user name, whatever their text looks like, and are joined
    to that line again.
    """
    rows = []
    held = []   # lines after the last row that can be the start of a user name
    start = ''  # the same lines with their line endings
    lines = jc.utils.splitlines(data)

    for line, raw_line in zip(lines, jc.utils.splitlines(data, keepends=True)):
        columns = _linux_columns(line) if line else None

        # empty lines before a complete row are not part of its user name.
        # An empty line does not complete a row.
        if line and held and (any(held) or not columns):
            row_columns = _linux_columns(start + line)

            if row_columns and '\n' not in row_columns[1] + row_columns[2]:
                rows.append((start + line, row_columns))
                held, start = [], ''
                continue

        if not columns:
            held.append(line)
            start += raw_line

            if _fits_user(held):
                continue

        # otherwise the held lines are rows of their own. Clear any blank
        # lines
        rows.extend((entry, None) for entry in held if entry)
        held, start = [], ''

        if columns:
            rows.append((line, columns))

    rows.extend((entry, None) for entry in held if entry)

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

    raw_output = []

    data = BSD_SECONDS_RE.sub('(', data)
    cleandata = _rows(WTMPDB_STILL_RE.sub('   still ', data))

    if not jc.utils.has_data(data):
        return []

    for entry, linux_columns in cleandata:
        output_line = {}
        bsd_boot_time = False

        # util-linux rows: the user and hostname columns can contain spaces
        # (e.g. the user name of a failed login in lastb output)
        if linux_columns:
            user, tty, hostname, entry = linux_columns
            entry = entry.replace('  still logged in', '- still_logged_in')
            entry = entry.replace('  gone - no logout', '- gone_-_no_logout')
            linedata = [user, tty, hostname or '-'] + entry.split()

        else:
            if any(
                entry.startswith(f'{prefix} begins ')
                for prefix in ['wtmp', 'btmp', 'utx.log', 'wtmpdb']
            ):
                continue

            _check_options(entry)

            entry = entry.replace('boot time', 'boot_time')
            if entry.startswith('shutdown time '):
                entry = entry.replace('shutdown time', 'shutdown_time', 1)
            entry = entry.replace('  still logged in', '- still_logged_in')
            entry = entry.replace('  gone - no logout', '- gone_-_no_logout')

            linedata = entry.split()

            # e.g. the start of a user name with a line feed whose row
            # could not be read
            if len(linedata) < 3:
                if not quiet:
                    jc.utils.warning_message([f'Skipping line that is not a last row: {entry}'])
                continue

            # Adding "-" before the date part.
            if DATE_RE.match(' '.join(linedata[2:5])):
                linedata.insert(2, '-')

            # freebsd fix
            if linedata[0] in _BSD_TIME_USERS:
                linedata.insert(1, '-')
                linedata.insert(1, '~')
                bsd_boot_time = True

        output_line['user'] = linedata[0]

        # Fix for last -x (runlevel). Not needed when the columns were cut
        # at their positions.
        if not linux_columns:
            if output_line['user'] == 'runlevel' and  linedata[1] == '(to':
                linedata[1] += f' {linedata.pop(2)} {linedata.pop(2)}'
            elif output_line['user'] in ['reboot', 'shutdown'] and linedata[1] == 'system':  # system down\system boot
                linedata[1] += f' {linedata.pop(2)}'

        output_line['tty'] = linedata[1]
        output_line['hostname'] = linedata[2]

        # last -F support
        if LAST_F_DATE_RE.match(' '.join(linedata[6:8])):
            output_line['login'] = ' '.join(linedata[3:8])

            if len(linedata) > 9:
                if linedata[9] not in LOGOUT_IGNORED_EVENTS:
                    output_line['logout'] = ' '.join(linedata[9:14])
                else:
                    output_line['logout'] = linedata[9]
                    # add more items to the list to line up duration
                    for _ in range(4):
                        linedata.insert(10, '-')

            if len(linedata) > 14:
                output_line['duration'] = linedata[14].replace('(', '').replace(')', '')
        else: # normal last support
            # last -y on macOS and FreeBSD prints the year before the time
            if len(linedata) > 7 and _YEAR_RE.match(linedata[6]) and _HM_RE.match(linedata[7]):
                linedata[6:8] = [f'{linedata[6]} {linedata[7]}']

            output_line['login'] = ' '.join(linedata[3:7])

            if len(linedata) > 8:
                output_line['logout'] = linedata[8]

            if len(linedata) > 9:
                output_line['duration'] = linedata[9].replace('(', '').replace(')', '')

        if bsd_boot_time:
            output_line = _BootTimeRow(output_line)

        raw_output.append(output_line)

    if raw:
        return raw_output

    return _process(raw_output)
