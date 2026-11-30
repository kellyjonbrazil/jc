[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.mbox_s"></a>

# jc.parsers.mbox_s

jc - JSON Convert `mbox` file streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

> Note: When used with the CLI, CRLF line endings in the message body are
> converted to LF.

Usage (cli):

    $ cat messages.mbox | jc --mbox-s

Usage (module):

    import jc

    result = jc.parse('mbox_s', mailbox_text.split('\n'))
    for item in result:
        # do something

Schema:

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
      "body":                    string,

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":               boolean,     # false if error parsing
        "error":                 string,      # exists if "success" is false
        "line":                  string       # exists if "success" is false
      }
    }

Examples:

    $ cat inbox.mbox | jc --mbox-s
    {"envelope_from_line":"From billing@example.com  Mon Nov 30 00:49:11 2026","envelope_sender":"billing@example.com",...,"body":"Invoice 42 is attached.\n>From the billing team.\n","envelope_date_epoch":1796028551,"envelope_date_epoch_utc":null,"date_epoch_utc":1709798400}
    {"envelope_from_line":"From news@example.net  Mon Nov 30 00:49:11 2026","envelope_sender":"news@example.net",...,"body":"No news.\n","envelope_date_epoch":1796028551,"envelope_date_epoch_utc":null,"date_epoch_utc":1709895600}
    ...

    $ cat inbox.mbox | jc --mbox-s -r
    {"envelope_from_line":"From billing@example.com  Mon Nov 30 00:49:11 2026","envelope_sender":"billing@example.com",...,"body":"Invoice 42 is attached.\n>From the billing team.\n"}
    {"envelope_from_line":"From news@example.net  Mon Nov 30 00:49:11 2026","envelope_sender":"news@example.net",...,"body":"No news.\n"}
    ...

<a id="jc.parsers.mbox_s.parse"></a>

### parse

```python
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> Iterator[Dict[str, Any] | Tuple[BaseException, str]]
```

Main text parsing generator function. Returns an iterable object.

Parameters:

    data:              (iterable)  line-based text data to parse
                                   (e.g. sys.stdin or str.split('\n'))

    raw:               (boolean)   unprocessed output if True
    quiet:             (boolean)   suppress warning messages if True
    ignore_exceptions: (boolean)   ignore parsing exceptions if True


Returns:

    Iterable of Dictionaries

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/mbox_s.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/mbox_s.py)

Version 1.0 by Kelly Brazil (kellyjonbrazil@gmail.com)
