[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.systemctl_lt"></a>

# jc.parsers.systemctl_lt

jc - JSON Convert `systemctl list-timers` command output
parser

The `next_epoch` and `last_epoch` calculated timestamp fields are naive.
(i.e. based on the local time of the system the parser is run on)

The `next_epoch_utc` and `last_epoch_utc` calculated timestamp fields are
timezone-aware and are only available if the timezone field is UTC.

Usage (cli):

    $ systemctl list-timers | jc --systemctl-lt

or

    $ jc systemctl list-timers

Usage (module):

    import jc
    result = jc.parse('systemctl_lt', systemctl_lt_command_output)

Schema:

    [
      {
        "next":             string/null,
        "next_epoch":       integer/null,   # naive timestamp
        "next_epoch_utc":   integer/null,   # timezone-aware timestamp
        "left":             string/null,
        "last":             string/null,
        "last_epoch":       integer/null,   # naive timestamp
        "last_epoch_utc":   integer/null,   # timezone-aware timestamp
        "passed":           string/null,
        "unit":             string,
        "activates":        string/null
      }
    ]

    Values that systemctl prints as `-` or `n/a` are null. The words `left`
    and `ago` are part of the `left` and `passed` strings if this version of
    systemctl prints them.

Examples:

    $ systemctl list-timers | jc --systemctl-lt -p
    [
      {
        "next": "Fri 2027-01-01 00:00:00 UTC",
        "left": "22h left",
        "last": "Thu 2026-12-31 01:12:55 UTC",
        "passed": "2min 35s ago",
        "unit": "dpkg-db-backup.timer",
        "activates": "dpkg-db-backup.service",
        "next_epoch": 1798790400,
        "next_epoch_utc": 1798761600,
        "last_epoch": 1798708375,
        "last_epoch_utc": 1798679575
      },
      ...
    ]

    $ systemctl list-timers | jc --systemctl-lt -p -r
    [
      {
        "next": "Fri 2027-01-01 00:00:00 UTC",
        "left": "22h left",
        "last": "Thu 2026-12-31 01:12:55 UTC",
        "passed": "2min 35s ago",
        "unit": "dpkg-db-backup.timer",
        "activates": "dpkg-db-backup.service"
      },
      ...
    ]

<a id="jc.parsers.systemctl_lt.parse"></a>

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

Source: [`jc/parsers/systemctl_lt.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/systemctl_lt.py)

Version 1.0 by Rachi40 (Rachi40@users.noreply.github.com)
