r"""jc - JSON Convert `jobs` command output parser

Also supports the `-l` option. The output of bash, zsh, ksh, and dash is
supported.

The "Magic" syntax is not supported since the `jobs` command is a shell
builtin.

Usage (cli):

    $ jobs | jc --jobs

Usage (module):

    import jc
    result = jc.parse('jobs', jobs_command_output)

Schema:

    [
      {
        "job_number":   integer,
        "pid":          integer,
        "history":      string,
        "status":       string,
        "command":      string
      }
    ]

    `status` includes the exit code or the detail the shell prints with it
    (e.g. `Exit 1` or `Stopped (tty input)`)

    Pipelines printed with one line per process have one object per process,
    with the `job_number` and `history` of the job.

Example:

    $ jobs -l | jc --jobs -p
    [
      {
        "job_number": 1,
        "pid": 5283,
        "status": "Running",
        "command": "sleep 10000 &"
      },
      {
        "job_number": 2,
        "pid": 5284,
        "status": "Running",
        "command": "sleep 10100 &"
      },
      {
        "job_number": 3,
        "pid": 5285,
        "history": "previous",
        "status": "Running",
        "command": "sleep 10001 &"
      },
      {
        "job_number": 4,
        "pid": 5286,
        "history": "current",
        "status": "Running",
        "command": "sleep 10112 &"
      }
    ]

    $ jobs -l | jc --jobs -p -r
    [
      {
        "job_number": "1",
        "pid": "19510",
        "status": "Running",
        "command": "sleep 1000 &"
      },
      {
        "job_number": "2",
        "pid": "19511",
        "status": "Running",
        "command": "sleep 1001 &"
      },
      {
        "job_number": "3",
        "pid": "19512",
        "history": "previous",
        "status": "Running",
        "command": "sleep 1002 &"
      },
      {
        "job_number": "4",
        "pid": "19513",
        "history": "current",
        "status": "Running",
        "command": "sleep 1003 &"
      }
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`jobs` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['jobs']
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
    int_list = {'job_number', 'pid'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

    return proc_data


# [1]   Running      sleep 11 &       bash
# [1]-   123 Running      sleep 11 &  bash -l
# [1]  + 123 running    sleep 11      zsh -l
_JOB_ROW = re.compile(r'\[(?P<job>\d+)\][ \t]*(?P<history>[+-]?)[ \t]*(?:(?P<pid>\d+)[ \t]+)?(?P<rest>.*)', re.DOTALL)

# the other processes of a pipeline with -l. The status is left blank by bash
# and dash if it is the same as the status of the process before it.
_PROCESS_ROW = re.compile(r'[ \t]+(?P<pid>\d+)(?P<gap>[ \t]+)(?P<rest>.*)', re.DOTALL)

# A status that is longer than the padding has one space or none before the
# command, so the names with several words are matched. They are the strsignal()
# texts of Linux, macOS, and BSD (used by bash and dash) and the names in ksh.
_SIGNAL_STATUS = re.compile(r"""
    (?P<signal>
        (?:
            Abort[ ]trap |
            Alarm[ ](?:call|clock) |
            Bad[ ]system[ ]call |
            Broken[ ][Pp]ipe |
            Bus[ ]error |
            (?:CPU[ ]time|Cputime|File[ ]size|Filesize)[ ]limit[ ]exceeded |
            EMT[ ]trap |
            Exceeded[ ](?:CPU[ ]time|file[ ]size)[ ]limit |
            Floating[ ](?:point[ ])?exception |
            (?:Highest|Lowest)[ ]priority[ ]realtime[ ]signal |
            I/O[ ]possible |
            IO[ ]signal |
            Illegal[ ]instruction |
            Memory[ ]fault |
            Polling[ ]alarm |
            Power[ ]fail(?:ure)? |
            (?:Profiling|Virtual)[ ](?:timer[ ]expired|time[ ]alarm) |
            (?:Real-time[ ]signal|Signal|Unknown[ ]signal)[ ]\#?\d+ |
            Segmentation[ ]fault |
            Stack[ ][Ff]ault |
            Trace/(?:breakpoint|BPT)[ ]trap |
            User[ ](?:defined[ ])?signal[ ]\d
        )
        # macOS and BSD add the signal number
        (?: :[ ]\d+ | (?=[ (]|$) )
        |
        # Quit, Aborted, etc. only need this if a core file was written
        [^\s(]+ (?=[ ]*\(core[ ]?dump)
    )
    (?:[ ]*(?P<core>\(core[ ]dumped\)|\(coredump\)))?
""", re.VERBOSE)


def _split_status(text):
    """
    Split the status from the command. The status can have several words, so
    it ends after the name of a signal or at the padding that lines up the
    commands.
    """
    signal = _SIGNAL_STATUS.match(text)

    if signal:
        status, command = signal.group('signal'), text[signal.end():]

        if signal.group('core'):
            status = f'{status} {signal.group("core")}'

    elif '  ' in text:
        status, command = text.split('  ', maxsplit=1)
    else:
        status, _, command = text.partition(' ')

    return status, command.strip(' ')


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

        history = {'+': 'current', '-': 'previous'}

        for line in cleandata:
            last = raw_output[-1] if raw_output else {}
            job = _JOB_ROW.match(line)
            process = _PROCESS_ROW.match(line) if 'pid' in last else None

            if job:
                output_line = {'job_number': job.group('job')}

                if job.group('pid'):
                    output_line['pid'] = job.group('pid')

                if job.group('history'):
                    output_line['history'] = history[job.group('history')]

                rest = job.group('rest').lstrip()
                output_line['status'], output_line['command'] = _split_status(rest)

            elif process:
                output_line = dict(last, pid=process.group('pid'))

                if len(process.group('gap')) > 1:
                    output_line['command'] = process.group('rest').strip(' ')
                else:
                    output_line['status'], output_line['command'] = _split_status(process.group('rest'))

            # zsh prints one line per process without -l if their status differs
            elif last.get('command', '').endswith('|') and line.startswith(' '):
                output_line = dict(last)
                output_line['status'], output_line['command'] = _split_status(line.lstrip())

            # the command has a line break
            elif last:
                last['command'] += '\n' + line
                continue

            else:
                raise ParseError('Not jobs data')

            raw_output.append(output_line)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
