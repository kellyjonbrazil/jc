r"""jc - JSON Convert `systemctl list-timers` command output
parser

The `next_epoch` and `last_epoch` calculated timestamp fields are naive.
(i.e. based on the local time of the system the parser is run on)

The `next_epoch_utc` and `last_epoch_utc` calculated timestamp fields are
timezone-aware and are only available if the timezone field is UTC.

Usage (cli):

    $ systemctl list-timers | jc --systemctl-lt

or

    $ jc systemctl list-timers

Usage (module):

    import jc
    result = jc.parse('systemctl_lt', systemctl_lt_command_output)

Schema:

    [
      {
        "next":             string/null,
        "next_epoch":       integer/null,   # naive timestamp
        "next_epoch_utc":   integer/null,   # timezone-aware timestamp
        "left":             string/null,
        "last":             string/null,
        "last_epoch":       integer/null,   # naive timestamp
        "last_epoch_utc":   integer/null,   # timezone-aware timestamp
        "passed":           string/null,
        "unit":             string,
        "activates":        string/null
      }
    ]

    Values that systemctl prints as `-` or `n/a` are null. The words `left`
    and `ago` are part of the `left` and `passed` strings if this version of
    systemctl prints them.

Examples:

    $ systemctl list-timers | jc --systemctl-lt -p
    [
      {
        "next": "Fri 2027-01-01 00:00:00 UTC",
        "left": "22h left",
        "last": "Thu 2026-12-31 01:12:55 UTC",
        "passed": "2min 35s ago",
        "unit": "dpkg-db-backup.timer",
        "activates": "dpkg-db-backup.service",
        "next_epoch": 1798790400,
        "next_epoch_utc": 1798761600,
        "last_epoch": 1798708375,
        "last_epoch_utc": 1798679575
      },
      ...
    ]

    $ systemctl list-timers | jc --systemctl-lt -p -r
    [
      {
        "next": "Fri 2027-01-01 00:00:00 UTC",
        "left": "22h left",
        "last": "Thu 2026-12-31 01:12:55 UTC",
        "passed": "2min 35s ago",
        "unit": "dpkg-db-backup.timer",
        "activates": "dpkg-db-backup.service"
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`systemctl list-timers` command parser'
    author = 'Rachi40'
    author_email = 'Rachi40@users.noreply.github.com'
    compatible = ['linux']
    magic_commands = ['systemctl list-timers']
    tags = ['command']


__version__ = info.version


# The values contain spaces and newer versions of systemd align the LEFT and
# PASSED columns to the right, so find the columns by what they look like:
#
#   Thu 2026-12-31 03:46:19 UTC 2h 30min left n/a   n/a  apt.timer apt.service
#   Thu 2026-12-31 03:46:19 UTC     2h 30min -         - apt.timer apt.service
_NONE = r'-|n/a'
_TIME = r'[A-Z][a-z]{2} \d{4,}-\d\d-\d\d \d\d:\d\d:\d\d [^ ]+'
_SPAN = (
    r'(?:now|0|\d+(?:\.\d+)?(?:[a-z]+| (?:year|month|week|day)s?)'
    r'(?: \d+(?:\.\d+)?(?:[a-z]+| (?:year|month|week|day)s?))*)'
    r'(?: left| ago)?'
)
_ROW_RE = re.compile(
    rf' *(?P<next>{_NONE}|{_TIME})'
    rf' +(?P<left>{_NONE}|{_SPAN})'
    rf' +(?P<last>{_NONE}|{_TIME})'
    rf' +(?P<passed>{_NONE}|{_SPAN})'
    r' +(?P<unit>[^ ]+)'
    r'(?: +(?P<activates>[^ ].*?))? *',
    re.ASCII
)
_HEADER = ['NEXT', 'LEFT', 'LAST', 'PASSED', 'UNIT', 'ACTIVATES']


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    for entry in proc_data:
        for key in ('next', 'left', 'last', 'passed', 'activates'):
            if entry[key] in ('-', 'n/a', ''):
                entry[key] = None

        for key in ('next', 'last'):
            epoch = epoch_utc = None

            if entry[key]:
                # leave out the weekday and the name of a local timezone
                # (e.g. `Thu 2026-12-31 03:46:19 -03`)
                _, date, time, tz = entry[key].split(' ')
                text = f'{date} {time} {tz}' if tz in ('UTC', 'GMT') else f'{date} {time}'
                ts = jc.utils.timestamp(text, format_hint=(7255, 7250))
                epoch, epoch_utc = ts.naive, ts.utc

            entry[key + '_epoch'] = epoch
            entry[key + '_epoch_utc'] = epoch_utc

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

    if jc.utils.has_data(data):

        for line in filter(None, jc.utils.splitlines(data)):
            if line.split() == _HEADER:
                continue

            if re.match(r'\d+ timers? listed\.', line):
                break

            row = _ROW_RE.fullmatch(line)

            if not row:
                raise ParseError(
                    f'Not a line of `systemctl list-timers`: {line!r}'
                )

            raw_output.append(row.groupdict(default=''))

    if raw:
        return raw_output
    else:
        return _process(raw_output)
