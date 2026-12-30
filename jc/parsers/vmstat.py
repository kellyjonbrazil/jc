r"""jc - JSON Convert `vmstat` command output parser

Options supported: `-a`, `-w`, `-d`, `-t`, `-s`, `-D`, `-f`, `-S`

> Note: The `-m` and `-p` options are not supported.

The `epoch` calculated timestamp field is naive. (i.e. based on the local
time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is only
available if the timezone field is UTC.

Usage (cli):

    $ vmstat | jc --vmstat

or

    $ jc vmstat

Usage (module):

    import jc
    result = jc.parse('vmstat', vmstat_command_output)

Schema:

    [
      {
        "runnable_procs":                    integer,
        "uninterruptible_sleeping_procs":    integer,
        "virtual_mem_used":                  integer,
        "free_mem":                          integer,
        "buffer_mem":                        integer,
        "cache_mem":                         integer,
        "inactive_mem":                      integer,
        "active_mem":                        integer,
        "swap_in":                           integer,
        "swap_out":                          integer,
        "blocks_in":                         integer,
        "blocks_out":                        integer,
        "interrupts":                        integer,
        "context_switches":                  integer,
        "user_time":                         integer,
        "system_time":                       integer,
        "idle_time":                         integer,
        "io_wait_time":                      integer,
        "stolen_time":                       integer,
        "guest_time":                        integer,     # [2]
        "disk":                              string,
        "total_reads":                       integer,
        "merged_reads":                      integer,
        "sectors_read":                      integer,
        "reading_ms":                        integer,
        "total_writes":                      integer,
        "merged_writes":                     integer,
        "sectors_written":                   integer,
        "writing_ms":                        integer,
        "current_io":                        integer,
        "io_seconds":                        integer,
        "memory_unit":                       string,      # [3]
        "total_mem":                         integer,     # [3]
        "used_mem":                          integer,     # [3]
        "total_swap":                        integer,     # [3]
        "used_swap":                         integer,     # [3]
        "free_swap":                         integer,     # [3]
        "user_ticks":                        integer,     # [3]
        "nice_user_ticks":                   integer,     # [3]
        "system_ticks":                      integer,     # [3]
        "idle_ticks":                        integer,     # [3]
        "io_wait_ticks":                     integer,     # [3]
        "irq_ticks":                         integer,     # [3]
        "softirq_ticks":                     integer,     # [3]
        "stolen_ticks":                      integer,     # [3]
        "guest_ticks":                       integer,     # [3]
        "nice_guest_ticks":                  integer,     # [3]
        "paged_in":                          integer,     # [3]
        "paged_out":                         integer,     # [3]
        "pages_swapped_in":                  integer,     # [3]
        "pages_swapped_out":                 integer,     # [3]
        "pages_alloc_dma":                   integer,     # [3]
        "pages_alloc_dma32":                 integer,     # [3]
        "pages_alloc_high":                  integer,     # [3]
        "pages_alloc_movable":               integer,     # [3]
        "pages_alloc_normal":                integer,     # [3]
        "pages_freed":                       integer,     # [3]
        "boot_time":                         integer,     # [3]
        "forks":                             integer,     # [4]
        "disks":                             integer,     # [5]
        "partitions":                        integer,     # [5]
        "io_ms":                             integer,     # [5]
        "weighted_io_ms":                    integer,     # [5]
        "timestamp":                         string,
        "timezone":                          string,
        "epoch":                             integer,     # [0]
        "epoch_utc":                         integer      # [1]
      }
    ]

    [0] naive timestamp if -t flag is used
    [1] aware timestamp if -t flag is used and UTC TZ
    [2] only exists if the `gu` column is printed
    [3] only exists if -s is used. The memory and swap fields (including
        free_mem, active_mem, inactive_mem, buffer_mem and cache_mem) are in
        the unit of memory_unit, which is K by default. paged_in and paged_out
        are in KiB. boot_time is a number of seconds since the epoch.
    [4] only exists if -s or -f is used
    [5] only exists if -D is used

Examples:

    $ vmstat | jc --vmstat -p
    [
      {
        "runnable_procs": 2,
        "uninterruptible_sleeping_procs": 0,
        "virtual_mem_used": 0,
        "free_mem": 2794468,
        "buffer_mem": 2108,
        "cache_mem": 741208,
        "inactive_mem": null,
        "active_mem": null,
        "swap_in": 0,
        "swap_out": 0,
        "blocks_in": 1,
        "blocks_out": 3,
        "interrupts": 29,
        "context_switches": 57,
        "user_time": 0,
        "system_time": 0,
        "idle_time": 99,
        "io_wait_time": 0,
        "stolen_time": 0,
        "timestamp": null,
        "timezone": null
      }
    ]

    $ vmstat -s | jc --vmstat -p
    [
      {
        "memory_unit": "K",
        "total_mem": 16473216,
        "used_mem": 394568,
        "active_mem": 262600,
        ...
        "boot_time": 1798659667,
        "forks": 6048
      }
    ]

    $ vmstat | jc --vmstat -p -r
    [
      {
        "runnable_procs": "2",
        "uninterruptible_sleeping_procs": "0",
        "virtual_mem_used": "0",
        "free_mem": "2794468",
        "buffer_mem": "2108",
        "cache_mem": "741208",
        "inactive_mem": null,
        "active_mem": null,
        "swap_in": "0",
        "swap_out": "0",
        "blocks_in": "1",
        "blocks_out": "3",
        "interrupts": "29",
        "context_switches": "57",
        "user_time": "0",
        "system_time": "0",
        "idle_time": "99",
        "io_wait_time": "0",
        "stolen_time": "0",
        "timestamp": null,
        "timezone": null
      }
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError

PROCS_HEADER_RE = re.compile(r'^-*procs-* ')
DISK_HEADER_RE = re.compile(r'^-*disk-* ')
# BusyBox shortens large counters (e.g. 12k)
COUNTER_RE = re.compile(r'(-?[0-9]+|[0-9]+(\.[0-9]+)?[kmgtpe])$')

# the lines of `vmstat -s`, `-D` and `-f`: a value, the unit of a memory value,
# and a label
STATS_LINE_RE = re.compile(r' *([0-9]+) (?:([A-Za-z]) )?([A-Za-z][A-Za-z0-9 -]*[A-Za-z0-9]) *$')
STATS_LABELS = {
    'total memory': 'total_mem',
    'used memory': 'used_mem',
    'active memory': 'active_mem',
    'inactive memory': 'inactive_mem',
    'free memory': 'free_mem',
    'buffer memory': 'buffer_mem',
    'swap cache': 'cache_mem',
    'total swap': 'total_swap',
    'used swap': 'used_swap',
    'free swap': 'free_swap',
    'non-nice user cpu ticks': 'user_ticks',
    'nice user cpu ticks': 'nice_user_ticks',
    'system cpu ticks': 'system_ticks',
    'idle cpu ticks': 'idle_ticks',
    'IO-wait cpu ticks': 'io_wait_ticks',
    'IRQ cpu ticks': 'irq_ticks',
    'softirq cpu ticks': 'softirq_ticks',
    'stolen cpu ticks': 'stolen_ticks',
    'non-nice guest cpu ticks': 'guest_ticks',
    'nice guest cpu ticks': 'nice_guest_ticks',
    # older versions print 'pages', although the kernel counts these in KiB
    'pages paged in': 'paged_in',
    'pages paged out': 'paged_out',
    'paged in': 'paged_in',
    'paged out': 'paged_out',
    'pages swapped in': 'pages_swapped_in',
    'pages swapped out': 'pages_swapped_out',
    # procps-ng 4.0.6 and later
    'pages alloc in dma': 'pages_alloc_dma',
    'pages alloc in dma32': 'pages_alloc_dma32',
    'pages alloc in high': 'pages_alloc_high',
    'pages alloc in movable': 'pages_alloc_movable',
    'pages alloc in normal': 'pages_alloc_normal',
    'pages free': 'pages_freed',
    'interrupts': 'interrupts',
    'CPU context switches': 'context_switches',
    'boot time': 'boot_time',
    'forks': 'forks',
    'disks': 'disks',
    'partitions': 'partitions',
    'total reads': 'total_reads',
    'merged reads': 'merged_reads',
    'read sectors': 'sectors_read',
    'milli reading': 'reading_ms',
    'writes': 'total_writes',
    'merged writes': 'merged_writes',
    'written sectors': 'sectors_written',
    'milli writing': 'writing_ms',
    'inprogress IO': 'current_io',
    'milli spent IO': 'io_ms',
    'milli weighted IO': 'weighted_io_ms'
}


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`vmstat` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['vmstat']
    tags = ['command']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    int_list = {
        'runnable_procs', 'uninterruptible_sleeping_procs', 'virtual_mem_used', 'free_mem',
        'buffer_mem', 'cache_mem', 'inactive_mem', 'active_mem', 'swap_in', 'swap_out', 'blocks_in',
        'blocks_out', 'interrupts', 'context_switches', 'user_time', 'system_time', 'idle_time',
        'io_wait_time', 'stolen_time', 'guest_time', 'total_reads', 'merged_reads', 'sectors_read',
        'reading_ms', 'total_writes', 'merged_writes', 'sectors_written', 'writing_ms', 'current_io',
        'io_seconds'
    } | set(STATS_LABELS.values())

    fmt_hint = (7250, 7255)

    for entry in proc_data:
        for key in entry:
            if key in int_list and entry[key] is not None:
                # BusyBox prints the unit of large counters in lowercase
                entry[key] = jc.utils.convert_count_to_int(entry[key].upper())

        if entry.get('timestamp'):
            ts = jc.utils.timestamp(f'{entry["timestamp"]} {entry["timezone"]}', format_hint=fmt_hint)
            entry['epoch'] = ts.naive
            entry['epoch_utc'] = ts.utc

    return proc_data


def _parse_stats(lines):
    """
    Return the raw output of `vmstat -s`, `-D` or `-f`, or None if the first
    line is not a line of one of them.
    """
    output_line = {}

    for line in lines:
        match = STATS_LINE_RE.match(line)
        key = STATS_LABELS.get(match.group(3)) if match else None

        if key:
            if key == 'total_mem':
                output_line['memory_unit'] = match.group(2)
            output_line[key] = match.group(1)
        elif not output_line:
            return None
        elif not match:
            raise ParseError('Not vmstat data')

    return output_line


def _split_row(line, columns, first_counter, tstamp):
    """
    vmstat values never contain spaces: a row has one value per header
    column, plus the date and time with `-t`, and the counters are integers.
    """
    row = line.split()
    if (len(row) != columns + (2 if tstamp else 0)
            or not all(COUNTER_RE.match(x) for x in row[first_counter:columns])):
        raise ParseError('Not vmstat data')

    return row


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
    output_line = {}
    procs = None
    buff_cache = None
    disk = None
    tstamp = None
    tz = None
    guest = False
    columns = 17    # newer vmstat versions print more cpu columns (gu)

    if jc.utils.has_data(data):

        lines = list(filter(None, jc.utils.splitlines(data)))
        stats = _parse_stats(lines)

        if stats:
            raw_output.append(stats)
            lines = []

        for line in lines:

            # detect output type
            if not procs and not disk and PROCS_HEADER_RE.match(line):
                procs = True
                tstamp = '-timestamp-' in line
                continue

            if not procs and not disk and DISK_HEADER_RE.match(line):
                disk = True
                tstamp = '-timestamp-' in line
                continue

            # skip header rows
            if (procs or disk) and (PROCS_HEADER_RE.match(line) or DISK_HEADER_RE.match(line)):
                continue

            if 'swpd' in line and 'free' in line and 'buff' in line and 'cache' in line:
                buff_cache = True
                tz = line.strip().split()[-1] if tstamp else None
                columns = max(17, len(line.split()) - (1 if tstamp else 0))
                guest = line.split()[17:18] == ['gu']
                continue

            if 'swpd' in line and 'free' in line and 'inact' in line and 'active' in line:
                buff_cache = False
                tz = line.strip().split()[-1] if tstamp else None
                columns = max(17, len(line.split()) - (1 if tstamp else 0))
                guest = line.split()[17:18] == ['gu']
                continue

            if 'total' in line and 'merged' in line and 'sectors' in line:
                tz = line.strip().split()[-1] if tstamp else None
                continue

            # line parsing
            if procs:
                line_list = _split_row(line, columns, 0, tstamp)

                output_line = {
                    'runnable_procs': line_list[0],
                    'uninterruptible_sleeping_procs': line_list[1],
                    'virtual_mem_used': line_list[2],
                    'free_mem': line_list[3],
                    'buffer_mem': line_list[4] if buff_cache else None,
                    'cache_mem': line_list[5] if buff_cache else None,
                    'inactive_mem': line_list[4] if not buff_cache else None,
                    'active_mem': line_list[5] if not buff_cache else None,
                    'swap_in': line_list[6],
                    'swap_out': line_list[7],
                    'blocks_in': line_list[8],
                    'blocks_out': line_list[9],
                    'interrupts': line_list[10],
                    'context_switches': line_list[11],
                    'user_time': line_list[12],
                    'system_time': line_list[13],
                    'idle_time': line_list[14],
                    'io_wait_time': line_list[15],
                    'stolen_time': line_list[16]
                }

                if guest:
                    output_line['guest_time'] = line_list[17]

                output_line['timestamp'] = ' '.join(line_list[-2:]) if tstamp else None
                output_line['timezone'] = tz or None

                raw_output.append(output_line)

            if disk:
                line_list = _split_row(line, 11, 1, tstamp)

                output_line = {
                    'disk': line_list[0],
                    'total_reads': line_list[1],
                    'merged_reads': line_list[2],
                    'sectors_read': line_list[3],
                    'reading_ms': line_list[4],
                    'total_writes': line_list[5],
                    'merged_writes': line_list[6],
                    'sectors_written': line_list[7],
                    'writing_ms': line_list[8],
                    'current_io': line_list[9],
                    'io_seconds': line_list[10],
                    'timestamp': ' '.join(line_list[-2:]) if tstamp else None,
                    'timezone': tz or None
                }

                raw_output.append(output_line)

        if not stats and not procs and not disk:
            raise ParseError('Not vmstat data. The -m and -p options are not supported.')

    return raw_output if raw else _process(raw_output)
