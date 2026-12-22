[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.mbox"></a>

# jc.parsers.mbox

jc - JSON Convert `mbox` file parser

Usage (cli):

    $ cat messages.mbox | jc --mbox

Usage (module):

    import jc
    result = jc.parse('mbox', mailbox_text)

Schema:

    [
      {
        "envelope":                string,
        "envelope_sender":         string/null,
        "envelope_date":           string/null,
        "envelope_date_epoch":     integer/null,
        "envelope_date_epoch_utc": integer/null,
        "subject":                 string/null,
        "subject_decoded":         string/null,
        "from":                    string/null,
        "from_decoded":            string/null,
        "to":                      string/null,
        "to_decoded":              string/null,
        "date":                    string/null,
        "date_epoch_utc":          integer/null,
        "message_id":              string/null,
        "headers": [
          {
            "name":                string,
            "value":               string
          }
        ],
        "body":                    string
      }
    ]

Examples:

    $ cat sent.mbox | jc --mbox -p
    [
      {
        "envelope": "From author@example.invalid Sun Nov 29 23:40:16 2026",
        "envelope_sender": "author@example.invalid",
        "envelope_date": "Sun Nov 29 23:40:16 2026",
        "subject": "Parser fixture",
        "from": "Example Author <author@example.invalid>",
        "to": "list@example.invalid",
        "date": "Sun, 29 Nov 2026 23:40:16 +0000",
        "message_id": "<awy34C8WY3lu6CD_@example.invalid>",
        "headers": [
          {
            "name": "date",
            "value": "Sun, 29 Nov 2026 23:40:16 +0000"
          },
          {
            "name": "from",
            "value": "Example Author <author@example.invalid>"
          },
          {
            "name": "to",
            "value": "list@example.invalid"
          },
          {
            "name": "subject",
            "value": "Parser fixture"
          },
          {
            "name": "message-id",
            "value": "<awy34C8WY3lu6CD_@example.invalid>"
          },
          {
            "name": "mime-version",
            "value": "1.0"
          },
          {
            "name": "content-type",
            "value": "text/plain; charset=us-ascii"
          },
          {
            "name": "content-disposition",
            "value": "inline"
          },
          {
            "name": "status",
            "value": "RO"
          },
          {
            "name": "content-length",
            "value": "34"
          },
          {
            "name": "lines",
            "value": "2"
          }
        ],
        "body": "Body line\nFrom a quoted body line\n",
        "envelope_date_epoch": 1796024416,
        "envelope_date_epoch_utc": null,
        "date_epoch_utc": 1795995616,
        "subject_decoded": "Parser fixture",
        "from_decoded": "Example Author <author@example.invalid>",
        "to_decoded": "list@example.invalid"
      }
    ]

    $ cat sent.mbox | jc --mbox -p -r
    [
      {
        "envelope": "From author@example.invalid Sun Nov 29 23:40:16 2026",
        "envelope_sender": "author@example.invalid",
        "envelope_date": "Sun Nov 29 23:40:16 2026",
        "subject": "Parser fixture",
        "from": "Example Author <author@example.invalid>",
        "to": "list@example.invalid",
        "date": "Sun, 29 Nov 2026 23:40:16 +0000",
        "message_id": "<awy34C8WY3lu6CD_@example.invalid>",
        "headers": [
          {
            "name": "date",
            "value": "Sun, 29 Nov 2026 23:40:16 +0000"
          },
          {
            "name": "from",
            "value": "Example Author <author@example.invalid>"
          },
          ...
        ],
        "body": "Body line\nFrom a quoted body line\n"
      }
    ]

<a id="jc.parsers.mbox.parse"></a>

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
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/mbox.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/mbox.py)

Version 1.0 by nk-batman21 (viet_vip_kute@yahoo.com)
