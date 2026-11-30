r"""jc - JSON Convert `mbox` file streaming parser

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
"""
from typing import Dict, Iterable, List, Optional, Tuple, Union

import jc.utils
import jc.parsers.mbox as mbox
from jc.streaming import (
    add_jc_meta, streaming_input_type_check, streaming_line_input_type_check, raise_or_yield
)
from jc.jc_types import JSONDictType, StreamingOutputType


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`mbox` file streaming parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Using the mbox parser'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['file']
    streaming = True


__version__ = info.version


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    return mbox._process([proc_data])[0]


def _record(
    lines: List[str],
    raw: bool,
    ignore_exceptions: bool
) -> Union[JSONDictType, Tuple[BaseException, str]]:
    """Build the output for one message, or the error for it"""
    try:
        record = mbox._parse_message(lines)
        return record if raw else _process(record)
    except Exception as e:
        return raise_or_yield(ignore_exceptions, e, lines[0])


@add_jc_meta
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> StreamingOutputType:
    """
    Main text parsing generator function. Returns an iterable object.

    Parameters:

        data:              (iterable)  line-based text data to parse
                                       (e.g. sys.stdin or str.split('\\n'))

        raw:               (boolean)   unprocessed output if True
        quiet:             (boolean)   suppress warning messages if True
        ignore_exceptions: (boolean)   ignore parsing exceptions if True


    Returns:

        Iterable of Dictionaries
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    streaming_input_type_check(data)

    framer = mbox._Framer()

    # Lines from str.split('\n') have no line ending, so one is added to all
    # but the last line, which is kept as it is (or dropped if it is the empty
    # string after a final newline). The output is then the same as the mbox
    # parser's. The last line is only known when the next one arrives.
    pending: Optional[str] = None

    for line in data:
        try:
            streaming_line_input_type_check(line)
        except Exception as e:
            yield raise_or_yield(ignore_exceptions, e, str(line))
            continue

        if pending is not None:
            message = framer.feed(pending if pending.endswith('\n') else pending + '\n')
            if message:
                yield _record(message, raw, ignore_exceptions)

        pending = line

    if pending:
        message = framer.feed(pending)
        if message:
            yield _record(message, raw, ignore_exceptions)

    message = framer.finish()
    if message:
        yield _record(message, raw, ignore_exceptions)
