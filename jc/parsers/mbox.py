r"""jc - JSON Convert mbox mailbox file parser

Each message starts with a `From ` envelope line at the beginning of the input
or after an empty line. The empty line separating two messages is discarded.
The body is the original input text, including line endings, MIME encodings
and any >From quoting. Header names are lowercased; values are unfolded but
encoded words are kept as written. Repeated headers retain their order.

Usage (cli):

    $ cat messages.mbox | jc --mbox

Usage (module):

    import jc
    result = jc.parse('mbox', mailbox_text)

Schema:

    [
      {
        "envelope_from_line": string,
        "envelope_sender":    string or null,
        "envelope_date":      string or null,
        "envelope_date_epoch": integer or null,  # local time for unzoned dates
        "subject":            string or null,
        "from":               string or null,
        "to":                 string or null,
        "date":               string or null,
        "date_epoch_utc":     integer or null,
        "message_id":         string or null,
        "headers":            [{"name": string, "value": string}],
        "body":               string
      }
    ]

The top-level header fields use the first occurrence. Epoch fields are
omitted in raw mode; an unrecognized date keeps its text.
"""
import re
from datetime import datetime
from typing import Dict, Iterable, Iterator, List, Optional

import jc.utils


class info():
    """Provides parser metadata."""
    version = '1.0'
    description = 'mbox mailbox file parser'
    author = 'nk-batman21'
    author_email = 'viet_vip_kute@yahoo.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['file']


__version__ = info.version


def _messages(lines: Iterable[str]) -> Iterator[List[str]]:
    message: List[str] = []
    after_blank = True
    for line in lines:
        if after_blank and line.startswith('From '):
            if message:
                message.pop()  # The blank line before the next envelope.
                yield message
            message = [line]
        elif message:
            message.append(line)
        after_blank = line in ('\n', '\r\n')
    if message:
        yield message


def _offset_epoch(date: str, formats: Iterable[str]) -> Optional[int]:
    for fmt in formats:
        try:
            return int(datetime.strptime(date, fmt).timestamp())
        except (ValueError, OverflowError, OSError):
            continue
    return None


def _header_epoch(value: Optional[str]) -> Optional[int]:
    if not value:
        return None
    # Common RFC 5322 dates have an optional weekday and trailing zone comment.
    date = re.sub(r'^\w{3},[ \t]*', '', value)
    date = re.sub(r'[ \t]*\([^()]*\)[ \t]*$', '', date)
    date = re.sub(r'[ \t]+(?:UT|UTC|GMT)$', ' +0000', date, flags=re.IGNORECASE)
    return _offset_epoch(date, ('%d %b %Y %H:%M:%S %z', '%d %b %Y %H:%M %z'))


def _envelope_epoch(date: Optional[str]) -> Optional[int]:
    if date and re.search(r'[+-][0-9]{4}\b', date):
        return _offset_epoch(date, ('%a %b %d %H:%M:%S %Y %z', '%a %b %d %H:%M:%S %z %Y'))
    stamp = jc.utils.timestamp(date, format_hint=(1000, 7000))
    return stamp.utc if stamp.utc is not None else stamp.naive


def _parse_message(lines: List[str], raw: bool) -> Dict:
    envelope = lines[0].rstrip('\r\n')
    parts = re.split(r'[ \t]+', envelope, maxsplit=2)
    record: Dict = {
        'envelope_from_line': envelope,
        'envelope_sender': parts[1] if len(parts) > 1 and parts[1] else None,
        'envelope_date': parts[2] if len(parts) > 2 else None,
    }
    headers: List[Dict[str, str]] = []
    body = ''
    for i in range(1, len(lines)):
        line = lines[i]
        if line in ('\n', '\r\n'):
            body = ''.join(lines[i + 1:])
            break
        if line.endswith('\n'):
            line = line[:-2] if line.endswith('\r\n') else line[:-1]
        if headers and line.startswith((' ', '\t')):
            headers[-1]['value'] += line
        else:
            name, sep, text = line.partition(':')
            if sep and name:
                headers.append({'name': name.lower(), 'value': text.lstrip(' \t')})

    first: Dict[str, str] = {}
    for header in headers:
        first.setdefault(header['name'], header['value'])
    for key in ('subject', 'from', 'to', 'date', 'message-id'):
        record[key.replace('-', '_')] = first.get(key)
    if not raw:
        record['envelope_date_epoch'] = _envelope_epoch(record['envelope_date'])
        record['date_epoch_utc'] = _header_epoch(record['date'])
    record['headers'] = headers
    record['body'] = body
    return record


def parse(data: str, raw: bool = False, quiet: bool = False) -> List[Dict]:
    """Parse mbox text into one record per message."""
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)
    messages = _messages(jc.utils.splitlines(data, keepends=True))
    return [_parse_message(lines, raw) for lines in messages]
