[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.pidstat"></a>

# jc.parsers.pidstat

jc - JSON Convert `pidstat -h -H` command output parser

Must use the `-h -H` options in `pidstat` (only `-h` on older versions of
`sysstat` that don't have `-H`). All other `pidstat` options are supported
in combination with these options.

> Note: Process names and command lines with newlines are not supported.

Usage (cli):

    $ pidstat -h -H | jc --pidstat

or

    $ jc pidstat -h -H

Usage (module):

    import jc
    result = jc.parse('pidstat', pidstat_command_output)

Schema:

    [
      {
        "time":                  integer,
        "uid":                   integer,
        "pid":                   integer,
        "tgid":                  integer/null,
        "tid":                   integer/null,
        "percent_usr":           float,
        "percent_system":        float,
        "percent_guest":         float,
        "percent_wait":          float,
        "percent_cpu":           float,
        "cpu":                   integer,
        "minflt_s":              float,
        "majflt_s":              float,
        "vsz":                   integer,
        "rss":                   integer,
        "percent_mem":           float,
        "stksize":               integer,
        "stkref":                integer,
        "kb_rd_s":               float,
        "kb_wr_s":               float,
        "kb_ccwr_s":             float,
        "iodelay":               integer,
        "cswch_s":               float,
        "nvcswch_s":             float,
        "usr_ms":                integer,
        "system_ms":             integer,
        "guest_ms":              integer,
        "threads":               integer,
        "fd_nr":                 integer,
        "prio":                  integer,
        "policy":                string,
        "command":               string,
        "<size field>_bytes":    integer  # [0]
      }
    ]

    [0] only if the size is printed with a unit (`pidstat --human`). The
        size fields are vsz, rss, stksize, stkref, kb_rd_s, kb_wr_s, and
        kb_ccwr_s. The field itself is then converted to kB (1024 bytes)

Examples:

    $ pidstat -hHl | jc --pidstat -p
    [
      {
        "time": 1646859134,
        "uid": 0,
        "pid": 1,
        "percent_usr": 0.0,
        "percent_system": 0.03,
        "percent_guest": 0.0,
        "percent_cpu": 0.03,
        "cpu": 0,
        "command": "/usr/lib/systemd/systemd --switched-root --system..."
      },
      {
        "time": 1646859134,
        "uid": 0,
        "pid": 6,
        "percent_usr": 0.0,
        "percent_system": 0.0,
        "percent_guest": 0.0,
        "percent_cpu": 0.0,
        "cpu": 0,
        "command": "ksoftirqd/0"
      },
      {
        "time": 1646859134,
        "uid": 0,
        "pid": 2263,
        "percent_usr": 0.0,
        "percent_system": 0.0,
        "percent_guest": 0.0,
        "percent_cpu": 0.0,
        "cpu": 0,
        "command": "kworker/0:0"
      }
    ]

    $ pidstat -hHl | jc --pidstat -p -r
    [
      {
        "time": "1646859134",
        "uid": "0",
        "pid": "1",
        "percent_usr": "0.00",
        "percent_system": "0.03",
        "percent_guest": "0.00",
        "percent_cpu": "0.03",
        "cpu": "0",
        "command": "/usr/lib/systemd/systemd --switched-root --system..."
      },
      {
        "time": "1646859134",
        "uid": "0",
        "pid": "6",
        "percent_usr": "0.00",
        "percent_system": "0.00",
        "percent_guest": "0.00",
        "percent_cpu": "0.00",
        "cpu": "0",
        "command": "ksoftirqd/0"
      },
      {
        "time": "1646859134",
        "uid": "0",
        "pid": "2263",
        "percent_usr": "0.00",
        "percent_system": "0.00",
        "percent_guest": "0.00",
        "percent_cpu": "0.00",
        "cpu": "0",
        "command": "kworker/0:0"
      }
    ]

<a id="jc.parsers.pidstat.parse"></a>

### parse

```python
def parse(data: str, raw: bool = False, quiet: bool = False) -> List[Dict]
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

Source: [`jc/parsers/pidstat.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/pidstat.py)

Version 1.6 by Kelly Brazil (kellyjonbrazil@gmail.com)
