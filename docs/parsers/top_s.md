[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.top_s"></a>

# jc.parsers.top_s

jc - JSON Convert `top -b` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

Requires batch mode (`-b`).

> Note: Only the `top` command of procps is supported, not the one of
> BusyBox.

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
    [3] threads if the `-H` option is used
    [4] only exists if top shows this count (procps 4.0.5 and later).
        Otherwise these are part of tasks_sleeping

Examples:

    $ top -b | jc --top-s
    {"time":"11:24:50","uptime":"2 min","uptime_days":0,"uptime_hours":...}
    ...

    $ top -b | jc --top-s -r
    {"time":"11:24:50","uptime":"2 min","users":"2","load_1m":"0.23","lo...}
    ...

<a id="jc.parsers.top_s.parse"></a>

### parse

```python
def parse(data: Iterable[str],
          raw: bool = False,
          quiet: bool = False,
          ignore_exceptions: bool = False) -> Iterable[Dict] | tuple
```

Main text parsing generator function. Returns an iterable object.

Parameters:

    data:              (iterable)  line-based text data to parse
                                   (e.g. sys.stdin or str.split('\n'))

    raw:               (boolean)   unprocessed output if True
    quiet:             (boolean)   suppress warning messages if True
    ignore_exceptions: (boolean)   ignore parsing exceptions if True


Returns:

    Iterable of Dictionaries

### Parser Information
Compatibility:  linux

Source: [`jc/parsers/top_s.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/top_s.py)

Version 1.7 by Kelly Brazil (kellyjonbrazil@gmail.com)
