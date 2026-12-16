r"""jc - JSON Convert `top -b` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

Requires batch mode (`-b`).

Warning messages will be printed to `STDERR` if truncated fields are
detected. These warnings can be suppressed with the `-q` or `quiet=True`
option.

Usage (cli):

    $ top -b | jc --top-s

Usage (module):

    import jc

    result = jc.parse('top_s', top_command_output.split('\n'))
    for item in result:
        # do something

Schema:

    {
      "time":                                         string,
      "uptime":                                       string,
      "uptime_days":                                  integer,
      "uptime_hours":                                 integer,
      "uptime_minutes":                               integer,
      "uptime_total_seconds":                         integer,
      "users":                                        integer,
      "load_1m":                                      float,
      "load_5m":                                      float,
      "load_15m":                                     float,
      "tasks_total":                                  integer,
      "tasks_running":                                integer,
      "tasks_sleeping":                               integer,
      "tasks_stopped":                                integer,
      "tasks_zombie":                                 integer,
      "cpu_user":                                     float,
      "cpu_sys":                                      float,
      "cpu_nice":                                     float,
      "cpu_idle":                                     float,
      "cpu_wait":                                     float,
      "cpu_hardware":                                 float,
      "cpu_software":                                 float,
      "cpu_steal":                                    float,
      "mem_unit":                                     string,
      "swap_unit":                                    string,
      "mem_total":                                    float,
      "mem_total_bytes":                              integer,
      "mem_free":                                     float,
      "mem_free_bytes":                               integer,
      "mem_used":                                     float,
      "mem_used_bytes":                               integer,
      "mem_buff_cache":                               float,
      "mem_buff_cache_bytes":                         integer,
      "swap_total":                                   float,
      "swap_total_bytes":                             integer,
      "swap_free":                                    float,
      "swap_free_bytes":                              integer,
      "swap_used":                                    float,
      "swap_used_bytes":                              integer,
      "mem_available":                                float,
      "mem_available_bytes":                          integer,
      "processes": [
        {
          "pid":                                      integer,
          "user":                                     string,
          "priority":                                 integer,
          "nice":                                     integer,
          "virtual_mem":                              float,
          "virtual_mem_unit":                         string,  # [0]
          "virtual_mem_bytes":                        integer,
          "resident_mem":                             float,
          "resident_mem_unit":                        string,  # [0]
          "resident_mem_bytes":                       integer,
          "shared_mem":                               float,
          "shared_mem_unit":                          string,  # [0]
          "shared_mem_bytes":                         integer,
          "status":                                   string,
          "percent_cpu":                              float,
          "percent_mem":                              float,
          "time_hundredths":                          string,
          "command":                                  string,
          "parent_pid":                               integer,
          "uid":                                      integer,
          "real_uid":                                 integer,
          "real_user":                                string,
          "saved_uid":                                integer,
          "saved_user":                               string,
          "gid":                                      integer,
          "group":                                    string,
          "pgrp":                                     integer,
          "tty":                                      string,
          "tty_process_gid":                          integer,
          "session_id":                               integer,
          "thread_count":                             integer,
          "last_used_processor":                      integer,
          "time":                                     string,
          "swap":                                     float,
          "swap_unit":                                string,  # [0]
          "swap_bytes":                               integer,
          "code":                                     float,
          "code_unit":                                string,  # [0]
          "code_bytes":                               integer
          "data":                                     float,
          "data_unit":                                string,  # [0]
          "data_bytes":                               integer,
          "major_page_fault_count":                   integer,  # [1]
          "minor_page_fault_count":                   integer,  # [1]
          "dirty_pages_count":                        integer,  # [1]
          "sleeping_in_function":                     string,
          "flags":                                    string,
          "cgroups":                                  string,
          "supplementary_gids": [
                                                      integer
          ],
          "supplementary_groups": [
                                                      string
          ],
          "thread_gid":                               integer,
          "environment_variables": [
                                                      string
          ]
          "major_page_fault_count_delta":             integer,  # [1]
          "minor_page_fault_count_delta":             integer,  # [1]
          "used":                                     float,
          "used_unit":                                string,  # [0]
          "used_bytes":                               integer,
          "ipc_namespace_inode":                      integer,
          "mount_namespace_inode":                    integer,
          "net_namespace_inode":                      integer,
          "pid_namespace_inode":                      integer,
          "user_namespace_inode":                     integer,
          "nts_namespace_inode":                      integer,
          "control_group_name":                       string,
          "lxc_container_name":                       string,
          "numa_node":                                integer,
          "out_of_mem_adjustment":                    integer,
          "out_of_mem_score":                         integer,
          "resident_anon_mem":                        integer,  # [1]
          "resident_file_backed_mem":                 integer,  # [1]
          "resident_locked_mem":                      integer,  # [1]
          "resident_shared_mem":                      integer,  # [1]
          "<column>":                                 string    # [2]
        }
      ],

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":      boolean,     # false if error parsing
        "error":        string,      # exists if "success" is false
        "line":         string       # exists if "success" is false
      }
    }

    [0] 'k' (KiB) when top shows the value with no unit suffix
    [1] approximate when top shows a scaled value (e.g. 489k or 1.2g). The
        resident_*_mem integer fields are in KiB
    [2] a column not listed above (e.g. RSS or ioR in procps 4) keeps the
        column header as its key

Examples:

    $ top -b | jc --top-s
    {"time":"11:24:50","uptime":"2 min","uptime_days":0,"uptime_hours":...}
    ...

    $ top -b | jc --top-s -r
    {"time":"11:24:50","uptime":"2 min","users":"2","load_1m":"0.23","lo...}
    ...
"""
import re
from typing import List, Dict, Set, Iterable, Union, Optional
import jc.utils
from jc.streaming import (
    add_jc_meta, streaming_input_type_check, streaming_line_input_type_check, raise_or_yield
)
from jc.exceptions import ParseError
from jc.parsers.top import _parse_uptime_line
from jc.parsers.universal import sparse_table_parse as parse_table


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.6'
    description = '`top -b` command streaming parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    tags = ['command']
    streaming = True


__version__ = info.version


# top pads its summary numbers to a fixed width, so a number that fills the
# width (e.g. 100.0 or a large memory value) touches the text before it.
_GLUED_RE = re.compile(r'(?:(?<=[A-Za-z]),|:|(?<=used)\.)(?=\S)')


# The whole first summary line as top prints it. e.g.
#   top - 11:24:50 up 2 min,  2 users,  load average: 0.23, 0.22, 0.09
_SAMPLE_START_RE = re.compile(
    r'top - \d\d:\d\d:\d\d up +(?:\d+ days?, +)?(?:\d+:\d\d|\d+ min), +'
    r'(?:\d+|\?) users?, +load average: \d+[.,]\d\d, \d+[.,]\d\d, \d+[.,]\d\d\s*$'
)


def _split_summary(line: str) -> List[str]:
    """Split a summary line into fields, even if a number touches its label."""
    return _GLUED_RE.sub(lambda m: m.group(0) + ' ', line).split()


# top scales a number that does not fit its column and adds a suffix:
# k, m, g, t, p or e, each 1024 times the one before.
_SCALE_SUFFIXES = 'kmgtpe'

# integer process columns that top scales. True: the column is in KiB.
_SCALED_INT_COLS: Dict = {
    'resident_anon_mem': True, 'resident_file_backed_mem': True,
    'resident_locked_mem': True, 'resident_shared_mem': True,
    'major_page_fault_count': False, 'minor_page_fault_count': False,
    'dirty_pages_count': False, 'major_page_fault_count_delta': False,
    'minor_page_fault_count_delta': False
}


def _scaled_to_int(value: str, kib: bool) -> Optional[int]:
    """Convert a scaled number (e.g. `489k` or `1.2g`) back to its unit."""
    power = _SCALE_SUFFIXES.find(value[-1].lower()) + 1
    if not power:
        return jc.utils.convert_to_int(value)

    if kib:
        power -= 1

    num = jc.utils.convert_to_float(value[:-1])
    if num is None:
        return None

    return jc.utils.convert_to_int(num * 1024 ** power)


def _safe_split(string: str, path: str, delim: str = ' ', quiet=False) -> List[str]:
    split_string = string.split(delim)

    # top marks a truncated field with a '+' at its very end, so only the
    # last item can be incomplete. Other items that end with '+' are kept.
    if string.endswith('+'):
        split_string.pop()

        if not quiet:
            jc.utils.warning_message([f'{path} list was truncated by top'])

    return split_string


def _process(proc_data: Dict, idx=0, quiet=False, unknown_fields: Optional[Set] = None) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    key_map: Dict = {
        '%CPU': 'percent_cpu',
        '%MEM': 'percent_mem',
        'CGNAME': 'control_group_name',
        'CGROUPS': 'cgroups',
        'CODE': 'code',
        'COMMAND': 'command',
        'DATA': 'data',
        'ENVIRON': 'environment_variables',
        'Flags': 'flags',
        'GID': 'gid',
        'GROUP': 'group',
        'LXC': 'lxc_container_name',
        'NI': 'nice',
        'NU': 'numa_node',
        'OOMa': 'out_of_mem_adjustment',
        'OOMs': 'out_of_mem_score',
        'P': 'last_used_processor',
        'PGRP': 'pgrp',
        'PID': 'pid',
        'PPID': 'parent_pid',
        'PR': 'priority',
        'RES': 'resident_mem',
        'RSan': 'resident_anon_mem',
        'RSfd': 'resident_file_backed_mem',
        'RSlk': 'resident_locked_mem',
        'RSsh': 'resident_shared_mem',
        'RUID': 'real_uid',
        'RUSER': 'real_user',
        'S': 'status',
        'SHR': 'shared_mem',
        'SID': 'session_id',
        'SUID': 'saved_uid',
        'SUPGIDS': 'supplementary_gids',
        'SUPGRPS': 'supplementary_groups',
        'SUSER': 'saved_user',
        'SWAP': 'swap',
        'TGID': 'thread_gid',
        'TIME': 'time',
        'TIME+': 'time_hundredths',
        'TPGID': 'tty_process_gid',
        'TTY': 'tty',
        'UID': 'uid',
        'USED': 'used',
        'USER': 'user',
        'VIRT': 'virtual_mem',
        'WCHAN': 'sleeping_in_function',
        'nDRT': 'dirty_pages_count',
        'nMaj': 'major_page_fault_count',
        'nMin': 'minor_page_fault_count',
        'nTH': 'thread_count',
        'nsIPC': 'ipc_namespace_inode',
        'nsMNT': 'mount_namespace_inode',
        'nsNET': 'net_namespace_inode',
        'nsPID': 'pid_namespace_inode',
        'nsUSER': 'user_namespace_inode',
        'nsUTS': 'nts_namespace_inode',
        'vMj': 'major_page_fault_count_delta',
        'vMn': 'minor_page_fault_count_delta'
    }

    status_map: Dict = {
        'D': 'uninterruptible sleep',
        'I': 'idle',
        'R': 'running',
        'S': 'sleeping',
        'T': 'stopped by job control signal',
        't': 'stopped by debugger during trace',
        'Z': 'zombie'
    }

    int_list: Set = {
        'users', 'tasks_total', 'tasks_running', 'tasks_sleeping', 'tasks_stopped',
        'tasks_zombie', 'pid', 'priority', 'nice', 'parent_pid', 'uid', 'real_uid', 'saved_uid',
        'gid', 'pgrp', 'tty_process_gid', 'session_id', 'thread_count', 'last_used_processor',
        'major_page_fault_count', 'minor_page_fault_count', 'dirty_pages_count', 'thread_gid',
        'major_page_fault_count_delta', 'minor_page_fault_count_delta', 'ipc_namespace_inode',
        'mount_namespace_inode', 'net_namespace_inode', 'pid_namespace_inode',
        'user_namespace_inode', 'nts_namespace_inode', 'numa_node', 'out_of_mem_adjustment',
        'out_of_mem_score', 'resident_anon_mem', 'resident_file_backed_mem', 'resident_locked_mem',
        'resident_shared_mem'
    }

    float_list: Set = {
        'load_1m', 'load_5m', 'load_15m', 'cpu_user', 'cpu_sys', 'cpu_nice', 'cpu_idle', 'cpu_wait',
        'cpu_hardware', 'cpu_software', 'cpu_steal', 'percent_cpu', 'percent_mem', 'mem_total',
        'mem_free', 'mem_used', 'mem_buff_cache', 'swap_total', 'swap_free', 'swap_used',
        'mem_available', 'virtual_mem', 'resident_mem', 'shared_mem', 'swap', 'code', 'data', 'used'
    }

    bytes_list: Set = {
        'mem_total', 'mem_free', 'mem_used', 'mem_available', 'mem_buff_cache',
        'swap_total', 'swap_free', 'swap_used', 'virtual_mem', 'resident_mem',
        'shared_mem', 'swap', 'code', 'data', 'used'
    }

    for key in proc_data.copy():
        # root truncation warnings
        if isinstance(proc_data[key], str) and proc_data[key].endswith('+') and not quiet:
            jc.utils.warning_message([f'item[{idx}]["{key}"] was truncated by top'])

        # root int and float conversions
        if key in bytes_list:
            if key.startswith('mem_'):
                proc_data[key + '_bytes'] = jc.utils.convert_size_to_int(proc_data[key] + proc_data['mem_unit'])
            if key.startswith('swap_'):
                proc_data[key + '_bytes'] = jc.utils.convert_size_to_int(proc_data[key] + proc_data['swap_unit'])

        if key in int_list:
            proc_data[key] = jc.utils.convert_to_int(proc_data[key])

        if key in float_list:
            proc_data[key] = jc.utils.convert_to_float(proc_data[key])

    for p_idx, proc in enumerate(proc_data.get('processes') or []):
        # rename processes keys to conform to schema
        # a column jc doesn't know (e.g. RSS or ioR in procps 4) keeps
        # top's header as its key and its value as a string
        proc_copy = proc.copy()
        for old_key in proc_copy.keys():
            if old_key in key_map:
                proc[key_map[old_key]] = proc.pop(old_key)
            else:
                proc[old_key] = proc.pop(old_key)
                if unknown_fields is not None and old_key not in unknown_fields:
                    unknown_fields.add(old_key)
                    if not quiet:
                        jc.utils.warning_message([f'Unknown field detected at item[{idx}]["processes"]: {old_key}'])

        # cleanup values
        keys = list(proc.keys())
        for key, next_key in zip(keys, keys[1:] + ['']):

            # because of ambiguous column spacing (right-justified numbers
            # with left-justified dashes for null values) there are some hanging
            # dashes that need to be cleaned up in some values. The dash is the
            # null value of the next column, so it is only removed when that is
            # an empty namespace column. Any other trailing dash is part of the
            # value (e.g. a command of 'tar -xzf -').
            if (proc[key] and proc[key].endswith(' -')
                    and next_key.endswith('_namespace_inode')
                    and proc[next_key] in ('-', None)):
                proc[key] = proc[key][:-2].rstrip(' ')

            # set dashes to nulls
            if proc[key] == '-':
                proc[key] = None

            # a number cut short by top ends with '+': it is not a valid value
            if proc[key] and (key in int_list or key in float_list) and proc[key].endswith('+'):
                if not quiet:
                    jc.utils.warning_message([f'item[{idx}]["processes"][{p_idx}]["{key}"] was truncated by top'])
                proc[key] = None

            # do int/float conversions for the process objects
            if proc[key]:
                if key in bytes_list:
                    # top shows these in KiB unless the value has a unit suffix
                    if proc[key][-1] not in ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9'):
                        proc[key + '_unit'] = proc[key][-1]
                        proc[key + '_bytes'] = jc.utils.convert_size_to_int(proc[key], posix_mode=True)
                    else:
                        proc[key + '_unit'] = 'k'
                        proc[key + '_bytes'] = jc.utils.convert_size_to_int(proc[key] + 'k', posix_mode=True)

                if key in _SCALED_INT_COLS:
                    proc[key] = _scaled_to_int(proc[key], _SCALED_INT_COLS[key])
                elif key in int_list:
                    proc[key] = jc.utils.convert_to_int(proc[key])

                if key in float_list:
                    proc[key] = jc.utils.convert_to_float(proc[key])

        # set status string
        if proc.get('status'):
            proc['status'] = status_map[proc['status']]

        # split supplementary_gids to a list of integers
        if proc.get('supplementary_gids'):
            proc['supplementary_gids'] = _safe_split(
                proc['supplementary_gids'],
                f'item[{idx}]["processes"][{p_idx}]["supplementary_gids"]',
                ',', quiet=quiet
            )

            proc['supplementary_gids'] = [jc.utils.convert_to_int(x) for x in proc['supplementary_gids']]

        # split supplementary_groups to a list of strings
        if proc.get('supplementary_groups'):
            proc['supplementary_groups'] = _safe_split(
                proc['supplementary_groups'],
                f'item[{idx}]["processes"][{p_idx}]["supplementary_groups"]',
                ',', quiet=quiet
            )

        # split environment_variables to a list of strings
        if proc.get('environment_variables'):
            proc['environment_variables'] = _safe_split(
                proc['environment_variables'],
                f'item[{idx}]["processes"][{p_idx}]["environment_variables"]',
                quiet=quiet
            )

        for key in proc.keys():
            # print final warnings for truncated string values
            if isinstance(proc[key], str) and proc[key].endswith('+') and not quiet:
                jc.utils.warning_message([f'item[{idx}]["processes"][{p_idx}]["{key}"] was truncated by top'])

    return proc_data


@add_jc_meta
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> Union[Iterable[Dict], tuple]:
    """
    Main text parsing generator function. Returns an iterable object.

    Parameters:

        data:              (iterable)  line-based text data to parse
                                       (e.g. sys.stdin or str.split('\\n'))

        raw:               (boolean)   unprocessed output if True
        quiet:             (boolean)   suppress warning messages if True
        ignore_exceptions: (boolean)   ignore parsing exceptions if True


    Returns:

        Iterable of Dictionaries
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    streaming_input_type_check(data)

    output_line: Dict = {}
    process_table = False
    process_list: List = []
    in_rows = False
    idx = 0
    # process columns that are not in key_map, warned about once
    unknown_fields: Set = set()

    for line in data:
        try:
            streaming_line_input_type_check(line)

            # Inside the process table every line is a row until a blank line,
            # even one that starts like a summary line (COMMAND can be the first
            # column). A whole first summary line also starts a new sample, as
            # joined `top -b -n 1` outputs have no blank line between samples.
            if in_rows:
                if line.rstrip() == '':
                    in_rows = False
                    continue
                if not _SAMPLE_START_RE.match(line):
                    process_list.append(line.rstrip())
                    continue
                in_rows = False

            if line.startswith('top - '):
                if output_line:
                    # reset the per-record state before processing so a
                    # failed record does not carry into the next one
                    finished_line = output_line
                    finished_list = process_list
                    finished_idx = idx
                    process_table = False
                    process_list = []
                    output_line = {}
                    idx += 1
                    try:
                        if finished_list:
                            finished_line['processes'] = parse_table(finished_list)
                        yield finished_line if raw else _process(finished_line, idx=finished_idx, quiet=quiet, unknown_fields=unknown_fields)
                    except Exception as e:
                        yield raise_or_yield(ignore_exceptions, e, line)

                output_line.update(_parse_uptime_line(line[6:], raw))
                continue

            if line.startswith('Tasks:'):
                # Tasks: 112 total,   1 running, 111 sleeping,   0 stopped,   0 zombie
                line_list = _split_summary(line)
                output_line.update(
                    {
                        'tasks_total': line_list[1],
                        'tasks_running': line_list[3],
                        'tasks_sleeping': line_list[5],
                        'tasks_stopped': line_list[7],
                        'tasks_zombie': line_list[9]
                    }
                )
                continue

            if line.startswith('%Cpu(s):'):
                # %Cpu(s):  5.9 us,  5.9 sy,  0.0 ni, 88.2 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
                line_list = _split_summary(line)
                output_line.update(
                    {
                        'cpu_user': line_list[1],
                        'cpu_sys': line_list[3],
                        'cpu_nice': line_list[5],
                        'cpu_idle': line_list[7],
                        'cpu_wait': line_list[9],
                        'cpu_hardware': line_list[11],
                        'cpu_software': line_list[13],
                        'cpu_steal': line_list[15]
                    }
                )
                continue

            if line[1:].startswith('iB Mem :'):
                # KiB Mem :  3861332 total,  3446476 free,   216940 used,   197916 buff/cache
                line_list = _split_summary(line)
                output_line.update(
                    {
                        'mem_unit': line_list[0],
                        'mem_total': line_list[3],
                        'mem_free': line_list[5],
                        'mem_used': line_list[7],
                        'mem_buff_cache': line_list[9]
                    }
                )
                continue

            if line[1:].startswith('iB Swap:'):
                # KiB Swap:  2097148 total,  2097148 free,        0 used.  3419356 avail Mem
                line_list = _split_summary(line)
                output_line.update(
                    {
                        'swap_unit': line_list[0],
                        'swap_total': line_list[2],
                        'swap_free': line_list[4],
                        'swap_used': line_list[6],
                        'mem_available': line_list[8]
                    }
                )
                continue

            if not process_table and line.rstrip() == '':
                process_table = True
                continue

            if process_table and not line.rstrip() == '':
                process_list.append(line.rstrip())
                in_rows = True
                continue

            if process_table and line.rstrip() == '':
                continue

            raise ParseError('Not top data')

        except Exception as e:
            yield raise_or_yield(ignore_exceptions, e, line)

    try:
        if output_line:
            if process_list:
                output_line['processes'] = parse_table(process_list)
            yield output_line if raw else _process(output_line, idx=idx, quiet=quiet, unknown_fields=unknown_fields)

    except Exception as e:
        yield raise_or_yield(ignore_exceptions, e, line)

    return None
