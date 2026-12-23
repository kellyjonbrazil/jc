[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.xprop"></a>

# jc.parsers.xprop

jc - JSON Convert `xprop` command output parser

Usage (cli):

    $ xprop -root | jc --xprop

or

    $ jc xprop -root

Usage (module):

    import jc
    result = jc.parse('xprop', xprop_command_output)

Schema:

    [
      {
        "name":             string,
        "type":             string/null,
        "value": [
                            string/integer/boolean
        ],
        "properties": {
          "<key>":          string/integer/boolean,
          "details": [
                            string
          ]
        },
        "message":          string
      }
    ]

Examples:

    $ xprop -name xeyes | jc --xprop -p
    [
      {
        "name": "WM_PROTOCOLS",
        "type": "ATOM",
        "value": [
          "WM_DELETE_WINDOW"
        ],
        "properties": {},
        "message": ""
      },
      {
        "name": "WM_CLIENT_LEADER",
        "type": "WINDOW",
        "value": [
          "0x20000a"
        ],
        "properties": {},
        "message": ""
      },
      {
        "name": "WM_LOCALE_NAME",
        "type": "STRING",
        "value": [
          "en_US.UTF-8"
        ],
        "properties": {},
        "message": ""
      },
      {
        "name": "WM_CLASS",
        "type": "STRING",
        "value": [
          "xeyes",
          "XEyes"
        ],
        "properties": {},
        "message": ""
      },
      ...
    ]

    $ xprop -name xeyes | jc --xprop -p -r
    [
      {
        "name": "WM_PROTOCOLS",
        "type": "ATOM",
        "value": "protocols  WM_DELETE_WINDOW"
      },
      {
        "name": "WM_CLIENT_LEADER",
        "type": "WINDOW",
        "value": "window id # 0x20000a"
      },
      {
        "name": "WM_CLASS",
        "type": "STRING",
        "value": "\"xeyes\", \"XEyes\""
      },
      ...
    ]

<a id="jc.parsers.xprop.parse"></a>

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
Compatibility:  linux, darwin, cygwin, freebsd

Source: [`jc/parsers/xprop.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/xprop.py)

Version 1.0 by mayoka0 (207376648+mayoka0@users.noreply.github.com)
