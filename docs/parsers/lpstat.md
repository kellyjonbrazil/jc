[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.lpstat"></a>

# jc.parsers.lpstat

jc - JSON Convert `lpstat` command parser

> Note: The output must be in English (e.g. run `lpstat` with `LC_ALL=C`).
> Lines the parser does not recognize, such as `lpstat -l` details, are
> skipped with a warning.

Usage (cli):

    $ lpstat -t | jc --lpstat

or

    $ jc lpstat -t

Usage (module):

    import jc
    result = jc.parse('lpstat', lpstat_command_output)

Schema:

    {
      "scheduler_running":   boolean/null,
      "default_destination": string/null,
      "printers": [
        {
          "printer":                        string,
          "members": [
                                            string
          ],
          "device":                         string/null,
          "accepting":                      boolean/null,
          "accepting_requests_since":       string/null,
          "accepting_requests_since_epoch": integer/null,
          "status":                         string/null,
          "printing_job":                   string/null,
          "enabled_since":                  string/null,
          "enabled_since_epoch":            integer/null,
          "disabled_since":                 string/null,
          "disabled_since_epoch":           integer/null,
          "reasons": [
                                            string
          ]
        }
      ],
      "jobs": [
        {
          "job":             string,
          "printer":         string,
          "user":            string,
          "size":            integer/null,
          "submitted":       string/null,
          "submitted_epoch": integer/null
        }
      ]
    }

Examples:

    $ lpstat -t | jc --lpstat -p
    {
      "scheduler_running": true,
      "default_destination": "Office_Printer",
      "printers": [
        {
          "printer": "All_Printers",
          "members": [
            "Lab_Printer",
            "Front_Desk"
          ],
          "device": "///dev/null",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "idle",
          "printing_job": null,
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "enabled_since_epoch": 1796015702,
          "disabled_since": null,
          "disabled_since_epoch": null,
          "reasons": []
        },
        {
          "printer": "Basement",
          "members": [],
          "device": "socket://192.0.2.20:9100",
          "accepting": false,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "idle",
          "printing_job": null,
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "enabled_since_epoch": 1796015702,
          "disabled_since": null,
          "disabled_since_epoch": null,
          "reasons": [
            "Moving to the new office"
          ]
        },
        {
          "printer": "Front_Desk",
          "members": [],
          "device": "lpd://192.0.2.15/queue",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "disabled",
          "printing_job": null,
          "enabled_since": null,
          "enabled_since_epoch": null,
          "disabled_since": "Sun Nov 29 21:15:02 2026",
          "disabled_since_epoch": 1796015702,
          "reasons": [
            "Out of toner"
          ]
        },
        {
          "printer": "Lab_Printer",
          "members": [],
          "device": "ipp://lab-printer.example.com:631/ipp/print",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "disabled",
          "printing_job": null,
          "enabled_since": null,
          "enabled_since_epoch": null,
          "disabled_since": "Sun Nov 29 21:15:02 2026",
          "disabled_since_epoch": 1796015702,
          "reasons": [
            "Paused"
          ]
        },
        {
          "printer": "Office_Printer",
          "members": [],
          "device": "socket://127.0.0.1:9100",
          "accepting": true,
          "accepting_requests_since": "Sun Nov 29 21:15:02 2026",
          "accepting_requests_since_epoch": 1796015702,
          "status": "printing",
          "printing_job": "Office_Printer-4",
          "enabled_since": "Sun Nov 29 21:15:02 2026",
          "enabled_since_epoch": 1796015702,
          "disabled_since": null,
          "disabled_since_epoch": null,
          "reasons": [
            "The printer may not exist or is unavailable at this time."
          ]
        }
      ],
      "jobs": [
        {
          "job": "Lab_Printer-1",
          "printer": "Lab_Printer",
          "user": "root",
          "size": 1024,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        },
        {
          "job": "Lab_Printer-2",
          "printer": "Lab_Printer",
          "user": "alice",
          "size": 19456,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        },
        {
          "job": "Front_Desk-3",
          "printer": "Front_Desk",
          "user": "root",
          "size": 1024,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        },
        {
          "job": "Office_Printer-4",
          "printer": "Office_Printer",
          "user": "root",
          "size": 1024,
          "submitted": "Sun Nov 29 21:15:02 2026",
          "submitted_epoch": 1796015702
        }
      ]
    }

or

    $ lpstat -o | jc --lpstat -p -r
    {
      "printers": [],
      "jobs": [
        {
          "job": "Lab_Printer-1",
          "printer": "Lab_Printer",
          "user": "root",
          "size": "1024",
          "submitted": "Sun Nov 29 21:15:02 2026"
        }
      ]
    }

<a id="jc.parsers.lpstat.parse"></a>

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

    Dictionary. Raw or processed structured data.

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/lpstat.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/lpstat.py)

Version 1.0 by PerryLink (PerryLink@users.noreply.github.com)
