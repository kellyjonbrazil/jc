[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.host"></a>

# jc.parsers.host

jc - JSON Convert `host` command output parser

Supports parsing of the most commonly used RR types (A, AAAA, MX, PTR,
TXT)

Usage (cli):

    $ host google.com | jc --host

or

    $ jc host google.com

Usage (module):

    import jc
    result = jc.parse('host', host_command_output)

Schema:

    [
      {
        "hostname":     string,         # [0]
        "address": [
                        string
        ],
        "v6-address": [
                        string
        ],
        "mail": [
                        string
        ],
        "text": [
                        string          # [1]
        ],
        "pointer": [
                        string          # [2]
        ]
      }
    ]

    [
      {
        "nameserver":   string,         # [3]
        "zone":         string,
        "mname":        string,
        "rname":        string,
        "serial":       integer,
        "refresh":      integer,
        "retry":        integer,
        "expire":       integer,
        "minimum":      integer
      }
    ]

    [0] one record per owner name, in order of first appearance. Names
        are compared case-insensitively and the first spelling is kept
    [1] a TXT record of several strings keeps the separators between
        them, e.g. `v=spf1 include:a.example" "-all`
    [2] the names of an address, e.g. for `host 8.8.8.8`
    [3] with `host -C`, a nameserver that did not answer with an SOA
        record (e.g. `not found: 5(REFUSED)`) has only this field

Examples:

    $ host google.com | jc --host
    [
      {
        "hostname": "google.com",
        "address": [
          "142.251.39.110"
        ],
        "v6-address": [
          "2a00:1450:400e:811::200e"
        ],
        "mail": [
          "smtp.google.com."
        ]
      }
    ]

    $ jc host -C sunet.se
    [
      {
        "nameserver": "2001:6b0:7::2",
        "zone": "sunet.se",
        "mname": "sunic.sunet.se.",
        "rname": "hostmaster.sunet.se.",
        "serial": "2023090401",
        "refresh": "28800",
        "retry": "7200",
        "expire": "604800",
        "minimum": "300"
      },
      {
        ...
      }
    ]

<a id="jc.parsers.host.parse"></a>

### parse

```python
def parse(data: str, raw: bool = False, quiet: bool = False)
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    List of Dictionaries. Raw or processed structured data.

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/host.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/host.py)

Version 1.4 by Pettai (pettai@sunet.se)
