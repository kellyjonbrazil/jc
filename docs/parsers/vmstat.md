[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.vmstat"></a>

# jc.parsers.vmstat

jc - JSON Convert `vmstat` command output parser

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

<a id="jc.parsers.vmstat.parse"></a>

### parse

```python
def parse(data, raw=False, quiet=False)
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    List of Dictionaries. Raw or processed structured data.

### Parser Information
Compatibility:  linux

Source: [`jc/parsers/vmstat.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/vmstat.py)

Version 1.8 by Kelly Brazil (kellyjonbrazil@gmail.com)
