[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.tnsnames"></a>

# jc.parsers.tnsnames

jc - JSON Convert `tnsnames.ora` file parser

Usage (cli):

    $ cat tnsnames.ora | jc --tnsnames

Usage (module):

    import jc
    result = jc.parse('tnsnames', tnsnames_file_output)

Schema:

    [
      {
        "name":                       string/null,   # [0]
        "aliases": [
                                      string
        ],
        "description": {                             # [1]
          "source_route":             string,
          "hops": [                                  # [2]
            {
              ...
            }
          ],
          "load_balance":             string,
          "failover":                 string,
          "connect_timeout":          string,
          "connect_timeout_ms":       integer/null,  # [3]
          "address_list": [
            {
              "load_balance":         string,
              "failover":             string,
              "address": [
                {
                  "protocol":         string,
                  "host":             string,
                  "port":             string,
                  "port_int":         integer/null,  # [3]
                  "key":              string
                }
              ]
            }
          ],
          "connect_data": {
            ...
          },
          ...
        },
        "description_list": {
          "description": [
            {
              ...
            }
          ]
        },
        "ifile":                      string         # [4]
      }
    ]

    [0] The first of the comma-separated net service names. `aliases` holds
        all of them.
    [1] Containers keep the parameter names (lower-cased) and the nesting of
        the file. `address`, `address_list`, and a `description` under
        `description_list` are always lists.
    [2] Only with `source_route`: the addresses in file order, including
        those in a nested `address_list`.
    [3] Numeric parameters keep the text from the file and get a converted
        field, null when it is not a number: `port_int`, `sdu_bytes`,
        `recv_buf_size_bytes`, `send_buf_size_bytes`, `queuesize_int`,
        `retries_int`, `retry_count_int`, `delay_seconds`,
        `server_wait_timeout_seconds`, `connect_timeout_ms`, and
        `transport_connect_timeout_ms`.
    [4] `IFILE` includes are items with the path in `ifile`, `name` null, and
        `aliases` empty. The included file is not read.

Examples:

    $ cat tnsnames.ora
    SALES =
      (DESCRIPTION =
        (ADDRESS_LIST =
          (LOAD_BALANCE = on)
          (FAILOVER = on)
          (ADDRESS = (PROTOCOL = tcp)(HOST = sales1-svr)(PORT = 1521))
          (ADDRESS = (PROTOCOL = tcp)(HOST = sales2-svr)(PORT = 1521))
        )
        (CONNECT_DATA =
          (SERVICE_NAME = sales.us.example.com)
          (SERVER = DEDICATED)
          (FAILOVER_MODE = (TYPE = SELECT)(METHOD = BASIC)(RETRIES = 180)(DELAY = 5))
        )
      )

    $ cat tnsnames.ora | jc --tnsnames -p
    [
      {
        "name": "SALES",
        "aliases": [
          "SALES"
        ],
        "description": {
          "address_list": [
            {
              "load_balance": "on",
              "failover": "on",
              "address": [
                {
                  "protocol": "tcp",
                  "host": "sales1-svr",
                  "port": "1521",
                  "port_int": 1521
                },
                {
                  "protocol": "tcp",
                  "host": "sales2-svr",
                  "port": "1521",
                  "port_int": 1521
                }
              ]
            }
          ],
          "connect_data": {
            "service_name": "sales.us.example.com",
            "server": "DEDICATED",
            "failover_mode": {
              "type": "SELECT",
              "method": "BASIC",
              "retries": "180",
              "retries_int": 180,
              "delay": "5",
              "delay_seconds": 5
            }
          }
        }
      }
    ]

    $ cat tnsnames.ora | jc --tnsnames -p -r
    [
      {
        "name": "SALES",
        "aliases": [
          "SALES"
        ],
        "description": {
          "address_list": [
            {
              "load_balance": "on",
              "failover": "on",
              "address": [
                {
                  "protocol": "tcp",
                  "host": "sales1-svr",
                  "port": "1521"
                },
                {
                  "protocol": "tcp",
                  "host": "sales2-svr",
                  "port": "1521"
                }
              ]
            }
          ],
          "connect_data": {
            "service_name": "sales.us.example.com",
            "server": "DEDICATED",
            "failover_mode": {
              "type": "SELECT",
              "method": "BASIC",
              "retries": "180",
              "delay": "5"
            }
          }
        }
      }
    ]

<a id="jc.parsers.tnsnames.parse"></a>

### parse

```python
def parse(data: str,
          raw: bool = False,
          quiet: bool = False) -> List[Dict[str, Any]]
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

Source: [`jc/parsers/tnsnames.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/tnsnames.py)

Version 1.0 by Tung Lam (53996158+tunglambk@users.noreply.github.com)
