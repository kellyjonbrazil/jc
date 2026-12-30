r"""jc - JSON Convert `/usr/bin/time` command output parser

Output from `/usr/bin/time` is sent to `STDERR`, so the `-o` option can be
used to redirect the output to a file that can be read by `jc`.

Alternatively, the output from `/usr/bin/time` can be redirected to `STDOUT`
so `jc` can receive it.

> Note: `/usr/bin/time` is similar but different from the `time` builtin of
> the shell. The default output of the Bash, Ksh, and Zsh builtins is also
> supported (e.g. `{ time sleep 2; } 2>&1 | jc --time`). Zsh prints a line for
> each command of a pipeline, which is not supported.

The output of the BusyBox `time` command is supported, too.

Usage (cli):

    $ /usr/bin/time -o timefile.out sleep 2; cat timefile.out | \\
      jc --time -p

Usage (module):

    import jc
    result = jc.parse('time', time_command_output)

Schema:

Source: https://www.freebsd.org/cgi/man.cgi?query=getrusage,
https://man7.org/linux/man-pages/man1/time.1.html

    {
      "real_time":                          float,
      "user_time":                          float,
      "system_time":                        float,
      "elapsed_time":                       string,
      "elapsed_time_hours":                 integer,
      "elapsed_time_minutes":               integer,
      "elapsed_time_seconds":               integer,
      "elapsed_time_centiseconds":          integer,
      "elapsed_time_total_seconds":         float,
      "cpu_percent":                        integer,   # null if ?
      "average_shared_text_size":           integer,
      "average_unshared_data_size":         integer,
      "average_unshared_stack_size":        integer,
      "average_shared_memory_size":         integer,
      "maximum_resident_set_size":          integer,
      "block_input_operations":             integer,   # [0]
      "block_output_operations":            integer,   # [1]
      "major_pagefaults":                   integer,
      "minor_pagefaults":                   integer,
      "swaps":                              integer,
      "page_reclaims":                      integer,
      "page_faults":                        integer,
      "messages_sent":                      integer,
      "messages_received":                  integer,
      "signals_received":                   integer,
      "voluntary_context_switches":         integer,
      "involuntary_context_switches":       integer,
      "instructions_retired":               integer,
      "cycles_elapsed":                     integer,
      "peak_memory_footprint":              integer,
      "command_being_timed":                string,
      "average_stack_size":                 integer,
      "average_total_size":                 integer,
      "average_resident_set_size":          integer,
      "signals_delivered":                  integer,
      "page_size":                          integer,
      "exit_status":                        integer,   # [2]
      "terminated_by_signal":               integer    # [3]
    }

    [0] aka File system inputs
    [1] aka File system outputs
    [2] With GNU `time`, only exists in the default style if it is not 0
    [3] Signal number. Only exists if GNU `time` reports that a signal
        terminated the command. `exit_status` is 0 with `--verbose` then

Examples:

    $ /usr/bin/time --verbose -o timefile.out sleep 2; cat timefile.out | \\
      jc --time -p
    {
      "command_being_timed": "sleep 2",
      "user_time": 0.0,
      "system_time": 0.0,
      "cpu_percent": 0,
      "elapsed_time": "0:02.00",
      "average_shared_text_size": 0,
      "average_unshared_data_size": 0,
      "average_stack_size": 0,
      "average_total_size": 0,
      "maximum_resident_set_size": 2084,
      "average_resident_set_size": 0,
      "major_pagefaults": 0,
      "minor_pagefaults": 72,
      "voluntary_context_switches": 2,
      "involuntary_context_switches": 1,
      "swaps": 0,
      "block_input_operations": 0,
      "block_output_operations": 0,
      "messages_sent": 0,
      "messages_received": 0,
      "signals_delivered": 0,
      "page_size": 4096,
      "exit_status": 0,
      "elapsed_time_hours": 0,
      "elapsed_time_minutes": 0,
      "elapsed_time_seconds": 2,
      "elapsed_time_centiseconds": 50,
      "elapsed_time_total_seconds": 2.5
    }

    $ /usr/bin/time --verbose -o timefile.out sleep 2; cat timefile.out | \\
      jc --time -p -r
    {
      "command_being_timed": "\"sleep 2\"",
      "user_time": "0.00",
      "system_time": "0.00",
      "cpu_percent": "0",
      "elapsed_time": "0:02.00",
      "average_shared_text_size": "0",
      "average_unshared_data_size": "0",
      "average_stack_size": "0",
      "average_total_size": "0",
      "maximum_resident_set_size": "2084",
      "average_resident_set_size": "0",
      "major_pagefaults": "0",
      "minor_pagefaults": "72",
      "voluntary_context_switches": "2",
      "involuntary_context_switches": "0",
      "swaps": "0",
      "block_input_operations": "0",
      "block_output_operations": "0",
      "messages_sent": "0",
      "messages_received": "0",
      "signals_delivered": "0",
      "page_size": "4096",
      "exit_status": "0"
    }
"""
import re
import jc.utils
from jc.exceptions import ParseError

# Bash and Ksh builtin: `real 0m1.500s`
# BusyBox: `real 0m 1.50s`, or `real 1h 0m 01s` from one hour on
_SHELL_RE = re.compile(r'(real|user|sys)\s+(\d+m ?\d+\.\d+s|\d+h \d+m \d+s)\Z')

# Zsh builtin: `sleep 2  0.00s user 0.01s system 0% cpu 2.003 total`
_ZSH_RE = re.compile(r'(.*)  (\d+\.\d+)s user (\d+\.\d+)s system (\d+)% cpu ([\d:]+\.\d+) total\Z')

# BSD/macOS `time -h`: `0.20s`, `1m1.00s`, `2h3m4.00s`, `1d2h3m4.00s`. Units
# that are zero are left out and the decimal separator is the one of the locale.
_BSD_HUMAN_TIME = r'(?:\d+d)?(?:\d+h)?(?:\d+m)?\d+[.,]\d\ds'
_BSD_HUMAN_TIME_RE = re.compile(r'(?:(\d+)d)?(?:(\d+)h)?(?:(\d+)m)?(\d+)[.,](\d\d)s\Z')
_BSD_HUMAN_RE = re.compile(
    r'\s*(' + _BSD_HUMAN_TIME + r') real\s+(' + _BSD_HUMAN_TIME + r') user\s+(' + _BSD_HUMAN_TIME + r') sys\Z'
)

# GNU `time` prints this line first if the command fails
_FAILED_RE = re.compile(r'Command (exited with non-zero status|terminated by signal) (\d+)\Z')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.9'
    description = '`/usr/bin/time` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    tags = ['command']


__version__ = info.version


def _split_time(value):
    """Split `1:02.50`, `1m2.500s`, or `1h 2m 03s` at the units"""
    return re.split(r'[hm:] ?', value.rstrip('s'))


def _to_seconds(value):
    """Convert `1m2.500s`, `1h 2m 03s`, or `1:02.50` to seconds"""
    seconds = 0.0
    for part in _split_time(value):
        seconds = seconds * 60 + float(part)

    return round(seconds, 3)


def _bsd_human_to_seconds(value):
    """Convert `1d2h3m4.50s` of BSD `time -h` to seconds. None if it is another format."""
    human = _BSD_HUMAN_TIME_RE.match(value)
    if not human:
        return None

    days, hours, minutes, seconds, centiseconds = human.groups()
    total = int(days or 0) * 86400 + int(hours or 0) * 3600 + int(minutes or 0) * 60
    return round(total + int(seconds) + int(centiseconds) / 100, 3)


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    int_list = {
        'cpu_percent', 'average_shared_text_size', 'average_unshared_data_size',
        'average_unshared_stack_size', 'average_shared_memory_size', 'maximum_resident_set_size',
        'block_input_operations', 'block_output_operations', 'major_pagefaults', 'minor_pagefaults',
        'swaps', 'page_reclaims', 'page_faults', 'messages_sent', 'messages_received',
        'signals_received', 'voluntary_context_switches', 'involuntary_context_switches',
        'average_stack_size', 'average_total_size', 'average_resident_set_size',
        'signals_delivered', 'page_size', 'exit_status', 'instructions_retired', 'cycles_elapsed',
        'peak_memory_footprint', 'terminated_by_signal'
    }

    float_list = {'real_time', 'user_time', 'system_time'}

    if 'command_being_timed' in proc_data:
        proc_data['command_being_timed'] = proc_data['command_being_timed'][1:-1]

    if 'elapsed_time' in proc_data:
        *hours, minutes, ss = _split_time(proc_data['elapsed_time'])
        if '.' in ss:
            seconds, centiseconds = ss.split('.')
        else:
            seconds = ss
            centiseconds = '0'

        if hours:
            proc_data['elapsed_time_hours'] = jc.utils.convert_to_int(hours[0])
        else:
            proc_data['elapsed_time_hours'] = 0

        proc_data['elapsed_time_minutes'] = jc.utils.convert_to_int(minutes)
        proc_data['elapsed_time_seconds'] = jc.utils.convert_to_int(seconds)
        proc_data['elapsed_time_centiseconds'] = jc.utils.convert_to_int(centiseconds)
        proc_data['elapsed_time_total_seconds'] = (proc_data['elapsed_time_hours'] * 3600) + \
                                                  (proc_data['elapsed_time_minutes'] * 60) + \
                                                  (proc_data['elapsed_time_seconds']) + \
                                                  (proc_data['elapsed_time_centiseconds'] / 100)

    # convert ints and floats
    for key in proc_data:
        if key in int_list:
            proc_data[key] = jc.utils.convert_to_int(proc_data[key])

        if key in float_list:
            human_seconds = _bsd_human_to_seconds(proc_data[key])
            if human_seconds is not None:
                proc_data[key] = human_seconds
            elif re.search(r'\d[hm:] ?\d', proc_data[key]):
                proc_data[key] = _to_seconds(proc_data[key])
            else:
                proc_data[key] = jc.utils.convert_to_float(proc_data[key])

    return proc_data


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

    raw_output = {}

    if jc.utils.has_data(data):
        time_type = None     # linux_brief, linux_long, bsd_brief, bsd_long, posix
        failure = {}

        for line in filter(None, jc.utils.splitlines(data)):
            failed = _FAILED_RE.match(line)
            if failed:
                key = 'exit_status' if failed.group(1).startswith('exited') else 'terminated_by_signal'
                failure[key] = failed.group(2)
                continue

            shell = _SHELL_RE.match(line)
            if shell:
                key = {'real': 'real_time', 'user': 'user_time', 'sys': 'system_time'}[shell.group(1)]
                raw_output[key] = shell.group(2)
                continue

            zsh = _ZSH_RE.match(line)
            if zsh:
                if 'command_being_timed' in raw_output:
                    raise ParseError('Only the time of a single command is supported.')

                raw_output['command_being_timed'] = f'"{zsh.group(1)}"'
                raw_output['user_time'] = zsh.group(2)
                raw_output['system_time'] = zsh.group(3)
                raw_output['cpu_percent'] = zsh.group(4)
                raw_output['real_time'] = zsh.group(5)
                continue

            # BSD/OSX default style with -h:
            #         0.20s real              0.00s user              0.00s sys
            bsd_human = _BSD_HUMAN_RE.match(line)
            if bsd_human:
                raw_output['real_time'] = bsd_human.group(1)
                raw_output['user_time'] = bsd_human.group(2)
                raw_output['system_time'] = bsd_human.group(3)
                continue

            # linux default style:
            # 0.00user 0.00system 0:03.00elapsed 0%CPU (0avgtext+0avgdata 2148maxresident)k
            # 0inputs+0outputs (0major+71minor)pagefaults 0swaps
            # The label directly follows the time. `time -l` on newer macOS versions
            # prints a `cycles elapsed` line, which is not this style.
            if time_type != 'linux_brief' and re.search(r'\delapsed', line):
                time_type = 'linux_brief'

            # BSD/OSX default style:
            #         0.00 real         0.00 user         0.00 sys
            elif time_type != 'bsd_brief' and ' user ' in line:
                time_type = 'bsd_brief'

            elif time_type != 'linux_long' and 'Command' in line:
                time_type = 'linux_long'

            elif time_type != 'bsd_long' and 'maximum resident set size' in line:
                time_type = 'bsd_long'

            # POSIX compliant output:
            # real         0.00
            # user         0.00
            # sys          0.00
            elif time_type != 'posix' and line.startswith('real '):
                time_type = 'posix'

            # start parsing lines
            if time_type == 'linux_brief':
                if 'elapsed' in line:
                    line_num = 0
                else:
                    line_num = 1

                new_line = line.replace('+', ' ').replace('(', ' ').replace(')', ' ')\
                               .replace('user', ' ').replace('system', ' ').replace('elapsed', ' ')\
                               .replace('elapsed', ' ').replace('%CPU', ' ').replace('avgtext', ' ')\
                               .replace('avgdata', ' ').replace('maxresident', ' ').replace('inputs', ' ')\
                               .replace('outputs', ' ').replace('major', ' ').replace('minor', ' ')\
                               .replace('pagefaults', ' ').replace('swaps', ' ').replace('k', ' ')

                linux_brief_line = new_line.split()

                if line_num == 0:
                    raw_output['user_time'] = linux_brief_line[0]
                    raw_output['system_time'] = linux_brief_line[1]
                    raw_output['elapsed_time'] = linux_brief_line[2]
                    raw_output['cpu_percent'] = None if linux_brief_line[3] == '?' else linux_brief_line[3]
                    raw_output['average_shared_text_size'] = linux_brief_line[4]
                    raw_output['average_unshared_data_size'] = linux_brief_line[5]
                    raw_output['maximum_resident_set_size'] = linux_brief_line[6]
                else:
                    raw_output['block_input_operations'] = linux_brief_line[0]
                    raw_output['block_output_operations'] = linux_brief_line[1]
                    raw_output['major_pagefaults'] = linux_brief_line[2]
                    raw_output['minor_pagefaults'] = linux_brief_line[3]
                    raw_output['swaps'] = linux_brief_line[4]

            if time_type == 'posix':
                posix_line = line.split()
                if 'real' in line:
                    raw_output['real_time'] = posix_line[1]
                if 'user' in line:
                    raw_output['user_time'] = posix_line[1]
                if 'sys' in line:
                    raw_output['system_time'] = posix_line[1]

            if time_type == 'bsd_brief':
                bsd_brief_line = line.split()
                raw_output['real_time'] = bsd_brief_line[0]
                raw_output['user_time'] = bsd_brief_line[2]
                raw_output['system_time'] = bsd_brief_line[4]

            if time_type == 'bsd_long':
                bsd_long_line = line.split(maxsplit=1)
                key = bsd_long_line[1].replace(' ', '_')

                # fixup some key names
                if key == 'average_shared_text':
                    key = 'average_shared_text_size'

                value = bsd_long_line[0]
                raw_output[key] = value

            if time_type == 'linux_long':
                # cleanup key names: (h:mm:ss or m:ss)
                # line = line.replace('h:mm:ss', '', 1).replace('m:ss', '')
                linux_long_line = line.split(': ', maxsplit=1)
                key = linux_long_line[0].strip().lower().replace(' ', '_').replace('(', '').replace(')', '')\
                                        .replace('/', '_').replace(':', '_').replace('_kbytes', '')\
                                        .replace('_seconds', '').replace('socket_', '').replace('_bytes', '')

                # fixup some key names
                if key == 'file_system_inputs':
                    key = 'block_input_operations'

                if key == 'file_system_outputs':
                    key = 'block_output_operations'

                if key == 'percent_of_cpu_this_job_got':
                    key = 'cpu_percent'

                if key == 'elapsed_wall_clock_time_h_mm_ss_or_m_ss':
                    key = 'elapsed_time'

                if key == 'major_requiring_i_o_page_faults':
                    key = 'major_pagefaults'

                if key == 'minor_reclaiming_a_frame_page_faults':
                    key = 'minor_pagefaults'

                value = linux_long_line[1].replace('%', '')
                raw_output[key] = value

        raw_output.update(failure)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
