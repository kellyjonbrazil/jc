r"""jc - JSON Convert `top -b` command output parser

Requires batch mode (`-b`). The `-n` option must also be used to limit
the number of times `top` is run.

> Note: Only the `top` command of procps is supported, not the one of
> BusyBox.

Warning messages will be printed to `STDERR` if truncated fields are
detected. These warnings can be suppressed with the `-q` or `quiet=True`
option.

Usage (cli):

    $ top -b -n 3 | jc --top

or

    $ jc top -b -n 3

Usage (module):

    import jc
    result = jc.parse('top', top_command_output)

Schema:

All `-` values are converted to `null`

    [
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
        "tasks_total":                                  integer,  # [3]
        "tasks_running":                                integer,  # [3]
        "tasks_sleeping":                               integer,  # [3]
        "tasks_uninterruptible_sleeping":               integer,  # [3] [4]
        "tasks_stopped":                                integer,  # [3]
        "tasks_zombie":                                 integer,  # [3]
        "cpu_user":                                     float,
        "cpu_sys":                                      float,
        "cpu_nice":                                     float,
        "cpu_idle":                                     float,
        "cpu_wait":                                     float,
        "cpu_hardware":                                 float,
        "cpu_software":                                 float,
        "cpu_steal":                                    float,
        "mem_unit":                                     string,
        "mem_total":                                    float,
        "mem_free":                                     float,
        "mem_used":                                     float,
        "mem_buff_cache":                               float,
        "swap_unit":                                    string,
        "swap_total":                                   float,
        "swap_free":                                    float,
        "swap_used":                                    float,
        "mem_available":                                float,
        "processes": [
          {
            "pid":                                      integer,
            "user":                                     string,
            "priority":                                 integer,
            "nice":                                     integer,
            "virtual_mem":                              float,
            "virtual_mem_bytes":                        integer,
            "virtual_mem_unit":                         string,  # [0]
            "resident_mem":                             float,
            "resident_mem_bytes":                       integer,
            "resident_mem_unit":                        string,  # [0]
            "shared_mem":                               float,
            "shared_mem_bytes":                         integer,
            "shared_mem_unit":                          string,  # [0]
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
            "swap_bytes":                               integer,
            "swap_unit":                                string,  # [0]
            "code":                                     float,
            "code_bytes":                               integer,
            "code_unit":                                string,  # [0]
            "data":                                     float,
            "data_bytes":                               integer,
            "data_unit":                                string,  # [0]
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
            "used_bytes":                               integer,
            "used_unit":                                string,  # [0]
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
        ]
      }
    ]

    [0] 'k' (KiB) when top shows the value with no unit suffix
    [1] approximate when top shows a scaled value (e.g. 489k or 1.2g). The
        resident_*_mem integer fields are in KiB
    [2] a column not listed above (e.g. RSS or ioR in procps 4) keeps the
        column header as its key
    [3] threads if the `-H` option is used
    [4] only exists if top shows this count (procps 4.0.5 and later).
        Otherwise these are part of tasks_sleeping

Examples:

    $ top -b -n 3 | jc --top -p
    [
      {
        "time": "11:20:43",
        "uptime": "1:18",
        "uptime_days": 0,
        "uptime_hours": 1,
        "uptime_minutes": 18,
        "uptime_total_seconds": 4680,
        "users": 2,
        "load_1m": 0.0,
        "load_5m": 0.01,
        "load_15m": 0.05,
        "tasks_total": 108,
        "tasks_running": 2,
        "tasks_sleeping": 106,
        "tasks_stopped": 0,
        "tasks_zombie": 0,
        "cpu_user": 5.6,
        "cpu_sys": 11.1,
        "cpu_nice": 0.0,
        "cpu_idle": 83.3,
        "cpu_wait": 0.0,
        "cpu_hardware": 0.0,
        "cpu_software": 0.0,
        "cpu_steal": 0.0,
        "mem_total": 3.7,
        "mem_free": 3.3,
        "mem_used": 0.2,
        "mem_buff_cache": 0.2,
        "swap_total": 2.0,
        "swap_free": 2.0,
        "swap_used": 0.0,
        "mem_available": 3.3,
        "processes": [
          {
            "pid": 2225,
            "user": "kbrazil",
            "priority": 20,
            "nice": 0,
            "virtual_mem": 158.1,
            "resident_mem": 2.2,
            "shared_mem": 1.6,
            "status": "running",
            "percent_cpu": 12.5,
            "percent_mem": 0.1,
            "time_hundredths": "0:00.02",
            "command": "top",
            "parent_pid": 1884,
            "uid": 1000,
            "real_uid": 1000,
            "real_user": "kbrazil",
            "saved_uid": 1000,
            "saved_user": "kbrazil",
            "gid": 1000,
            "group": "kbrazil",
            "pgrp": 2225,
            "tty": "pts/0",
            "tty_process_gid": 2225,
            "session_id": 1884,
            "thread_count": 1,
            "last_used_processor": 0,
            "time": "0:00",
            "swap": 0.0,
            "code": 0.1,
            "data": 1.0,
            "major_page_fault_count": 0,
            "minor_page_fault_count": 736,
            "dirty_pages_count": 0,
            "sleeping_in_function": null,
            "flags": "..4.2...",
            "cgroups": "1:name=systemd:/user.slice/user-1000.+",
            "supplementary_gids": [
              10,
              1000
            ],
            "supplementary_groups": [
              "wheel",
              "kbrazil"
            ],
            "thread_gid": 2225,
            "environment_variables": [
              "XDG_SESSION_ID=2",
              "HOSTNAME=localhost"
            ],
            "major_page_fault_count_delta": 0,
            "minor_page_fault_count_delta": 4,
            "used": 2.2,
            "ipc_namespace_inode": 4026531839,
            "mount_namespace_inode": 4026531840,
            "net_namespace_inode": 4026531956,
            "pid_namespace_inode": 4026531836,
            "user_namespace_inode": 4026531837,
            "nts_namespace_inode": 4026531838
          },
          ...
        ]
      }
    ]

    $ top -b -n 3 | jc --top -p -r
    [
      {
        "time": "11:20:43",
        "uptime": "1:18",
        "users": "2",
        "load_1m": "0.00",
        "load_5m": "0.01",
        "load_15m": "0.05",
        "tasks_total": "108",
        "tasks_running": "2",
        "tasks_sleeping": "106",
        "tasks_stopped": "0",
        "tasks_zombie": "0",
        "cpu_user": "5.6",
        "cpu_sys": "11.1",
        "cpu_nice": "0.0",
        "cpu_idle": "83.3",
        "cpu_wait": "0.0",
        "cpu_hardware": "0.0",
        "cpu_software": "0.0",
        "cpu_steal": "0.0",
        "swap_total": "2.0",
        "swap_free": "2.0",
        "swap_used": "0.0",
        "mem_available": "3.3",
        "processes": [
          {
            "PID": "2225",
            "USER": "kbrazil",
            "PR": "20",
            "NI": "0",
            "VIRT": "158.1m",
            "RES": "2.2m",
            "SHR": "1.6m",
            "S": "R",
            "%CPU": "12.5",
            "%MEM": "0.1",
            "TIME+": "0:00.02",
            "COMMAND": "top",
            "PPID": "1884",
            "UID": "1000",
            "RUID": "1000",
            "RUSER": "kbrazil",
            "SUID": "1000",
            "SUSER": "kbrazil",
            "GID": "1000",
            "GROUP": "kbrazil",
            "PGRP": "2225",
            "TTY": "pts/0",
            "TPGID": "2225",
            "SID": "1884",
            "nTH": "1",
            "P": "0",
            "TIME": "0:00",
            "SWAP": "0.0m",
            "CODE": "0.1m",
            "DATA": "1.0m",
            "nMaj": "0",
            "nMin": "736",
            "nDRT": "0",
            "WCHAN": "-",
            "Flags": "..4.2...",
            "CGROUPS": "1:name=systemd:/user.slice/user-1000.+",
            "SUPGIDS": "10,1000",
            "SUPGRPS": "wheel,kbrazil",
            "TGID": "2225",
            "ENVIRON": "XDG_SESSION_ID=2 HOSTNAME=localhost S+",
            "vMj": "0",
            "vMn": "4",
            "USED": "2.2m",
            "nsIPC": "4026531839",
            "nsMNT": "4026531840",
            "nsNET": "4026531956",
            "nsPID": "4026531836",
            "nsUSER": "4026531837",
            "nsUTS": "4026531838"
          },
          ...
        ]
      }
    ]
"""
import re
from typing import List, Dict, Set, Optional
import jc.utils
from jc.exceptions import ParseError
from jc.parsers.uptime import parse as parse_uptime
from jc.parsers.universal import sparse_table_parse as parse_table


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`top -b` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['top -b']
    tags = ['command']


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


_UPTIME_FIELDS = ('uptime_days', 'uptime_hours', 'uptime_minutes', 'uptime_total_seconds')


def _parse_uptime_line(line: str, raw: bool) -> Dict:
    """
    Parse the first summary line (the text after `top - `) with the uptime
    parser. The processed output also has the uptime as days, hours,
    minutes and total seconds, right after the uptime text.
    """
    raw_fields = parse_uptime(line, raw=True, quiet=True)
    if raw:
        return raw_fields

    processed = parse_uptime(line, quiet=True)
    fields: Dict = {}
    for key, val in raw_fields.items():
        fields[key] = val
        if key == 'uptime':
            for up_key in _UPTIME_FIELDS:
                if up_key in processed:
                    fields[up_key] = processed[up_key]

    return fields


def _split_summary(line: str) -> List[str]:
    """Split a summary line into fields, even if a number touches its label."""
    return _GLUED_RE.sub(lambda m: m.group(0) + ' ', line).split()


def _parse_tasks_line(line: str) -> Dict:
    """
    Parse the summary line with the task counts, or the thread counts if
    `-H` is used. Newer versions count uninterruptible sleep on its own:

        Tasks: 112 total,   1 running, 111 sleeping,   0 stopped,   0 zombie
        Tasks: 7 total, 1 running, 5 sleep, 0 d-sleep, 0 stopped, 1 zombie
    """
    fields = _split_summary(line)
    tasks = {
        'tasks_total': fields[1],
        'tasks_running': fields[3],
        'tasks_sleeping': fields[5]
    }

    if len(fields) > 11:
        tasks['tasks_uninterruptible_sleeping'] = fields[7]
        fields = fields[2:]

    tasks['tasks_stopped'] = fields[7]
    tasks['tasks_zombie'] = fields[9]
    return tasks


def _parse_mem_line(line: str) -> Dict:
    """
    Parse the summary line with the memory values. Newer versions show the
    available memory here and the free memory on the swap line:

        KiB Mem :  3861332 total,  3446476 free,   216940 used,   197916 buff/cache
        MiB Mem :  23500.3 total,   1796.4 used,  21703.9 avail,  19354.3 buff/cache
    """
    fields = _split_summary(line)

    if fields[8] == 'avail,':
        return {
            'mem_unit': fields[0],
            'mem_total': fields[3],
            'mem_used': fields[5],
            'mem_available': fields[7],
            'mem_buff_cache': fields[9]
        }

    return {
        'mem_unit': fields[0],
        'mem_total': fields[3],
        'mem_free': fields[5],
        'mem_used': fields[7],
        'mem_buff_cache': fields[9]
    }


def _parse_swap_line(line: str) -> Dict:
    """
    Parse the summary line with the swap values. Newer versions show the
    used swap first and the free memory at the end:

        KiB Swap:  2097148 total,  2097148 free,        0 used.  3419356 avail Mem
        MiB Swap:   1024.0 total,      0.0 used,   1024.0 free.    2792.6 free Mem
    """
    fields = _split_summary(line)

    if len(fields) > 9 and fields[9] == 'free':
        return {
            'swap_unit': fields[0],
            'swap_total': fields[2],
            'swap_free': fields[6],
            'swap_used': fields[4],
            'mem_free': fields[8]
        }

    return {
        'swap_unit': fields[0],
        'swap_total': fields[2],
        'swap_free': fields[4],
        'swap_used': fields[6],
        'mem_available': fields[8]
    }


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


def _process(proc_data: List[Dict], quiet=False) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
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
        'users', 'tasks_total', 'tasks_running', 'tasks_sleeping',
        'tasks_uninterruptible_sleeping', 'tasks_stopped', 'tasks_zombie', 'pid', 'priority',
        'nice', 'parent_pid', 'uid', 'real_uid', 'saved_uid',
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

    # process columns that are not in key_map, warned about once
    unknown_fields: Set = set()

    for idx, item in enumerate(proc_data):
        for key in item.copy():
            # root truncation warnings
            if isinstance(item[key], str) and item[key].endswith('+') and not quiet:
                jc.utils.warning_message([f'item[{idx}]["{key}"] was truncated by top'])

            # root int and float conversions
            if key in bytes_list:
                if key.startswith('mem_'):
                    item[key + '_bytes'] = jc.utils.convert_size_to_int(item[key] + item['mem_unit'])
                if key.startswith('swap_'):
                    item[key + '_bytes'] = jc.utils.convert_size_to_int(item[key] + item['swap_unit'])

            if key in int_list:
                item[key] = jc.utils.convert_to_int(item[key])

            if key in float_list:
                item[key] = jc.utils.convert_to_float(item[key])

        # top cut before the process table (`top -b -n1 | head -5`) yields
        # summary items carrying no processes key.
        for p_idx, proc in enumerate(item.get('processes') or []):
            # rename processes keys to conform to schema
            # a column jc doesn't know (e.g. RSS or ioR in procps 4) keeps
            # top's header as its key and its value as a string
            proc_copy = proc.copy()
            for old_key in proc_copy.keys():
                if old_key in key_map:
                    proc[key_map[old_key]] = proc.pop(old_key)
                else:
                    proc[old_key] = proc.pop(old_key)
                    if old_key not in unknown_fields:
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


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[Dict]:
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

    raw_output: List = []
    item_obj: Dict = {}
    process_table = False
    process_list: List = []
    in_rows = False

    if jc.utils.has_data(data):

        for line in jc.utils.splitlines(data):
            # Inside the process table every line is a row until a blank line,
            # even one that starts like a summary line (COMMAND can be the first
            # column). A whole first summary line also starts a new sample, as
            # joined `top -b -n 1` outputs have no blank line between samples.
            if in_rows:
                if line == '':
                    in_rows = False
                    continue
                if not _SAMPLE_START_RE.match(line):
                    process_list.append(line)
                    continue
                in_rows = False

            if line.startswith('top - '):
                if item_obj:
                    if process_list:
                        item_obj['processes'] = parse_table(process_list)
                    raw_output.append(item_obj)
                    process_table = False
                    process_list = []
                    item_obj = {}

                item_obj.update(_parse_uptime_line(line[6:], raw))
                continue

            if line.startswith(('Tasks:', 'Threads:')):
                item_obj.update(_parse_tasks_line(line))
                continue

            if line.startswith('%Cpu(s):'):
                # %Cpu(s):  5.9 us,  5.9 sy,  0.0 ni, 88.2 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
                line_list = _split_summary(line)
                item_obj.update(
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
                item_obj.update(_parse_mem_line(line))
                continue

            if line[1:].startswith('iB Swap:'):
                item_obj.update(_parse_swap_line(line))
                continue

            if not process_table and line == '':
                process_table = True
                continue

            if process_table and not line == '':
                process_list.append(line)
                in_rows = True
                continue

        if item_obj:
            if process_list:
                item_obj['processes'] = parse_table(process_list)
            raw_output.append(item_obj)

        if not raw_output:
            raise ParseError('Not top data')

    return raw_output if raw else _process(raw_output, quiet=quiet)
