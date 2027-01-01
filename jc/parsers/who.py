r"""jc - JSON Convert `who` command output parser

Accepts any of the following who options (or no options): `-aTH`

The `epoch` calculated timestamp field is naive. (i.e. based on the local
time of the system the parser is run on)

Usage (cli):

    $ who | jc --who

or

    $ jc who

Usage (module):

    import jc
    result = jc.parse('who', who_command_output)

Schema:

    [
      {
        "user":            string,
        "event":           string,
        "writeable_tty":   string,
        "process":         string,
        "tty":             string,
        "time":            string,
        "epoch":           integer,     # [0]
        "idle":            string,
        "pid":             integer,
        "from":            string,
        "comment":         string
      }
    ]

    [0] naive timestamp. null if time cannot be converted

Examples:

    $ who -a | jc --who -p
    [
      {
        "event": "reboot",
        "time": "Feb 7 23:31",
        "pid": 1,
        "epoch": null
      },
      {
        "user": "joeuser",
        "writeable_tty": "-",
        "tty": "console",
        "time": "Feb 7 23:32",
        "idle": "old",
        "pid": 105,
        "epoch": null
      },
      {
        "user": "joeuser",
        "writeable_tty": "+",
        "tty": "ttys000",
        "time": "Feb 13 16:44",
        "idle": ".",
        "pid": 51217,
        "comment": "term=0 exit=0",
        "epoch": null
      },
      {
        "user": "joeuser",
        "writeable_tty": "?",
        "tty": "ttys003",
        "time": "Feb 28 08:59",
        "idle": "01:36",
        "pid": 41402,
        "epoch": null
      },
      {
        "user": "joeuser",
        "writeable_tty": "+",
        "tty": "ttys004",
        "time": "Mar 1 16:35",
        "idle": ".",
        "pid": 15679,
        "from": "192.168.1.5",
        "epoch": null
      }
    ]

    $ who -a | jc --who -p -r
    [
      {
        "event": "reboot",
        "time": "Feb 7 23:31",
        "pid": "1"
      },
      {
        "user": "joeuser",
        "writeable_tty": "-",
        "tty": "console",
        "time": "Feb 7 23:32",
        "idle": "old",
        "pid": "105"
      },
      {
        "user": "joeuser",
        "writeable_tty": "+",
        "tty": "ttys000",
        "time": "Feb 13 16:44",
        "idle": ".",
        "pid": "51217",
        "comment": "term=0 exit=0"
      },
      {
        "user": "joeuser",
        "writeable_tty": "?",
        "tty": "ttys003",
        "time": "Feb 28 08:59",
        "idle": "01:36",
        "pid": "41402"
      },
      {
        "user": "joeuser",
        "writeable_tty": "+",
        "tty": "ttys004",
        "time": "Mar 1 16:35",
        "idle": ".",
        "pid": "15679",
        "from": "192.168.1.5"
      }
    ]
"""
import re
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.12'
    description = '`who` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['who']
    tags = ['command']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'pid'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

        if 'time' in entry:
            ts = jc.utils.timestamp(entry['time'], format_hint=(1500,))
            entry['epoch'] = ts.naive

    return proc_data


_MONTH_RE = re.compile(r'[JFMASOND][aepuco][nbrynlgptvc]')
_RUN_LEVEL_RE = re.compile(r'[0-6Ss]')
_IDLE_RE = re.compile(r'\.|\?|old|\d+:\d\d', re.ASCII)
_PID_RE = re.compile(r'\?|\d+', re.ASCII)
_DAY_RE = re.compile(r'\d{1,2}', re.ASCII)
_HM_RE = re.compile(r'\d\d:\d\d', re.ASCII)


def _has_month(linedata, start):
    """
    Returns True if the time starting at linedata[start] has a month name.
    The month is first in the C/POSIX locale (Feb  7 23:31). Mac and BSD
    print the day first in some locales, such as en_GB (7 Feb 23:31).
    """
    if len(linedata) > start and _MONTH_RE.match(linedata[start]):
        return True

    return len(linedata) > start + 2 \
        and bool(_DAY_RE.fullmatch(linedata[start])) \
        and bool(_MONTH_RE.fullmatch(linedata[start + 1])) \
        and bool(_HM_RE.fullmatch(linedata[start + 2]))


def _time_end(linedata, start):
    """
    Returns the index of the field that follows the time starting at
    linedata[start]. The time is three fields if it has a month name
    (Feb  7 23:31) and two fields if not (2020-02-29 12:13).
    """
    if _has_month(linedata, start):
        return start + 3

    return start + 2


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

        for line_num, line in enumerate(cleandata):
            output_line = {}
            linedata = line.split()

            if not linedata:
                continue

            # the NAME column is blank for some events: the line starts with a blank
            blank_name = line[0] in ' \t'

            # input that was stripped (e.g. with .strip()) loses the blanks of
            # its first line only, which is often the `system boot` row. A user
            # row there has a tty after the name, never a run level.
            first_line = line_num == 0 and len(linedata) > 1
            boot_row = blank_name or first_line
            run_level_row = blank_name or (first_line and _RUN_LEVEL_RE.fullmatch(linedata[1]))

            # clear headers, if they exist
            if ''.join(linedata[0:3]) == 'NAMELINETIME' \
               or ''.join(linedata[0:4]) == 'NAMESLINETIME' \
               or ''.join(linedata[0:3]) == 'USERLINEWHEN':
                continue

            # mac reboot line
            if linedata[0] == 'reboot' and len(linedata) > 1 and linedata[1] == '~':
                output_line['event'] = 'reboot'
                output_line['time'] = ' '.join(linedata[2:5])
                if len(linedata) > 6:
                    output_line['pid'] = linedata[6]
                raw_output.append(output_line)
                continue

            # mac and BSD print the terminal state in rows without a user, too
            if boot_row and len(linedata) > 1 and linedata[0] in '+-?':
                linedata.pop(0)

            # linux reboot line
            if boot_row and ''.join(linedata[0:2]) == 'systemboot':
                output_line['event'] = 'reboot'
                output_line['time'] = ' '.join(linedata[2:_time_end(linedata, 2)])
                raw_output.append(output_line)
                continue

            # linux login line
            if linedata[0] == 'LOGIN' and any(x.startswith('id=') for x in linedata[2:]):
                time_end = _time_end(linedata, 2)
                if len(linedata) > time_end:
                    output_line['event'] = 'login'
                    output_line['tty'] = linedata[1]
                    output_line['time'] = ' '.join(linedata[2:time_end])
                    output_line['pid'] = linedata[time_end]
                    if len(linedata) > time_end + 1:
                        output_line['comment'] = ' '.join(linedata[time_end + 1:])
                    raw_output.append(output_line)
                    continue

            # linux run-level
            if run_level_row and linedata[0] == 'run-level':
                output_line['event'] = ' '.join(linedata[0:2])
                output_line['time'] = ' '.join(linedata[2:_time_end(linedata, 2)])
                raw_output.append(output_line)
                continue

            # mac run-level (ignore because not enough useful info)
            if blank_name and len(linedata) > 1 and linedata[1] == 'run-level':
                continue

            # lines with no user information: blank NAME column or pts lines
            if blank_name or linedata[0].startswith('pts/'):
                if _has_month(linedata, 0) or re.match(r'\d{4}-\d\d-\d\d$', linedata[0]):
                    # blank LINE column, too
                    tty_end = 0
                else:
                    output_line['tty'] = linedata[0]
                    tty_end = 1

                time_end = _time_end(linedata, tty_end)
                output_line['time'] = ' '.join(linedata[tty_end:time_end])
                linedata = linedata[time_end:]

                if linedata and _IDLE_RE.fullmatch(linedata[0]):
                    output_line['idle'] = linedata.pop(0)

                if linedata and _PID_RE.fullmatch(linedata[0]):
                    output_line['pid'] = linedata.pop(0)

                output_line['comment'] = ' '.join(linedata)
                raw_output.append(output_line)
                continue

            # some output contains process name between the username and pts
            # pull the process name for use later if we can find it
            user_process = None
            if re.match(r'^\S+\s+[^\s+-]+\s+pts\/\d+\s', line):
                user_process = linedata.pop(1)

            # user logins
            output_line['user'] = linedata.pop(0)

            if linedata[0] in '+-?':
                output_line['writeable_tty'] = linedata.pop(0)

            # the LINE column of `who am i` is blank on mac and BSD if the
            # terminal has no login record
            if not _has_month(linedata, 0):
                output_line['tty'] = linedata.pop(0)

            if user_process:
                output_line['process'] = user_process

            # mac
            if _has_month(linedata, 0):
                output_line['time'] = ' '.join([linedata.pop(0),
                                                linedata.pop(0),
                                                linedata.pop(0)])
            # linux
            else:
                output_line['time'] = ' '.join([linedata.pop(0),
                                                linedata.pop(0)])

            # if the rest of the data is within parens, then it's the remote IP or console
            if len(linedata) > 1 and ' '.join(linedata).startswith('(') and ' '.join(linedata).endswith(')'):
                output_line['from'] = ' '.join(linedata)[1:-1]
                raw_output.append(output_line)
                linedata = []
                continue

            # if just one more field, then it's the remote IP or the idle time
            if len(linedata) == 1 and not _IDLE_RE.fullmatch(linedata[0]):
                output_line['from'] = linedata[0].replace('(', '').replace(')', '')
                raw_output.append(output_line)
                continue

            # extended info: idle
            if len(linedata) > 0:
                output_line['idle'] = linedata.pop(0)

            # extended info: pid (mac and BSD leave it out with -T)
            if len(linedata) > 0 and _PID_RE.fullmatch(linedata[0]):
                output_line['pid'] = linedata.pop(0)

            # extended info is from
            if len(linedata) > 0 and linedata[0].startswith('('):
                output_line['from'] = linedata[0].replace('(', '').replace(')', '')

            # else, extended info is comment
            elif len(linedata) > 0:
                output_line['comment'] = ' '.join(linedata)

            raw_output.append(output_line)

    return raw_output if raw else _process(raw_output)
