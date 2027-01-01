r"""jc - JSON Convert `systemctl` command output parser

Usage (cli):

    $ systemctl | jc --systemctl

or

    $ jc systemctl

Usage (module):

    import jc
    result = jc.parse('systemctl', systemctl_command_output)

Schema:

    [
      {
        "unit":          string,
        "load":          string,
        "active":        string,
        "sub":           string,
        "job":           string/null,
        "description":   string
      }
    ]

Examples:

    $ systemctl -a | jc --systemctl -p
    [
      {
        "unit": "proc-sys-fs-binfmt_misc.automount",
        "load": "loaded",
        "active": "active",
        "sub": "waiting",
        "job": null,
        "description": "Arbitrary Executable File Formats File System ..."
      },
      {
        "unit": "dev-block-8:2.device",
        "load": "loaded",
        "active": "active",
        "sub": "plugged",
        "job": null,
        "description": "LVM PV 3klkIj-w1qk-DkJi-0XBJ-y3o7-i2Ac-vHqWBM o..."
      },
      {
        "unit": "dev-cdrom.device",
        "load": "loaded",
        "active": "active",
        "sub": "plugged",
        "job": null,
        "description": "VMware_Virtual_IDE_CDROM_Drive"
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.9'
    description = '`systemctl` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['systemctl']
    tags = ['command']


__version__ = info.version


# status marker (a bullet, or '*' in a non-UTF-8 locale) in front of the unit
# name. Unit names are ASCII and have no '*', so a first field that is not
# ASCII or is '*' is never a unit name.
_MARKER_RE = re.compile(r'^ *(?:[^\x00-\x7f]+|\*)(?= )')


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    # nothing more to process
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

    # Clear any blank lines
    linedata = list(filter(None, jc.utils.splitlines(data)))
    raw_output = []

    if jc.utils.has_data(data):

        header_text = linedata[0]

        # older systemd versions (e.g. 237) print no header if no units are listed
        if header_text.startswith('0 loaded units listed'):
            return raw_output

        header_list = _MARKER_RE.sub('', header_text).lower().split()

        # other systemctl commands print other tables (e.g. `list-timers`)
        if header_list[:4] != ['unit', 'load', 'active', 'sub']:
            raise ParseError(
                'Missing the header line of the unit list (UNIT LOAD ACTIVE SUB '
                '...). Use the systemctl-lj, systemctl-ls, systemctl-lt, and '
                'systemctl-luf parsers for list-jobs, list-sockets, '
                'list-timers, and list-unit-files.'
            )

        # systemctl only prints the JOB column if any unit has a pending job.
        # It is blank for the other units, so find it by its position.
        job_start = None
        if header_list[4:] == ['job', 'description']:
            job_start = header_text.index(' JOB ') + 1
        elif header_list[4:] == ['description']:
            header_list.insert(4, 'job')

        raw_output = []

        for line in linedata[1:]:
            # remove the status marker, if any
            entry = _MARKER_RE.sub('', line)

            if entry.startswith(('LOAD   = ', 'Legend:')) or re.match(r'\d+ loaded units listed', entry):
                break

            else:
                # columns are separated by spaces. Any other whitespace
                # character is part of the description.
                has_job = job_start is not None and line[job_start:job_start + 1].strip(' ')
                entry_list = re.split(' +', entry.strip(' '), maxsplit=5 if has_job else 4)
                if header_list[4:5] == ['job'] and not has_job:
                    entry_list.insert(4, None)
                output_line = dict(zip(header_list, entry_list))
                raw_output.append(output_line)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
