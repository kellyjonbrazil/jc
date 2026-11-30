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
        "envelope_from_line":      string,
        "envelope_sender":         string/null,
        "envelope_date":           string/null,
        "envelope_date_epoch":     integer/null,
        "envelope_date_epoch_utc": integer/null,
        "subject":                 string/null,
        "from":                    string/null,
        "to":                      string/null,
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

    $ cat report.mbox | jc --mbox -p
    [
      {
        "envelope_from_line": "From - Tue Jan  2 12:00:00 UTC 2024",
        "envelope_sender": null,
        "envelope_date": "Tue Jan  2 12:00:00 UTC 2024",
        "subject": "Report",
        "from": null,
        "to": null,
        "date": null,
        "message_id": null,
        "headers": [
          {
            "name": "subject",
            "value": "Report"
          }
        ],
        "body": ">From the archive\n",
        "envelope_date_epoch": null,
        "envelope_date_epoch_utc": 1704196800,
        "date_epoch_utc": null
      }
    ]

    $ cat report.mbox | jc --mbox -p -r
    [
      {
        "envelope_from_line": "From - Tue Jan  2 12:00:00 UTC 2024",
        "envelope_sender": null,
        "envelope_date": "Tue Jan  2 12:00:00 UTC 2024",
        "subject": "Report",
        "from": null,
        "to": null,
        "date": null,
        "message_id": null,
        "headers": [
          {
            "name": "subject",
            "value": "Report"
          }
        ],
        "body": ">From the archive\n"
      }
    ]

<a id="jc.parsers.mbox.parse"></a>

### parse

```python
def parse(data: str, raw: bool = False, quiet: bool = False) -> List[Dict]
```

Main text parsing function

Parameters:

    data:        (string)  mbox text; bodies retain their line endings,
                           MIME encodings and >From quoting
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    List of Dictionaries. Raw or processed structured data.

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/mbox.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/mbox.py)

Version 1.0 by nk-batman21 (viet_vip_kute@yahoo.com)
