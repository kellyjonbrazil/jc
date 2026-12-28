[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.free"></a>

# jc.parsers.free

jc - JSON Convert `free` command output parser

> Note: The `-L` option is not supported.

Usage (cli):

    $ free | jc --free

or

    $ jc free

Usage (module):

    import jc
    result = jc.parse('free', free_command_output)

Schema:

    [
      {
        "type":                 string,
        "total":                integer,
        "used":                 integer,
        "free":                 integer,
        "shared":               integer,
        "buff_cache":           integer,
        "available":            integer,
        "total_bytes":          integer,      # [0]
        "used_bytes":           integer,      # [0]
        "free_bytes":           integer,      # [0]
        "shared_bytes":         integer,      # [0]
        "buff_cache_bytes":     integer,      # [0]
        "available_bytes":      integer       # [0]
      }
    ]

    [0] only with `free -h`. The other size fields are converted to KiB
        to match the default `free` output.

Examples:

    $ free | jc --free -p
    [
      {
        "type": "Mem",
        "total": 3861340,
        "used": 220508,
        "free": 3381972,
        "shared": 11800,
        "buff_cache": 258860,
        "available": 3397784
      },
      {
        "type": "Swap",
        "total": 2097148,
        "used": 0,
        "free": 2097148
      }
    ]

    $ free -h | jc --free -p
    [
      {
        "type": "Mem",
        "total": 8074035,
        "used": 1677722,
        "free": 1363149,
        "shared": 8397,
        "buff_cache": 5242880,
        "available": 6396314,
        "total_bytes": 8267812044,
        "used_bytes": 1717986918,
        "free_bytes": 1395864371,
        "shared_bytes": 8598323,
        "buff_cache_bytes": 5368709120,
        "available_bytes": 6549825126
      },
      {
        "type": "Swap",
        "total": 8074035,
        "used": 0,
        "free": 8074035,
        "total_bytes": 8267812044,
        "used_bytes": 0,
        "free_bytes": 8267812044
      }
    ]

    $ free | jc --free -p -r
    [
      {
        "type": "Mem",
        "total": "2017300",
        "used": "213104",
        "free": "1148452",
        "shared": "1176",
        "buff_cache": "655744",
        "available": "1622204"
      },
      {
        "type": "Swap",
        "total": "2097148",
        "used": "0",
        "free": "2097148"
      }
    ]

<a id="jc.parsers.free.parse"></a>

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

Source: [`jc/parsers/free.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/free.py)

Version 1.12 by Kelly Brazil (kellyjonbrazil@gmail.com)
