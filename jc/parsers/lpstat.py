r"""jc - JSON Convert `lpstat` command output parser

Usage (cli):

    $ lpstat -t | jc --lpstat

or

    $ jc lpstat -t

Usage (module):

    import jc
    result = jc.parse('lpstat', lpstat_command_output)

Schema:

    {
      "scheduler_running":   boolean/null,
      "default_destination": string/null,
      "printers": [
        {
          "printer":                        string,
          "members":                        [string],
          "device":                         string/null,
          "accepting":                      boolean/null,
          "accepting_requests_since":       string/null,
          "accepting_requests_since_epoch": integer/null,
          "status":                         string/null,
          "printing_job":                   string/null,
          "enabled_since":                  string/null,
          "enabled_since_epoch":            integer/null,
          "disabled_since":                 string/null,
          "disabled_since_epoch":           integer/null,
          "reasons":                        [string]
        }
      ],
      "jobs": [
        {
          "job":             string,
          "printer":         string,
          "user":            string,
          "size":            integer/null,
          "submitted":       string/null,
          "submitted_epoch": integer/null
        }
      ]
    }

Examples:

    $ lpstat -t | jc --lpstat -p
    {
      "scheduler_running": true,
      "default_destination": "Office_Printer",
      "printers": [
        {
          "printer": "All_Printers",
          "members": [
            "Lab_Printer",
            "Front_Desk"
          ],
          "device": "///dev/null",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "status": "idle",
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "enabled_since_epoch": 1796015702
        },
        {
          "printer": "Basement",
          "device": "socket://192.0.2.20:9100",
          "accepting": false,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "reasons": [
            "Moving to the new office"
          ],
          "status": "idle",
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "enabled_since_epoch": 1796015702
        },
        {
          "printer": "Front_Desk",
          "device": "lpd://192.0.2.15/queue",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "status": "disabled",
          "disabled_since": "Sun Nov 29 21:15:02 2026",
          "reasons": [
            "Out of toner"
          ],
          "accepting_requests_since_epoch": 1796015702,
          "disabled_since_epoch": 1796015702
        },
        {
          "printer": "Lab_Printer",
          "device": "ipp://lab-printer.example.com:631/ipp/print",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "status": "disabled",
          "disabled_since": "Sun Nov 29 21:15:02 2026",
          "reasons": [
            "Paused"
          ],
          "accepting_requests_since_epoch": 1796015702,
          "disabled_since_epoch": 1796015702
        },
        {
          "printer": "Office_Printer",
          "device": "socket://127.0.0.1:9100",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "status": "printing",
          "printing_job": "Office_Printer-4",
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "reasons": [
            "The printer may not exist or is unavailable at this time."
          ],
          "accepting_requests_since_epoch": 1796015702,
          "enabled_since_epoch": 1796015702
        }
      ],
      "jobs": [
        {
          "job": "Lab_Printer-1",
          "printer": "Lab_Printer",
          "user": "root",
          "size": 1024,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        },
        {
          "job": "Lab_Printer-2",
          "printer": "Lab_Printer",
          "user": "alice",
          "size": 19456,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        },
        {
          "job": "Front_Desk-3",
          "printer": "Front_Desk",
          "user": "root",
          "size": 1024,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        },
        {
          "job": "Office_Printer-4",
          "printer": "Office_Printer",
          "user": "root",
          "size": 1024,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        }
      ]
    }

or

    $ lpstat -o | jc --lpstat -p -r
    {
      "jobs": [
        {
          "job": "Lab_Printer-1",
          "printer": "Lab_Printer",
          "user": "root",
          "size": "1024",
          "submitted": "Sun Nov 29 21:15:02 2026"
        }
      ]
    }
"""
import re
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`lpstat` command parser'
    author = 'PerryLink'
    author_email = 'PerryLink@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    magic_commands = [
        'lpstat -t',
        'lpstat -p',
        'lpstat -o',
        'lpstat -a',
        'lpstat -c',
        'lpstat -d',
        'lpstat -r',
        'lpstat -v'
    ]
    tags = ['command']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    if 'scheduler_running' in proc_data:
        proc_data['scheduler_running'] = proc_data['scheduler_running'] == 'running'

    for printer in proc_data.get('printers', []):
        if 'accepting' in printer:
            printer['accepting'] = printer['accepting'] == 'accepting'

        for key in ('accepting_requests_since', 'enabled_since', 'disabled_since'):
            if key in printer:
                timestamp = jc.utils.timestamp(printer[key])
                if timestamp.naive is not None:
                    printer[key + '_epoch'] = timestamp.naive

    for job in proc_data.get('jobs', []):
        if 'size' in job:
            job['size'] = int(job['size'])

        if 'submitted' in job:
            timestamp = jc.utils.timestamp(job['submitted'])
            if timestamp.naive is not None:
                job['submitted_epoch'] = timestamp.naive

    return proc_data


def _get_printer(printers, name):
    """Return the mutable dictionary for a printer or class name."""
    if name not in printers:
        printers[name] = {'printer': name}
    return printers[name]


def _clean_date(date_string):
    """Remove the trailing state message indicator (' -') from a date."""
    date_string = date_string.rstrip()
    if date_string.endswith(' -'):
        date_string = date_string[:-2].rstrip()
    return date_string


def parse(data, raw=False, quiet=False):
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        Dictionary. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    if not jc.utils.has_data(data):
        return {}

    raw_output = {}
    printers = {}
    jobs = []
    pending = None

    for line in jc.utils.splitlines(data):
        line = line.rstrip()

        if not line.strip():
            continue

        if line[0] in (' ', '\t'):
            value = line.strip(' \t')
            if pending is None or not value:
                continue
            entry, field = pending
            if field == 'members':
                entry.setdefault('members', []).append(value)
            else:
                reasons = entry.setdefault('reasons', [])
                if value not in reasons:
                    reasons.append(value)
            continue

        pending = None

        if line == 'scheduler is running':
            raw_output['scheduler_running'] = 'running'
            continue

        if line == 'scheduler is not running':
            raw_output['scheduler_running'] = 'not running'
            continue

        if line == 'no system default destination':
            raw_output['default_destination'] = None
            continue

        match = re.match(r'^system default destination: (.+)$', line)
        if match:
            raw_output['default_destination'] = match.group(1)
            continue

        match = re.match(r'^members of class (.+):$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer.setdefault('members', [])
            pending = (printer, 'members')
            continue

        match = re.match(r'^device for (.+?): (.+)$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer['device'] = match.group(2)
            continue

        match = re.match(r'^(.+?) not accepting requests since (.+)$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer['accepting'] = 'not accepting'
            printer['accepting_requests_since'] = _clean_date(match.group(2))
            pending = (printer, 'reasons')
            continue

        match = re.match(r'^(.+?) accepting requests since (.+)$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer['accepting'] = 'accepting'
            printer['accepting_requests_since'] = _clean_date(match.group(2))
            pending = (printer, 'reasons')
            continue

        match = re.match(r'^printer (.+?) is idle\.[ \t]+enabled since (.+)$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer['status'] = 'idle'
            printer['enabled_since'] = _clean_date(match.group(2))
            pending = (printer, 'reasons')
            continue

        match = re.match(r'^printer (.+?) now printing (\S+)\.[ \t]+enabled since (.+)$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer['status'] = 'printing'
            printer['printing_job'] = match.group(2)
            printer['enabled_since'] = _clean_date(match.group(3))
            pending = (printer, 'reasons')
            continue

        match = re.match(r'^printer (.+?) disabled since (.+)$', line)
        if match:
            printer = _get_printer(printers, match.group(1))
            printer['status'] = 'disabled'
            printer['disabled_since'] = _clean_date(match.group(2))
            pending = (printer, 'reasons')
            continue

        match = re.match(r'^(\S+-\d+)[ \t]+(\S+)[ \t]+(\d+)[ \t]+(.+)$', line)
        if match:
            jobs.append(
                {
                    'job': match.group(1),
                    'printer': match.group(1).rsplit('-', 1)[0],
                    'user': match.group(2),
                    'size': match.group(3),
                    'submitted': match.group(4),
                }
            )

    if printers:
        raw_output['printers'] = list(printers.values())

    if jobs:
        raw_output['jobs'] = jobs

    return raw_output if raw else _process(raw_output)
