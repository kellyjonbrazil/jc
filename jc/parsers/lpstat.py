r"""jc - JSON Convert `lpstat` command parser

> Note: The output must be in English (e.g. run `lpstat` with `LC_ALL=C`).
> Lines the parser does not recognize, such as `lpstat -l` details, are
> skipped with a warning.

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
          "members": [
                                            string
          ],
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
          "reasons": [
                                            string
          ]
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
          "accepting_requests_since_epoch": 1796015702,
          "status": "idle",
          "printing_job": null,
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "enabled_since_epoch": 1796015702,
          "disabled_since": null,
          "disabled_since_epoch": null,
          "reasons": []
        },
        {
          "printer": "Basement",
          "members": [],
          "device": "socket://192.0.2.20:9100",
          "accepting": false,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "idle",
          "printing_job": null,
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "enabled_since_epoch": 1796015702,
          "disabled_since": null,
          "disabled_since_epoch": null,
          "reasons": [
            "Moving to the new office"
          ]
        },
        {
          "printer": "Front_Desk",
          "members": [],
          "device": "lpd://192.0.2.15/queue",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "disabled",
          "printing_job": null,
          "enabled_since": null,
          "enabled_since_epoch": null,
          "disabled_since": "Sun Nov 29 21:15:02 2026",
          "disabled_since_epoch": 1796015702,
          "reasons": [
            "Out of toner"
          ]
        },
        {
          "printer": "Lab_Printer",
          "members": [],
          "device": "ipp://lab-printer.example.com:631/ipp/print",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "disabled",
          "printing_job": null,
          "enabled_since": null,
          "enabled_since_epoch": null,
          "disabled_since": "Sun Nov 29 21:15:02 2026",
          "disabled_since_epoch": 1796015702,
          "reasons": [
            "Paused"
          ]
        },
        {
          "printer": "Office_Printer",
          "members": [],
          "device": "socket://127.0.0.1:9100",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "printing",
          "printing_job": "Office_Printer-4",
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "enabled_since_epoch": 1796015702,
          "disabled_since": null,
          "disabled_since_epoch": null,
          "reasons": [
            "The printer may not exist or is unavailable at this time."
          ]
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


_DOW = r'(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)'
_MONTH = r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)'

# CUPS dates: C locale and en_US locale
_DATE_C = rf'{_DOW} {_MONTH} [ \d]?\d \d{{2}}:\d{{2}}:\d{{2}} \d{{4}}'
_DATE_EN = (
    rf'{_DOW} \d{{1,2}} {_MONTH} \d{{4}} \d{{2}}:\d{{2}}:\d{{2}} [AP]M'
    rf'(?: (?:[A-Za-z]{{2,6}}(?:[+-]\d{{1,2}}(?::?\d{{2}})?)?|[+-]\d{{2}}:?\d{{2}}))?'
)
_DATE_SUFFIX_RE = re.compile(rf'(?:{_DATE_EN}|{_DATE_C})$')
_JOB_RE = re.compile(r'^\S+-\d+$')
_SIZE_RE = re.compile(r'[0-9]+')

# tab-indented detail lines printed by `lpstat -l` and `lpstat -D`
_LONG_DETAIL_PREFIXES = (
    'Form mounted:',
    'Description:',
    'Make and Model:',
    'Alerts:',
    'Location:',
    'queued for '
)


def _epoch(date_string):
    """Return the naive epoch for a CUPS date string, or None."""
    if date_string is None:
        return None
    return jc.utils.timestamp(date_string).naive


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

    if 'printers' in proc_data:
        processed_printers = []
        for printer in proc_data['printers']:
            accepting = printer.get('accepting')
            if accepting is not None:
                accepting = accepting == 'accepting'

            processed_printers.append({
                'printer': printer.get('printer'),
                'members': printer.get('members', []),
                'device': printer.get('device'),
                'accepting': accepting,
                'accepting_requests_since': printer.get('accepting_requests_since'),
                'accepting_requests_since_epoch': _epoch(printer.get('accepting_requests_since')),
                'status': printer.get('status'),
                'printing_job': printer.get('printing_job'),
                'enabled_since': printer.get('enabled_since'),
                'enabled_since_epoch': _epoch(printer.get('enabled_since')),
                'disabled_since': printer.get('disabled_since'),
                'disabled_since_epoch': _epoch(printer.get('disabled_since')),
                'reasons': printer.get('reasons', [])
            })
        proc_data['printers'] = processed_printers

    if 'jobs' in proc_data:
        processed_jobs = []
        for job in proc_data['jobs']:
            processed_jobs.append({
                'job': job.get('job'),
                'printer': job.get('printer'),
                'user': job.get('user'),
                'size': int(job['size']) if job.get('size') is not None else None,
                'submitted': job.get('submitted'),
                'submitted_epoch': _epoch(job.get('submitted'))
            })
        proc_data['jobs'] = processed_jobs

    return proc_data


def _get_printer(printers, name):
    """Return the mutable dictionary for a printer or class name."""
    if name not in printers:
        printers[name] = {
            'printer': name,
            'members': [],
            'device': None,
            'accepting': None,
            'accepting_requests_since': None,
            'status': None,
            'printing_job': None,
            'enabled_since': None,
            'disabled_since': None,
            'reasons': []
        }
    return printers[name]


def _clean_date(date_string):
    """Remove the trailing state message indicator (' -') from a date."""
    date_string = date_string.rstrip(' \t')
    if date_string.endswith(' -'):
        date_string = date_string[:-2].rstrip(' \t')
    return date_string


def _parse_job_line(line):
    """
    Parse a queued job line from the right: the date at the end, the size as
    the last token before it, the job id as the first token, and the user
    name (which can contain spaces) as everything in between. Return None if
    the line is not a job line.
    """
    date_match = _DATE_SUFFIX_RE.search(line)
    if not date_match:
        return None

    prefix = line[:date_match.start()]
    end = len(prefix)
    while end > 0 and prefix[end - 1] in ' \t':
        end -= 1

    size_start = end
    while size_start > 0 and prefix[size_start - 1] not in ' \t':
        size_start -= 1
    size = prefix[size_start:end]
    if size_start == 0 or not _SIZE_RE.fullmatch(size):
        return None

    user_end = size_start
    while user_end > 0 and prefix[user_end - 1] in ' \t':
        user_end -= 1

    job_end = 0
    while job_end < user_end and prefix[job_end] not in ' \t':
        job_end += 1
    if job_end == 0 or job_end == user_end:
        return None

    job = prefix[:job_end]
    if not _JOB_RE.match(job):
        return None

    user_start = job_end
    while user_start < user_end and prefix[user_start] in ' \t':
        user_start += 1

    user = prefix[user_start:user_end]
    if not user:
        return None

    return {
        'job': job,
        'printer': job.rsplit('-', 1)[0],
        'user': user,
        'size': size,
        'submitted': line[date_match.start():]
    }


def _warn_skipped(line, quiet):
    """Print a warning for a line the parser does not recognize."""
    if not quiet:
        jc.utils.warning_message([f'Skipping unrecognized line: {line}'])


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
    reason_sets = {}

    for line in jc.utils.splitlines(data):
        line = line.rstrip(' \t')

        if not line.strip(' \t'):
            continue

        if line[0] in (' ', '\t'):
            value = line.strip(' \t')
            if not value:
                continue
            if pending is None:
                _warn_skipped(value, quiet)
                continue
            entry, field = pending
            if field == 'members':
                entry['members'].append(value)
            elif value.startswith(_LONG_DETAIL_PREFIXES):
                # `lpstat -l` details are not supported; skip the rest of
                # the detail lines after the first one
                _warn_skipped(value, quiet)
                pending = None
            else:
                seen = reason_sets.setdefault(entry['printer'], set())
                if value not in seen:
                    seen.add(value)
                    entry['reasons'].append(value)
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

        job = _parse_job_line(line)
        if job:
            jobs.append(job)
            continue

        _warn_skipped(line, quiet)

    if printers:
        raw_output['printers'] = list(printers.values())

    if jobs:
        raw_output['jobs'] = jobs

    return raw_output if raw else _process(raw_output)
