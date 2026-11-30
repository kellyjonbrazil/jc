r"""jc - JSON Convert `mbox` file parser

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
"""
import base64
import binascii
import codecs
import re
from datetime import datetime
from typing import Dict, Iterable, Iterator, List, Optional, Tuple

import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`mbox` file parser'
    author = 'nk-batman21'
    author_email = 'viet_vip_kute@yahoo.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['file']


__version__ = info.version

# Limit date conversion only; the original field value remains in the record.
_MAX_DATE_LENGTH = 128

# An envelope line is `From `, the sender, and a ctime date at the end of the
# line, e.g. `From user@example.com Mon Sep 17 00:00:00 2001`. Some writers add
# a zone after the time or the year, or `remote from <host>` (UUCP). The sender
# can contain spaces: Apple Mail writes a display name before the address.
# Writers such as git and Mutt do not quote body lines that start with
# `From `, so a line without a date does not start a message.
_ENVELOPE_RE = re.compile(
    r'From (?P<sender>.*?)[ \t]'
    r'(?P<date>'
    r'(?:[A-Za-z]{3}[ \t]+)?'                       # weekday
    r'[A-Za-z]{3}[ \t]+[0-9]{1,2}[ \t]+'            # month and day
    r'[0-9]{1,2}:[0-9]{2}(?::[0-9]{2})?[ \t]+'      # time
    r'(?:(?:[A-Za-z]{1,5}|[+-][0-9]{4})[ \t]+)?'    # zone before the year
    r'[0-9]{4}'                                     # year
    r'(?:[ \t]+[+-][0-9]{4})?'                      # zone after the year
    r'(?:[ \t]+remote from [^\r\n]*)?'              # UUCP
    r')[ \t]*(?:\r?\n)?\Z'
)

# real envelope lines are short: skip the date search on longer lines
_MAX_ENVELOPE_LENGTH = 1000


def _envelope_match(line: str) -> Optional['re.Match']:
    if not line.startswith('From ') or len(line) > _MAX_ENVELOPE_LENGTH:
        return None
    return _ENVELOPE_RE.match(line)


def _is_envelope(line: str) -> bool:
    return _envelope_match(line) is not None


class _Framer():
    """
    Collect lines (with their line endings) into messages. Shared with the
    mbox-s streaming parser.
    """
    def __init__(self) -> None:
        self.message: List[str] = []
        self.after_blank = True

    def feed(self, line: str) -> Optional[List[str]]:
        """Add a line. Returns the previous message when this line starts a new one."""
        finished = None
        if self.after_blank and _is_envelope(line):
            if self.message:
                self.message.pop()  # The blank line before the next envelope.
                finished = self.message
            self.message = [line]
        elif self.message:
            self.message.append(line)
        self.after_blank = line in ('\n', '\r\n')
        return finished

    def finish(self) -> Optional[List[str]]:
        """Return the last message, without the empty line that ends the mailbox."""
        if not self.message:
            return None
        if self.after_blank:
            self.message.pop()
        finished, self.message = self.message, []
        return finished


def _messages(lines: Iterable[str]) -> Iterator[List[str]]:
    framer = _Framer()
    for line in lines:
        message = framer.feed(line)
        if message:
            yield message
    message = framer.finish()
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
    if not value or len(value) > _MAX_DATE_LENGTH:
        return None
    # Common RFC 5322 dates have an optional weekday and trailing zone comment.
    date = re.sub(r'^\w{3},[ \t]*', '', value.rstrip(' \t'))
    date = re.sub(r'\([^()]*\)$', '', date).rstrip(' \t')
    if date.upper().endswith((' UT', ' UTC', ' GMT', '\tUT', '\tUTC', '\tGMT')):
        date = date.rsplit(None, 1)[0] + ' +0000'
    return _offset_epoch(date, ('%d %b %Y %H:%M:%S %z', '%d %b %Y %H:%M %z'))


def _envelope_epochs(date: Optional[str]) -> Tuple[Optional[int], Optional[int]]:
    if not date or len(date) > _MAX_DATE_LENGTH:
        return None, None
    if re.search(r'[+-][0-9]{4}\b', date):
        utc = _offset_epoch(date, ('%a %b %d %H:%M:%S %Y %z', '%a %b %d %H:%M:%S %z %Y'))
        return None, utc
    stamp = jc.utils.timestamp(date, format_hint=(1000, 7000))
    if stamp.utc is not None:
        return None, stamp.utc
    # Only an unzoned ctime envelope can be interpreted in local time.
    if len(date.split()) == 5:
        return stamp.naive, None
    return None, None


def _parse_message(lines: List[str]) -> Dict:
    envelope = lines[0].rstrip('\r\n')
    match = _envelope_match(lines[0])
    sender = match.group('sender').strip(' \t') if match else None
    record: Dict = {
        'envelope': envelope,
        'envelope_sender': sender if sender not in (None, '', '-') else None,
        'envelope_date': match.group('date') if match else None,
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
            # raw output keeps the folded value as written
            headers[-1]['value'] += '\n' + line
        else:
            # obsolete syntax allows whitespace before the colon (`Subject : x`)
            name, sep, text = line.partition(':')
            name = name.rstrip(' \t')
            if sep and name:
                headers.append({'name': name.lower(), 'value': text.lstrip(' \t')})

    first: Dict[str, str] = {}
    for header in headers:
        first.setdefault(header['name'], header['value'])
    for key in ('subject', 'from', 'to', 'date', 'message-id'):
        record[key.replace('-', '_')] = first.get(key)
    record['headers'] = headers
    record['body'] = body
    return record


# RFC 2047 encoded word: =?charset?encoding?text?= (charset can have *language)
_ENCODED_WORD_RE = re.compile(r'=\?([^?\s*]+)(?:\*[^?\s]*)?\?([BbQq])\?([^?\s]*)\?=')
_Q_HEX_RE = re.compile(r'=([0-9A-Fa-f]{2})')


def _decode_word(match: 're.Match') -> Optional[str]:
    """Decode one encoded word, or return None if it can not be decoded."""
    charset, encoding, text = match.groups()
    try:
        codecs.lookup(charset)
        if encoding in 'Bb':
            data = base64.b64decode(text + '=' * (-len(text) % 4), validate=True)
        else:
            data = _Q_HEX_RE.sub(lambda m: chr(int(m.group(1), 16)),
                                 text.replace('_', ' ')).encode('latin-1')
        return data.decode(charset, errors='replace')
    except (LookupError, binascii.Error, ValueError, UnicodeEncodeError):
        return None


def _decode_header(value: Optional[str]) -> Optional[str]:
    """Decode the RFC 2047 encoded words in a header value."""
    if value is None or '=?' not in value:
        return value

    result: List[str] = []
    position = 0
    after_word = False
    for match in _ENCODED_WORD_RE.finditer(value):
        between = value[position:match.start()]
        decoded = _decode_word(match)
        if decoded is None:
            result.append(between + match.group())
            after_word = False
        else:
            # whitespace between two encoded words is not part of the text
            if not (after_word and between.strip(' \t') == ''):
                result.append(between)
            result.append(decoded)
            after_word = True
        position = match.end()
    result.append(value[position:])
    return ''.join(result)


_FOLD_RE = re.compile(r'\n[ \t]*')


def _unfold(value: str) -> str:
    """
    Replace each line break and the indentation after it with one space. A
    value can start on a continuation line (e.g. `Message-ID:` followed by
    ` <id>`), so remove the leading whitespace after unfolding. Trailing
    whitespace has no meaning either.
    """
    return _FOLD_RE.sub(' ', value).strip(' \t')


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for record in proc_data:
        for header in record['headers']:
            header['value'] = _unfold(header['value'])
        for key in ('subject', 'from', 'to', 'date', 'message_id'):
            if record[key] is not None:
                record[key] = _unfold(record[key])

        naive, utc = _envelope_epochs(record['envelope_date'])
        record['envelope_date_epoch'] = naive
        record['envelope_date_epoch_utc'] = utc
        record['date_epoch_utc'] = _header_epoch(record['date'])
        for key in ('subject', 'from', 'to'):
            decoded = _decode_header(record[key])
            record[key + '_decoded'] = None if decoded is None else decoded.strip(' \t')
    return proc_data


def parse(data: str, raw: bool = False, quiet: bool = False) -> List[Dict]:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)
    messages = _messages(jc.utils.splitlines(data, keepends=True))
    raw_output = [_parse_message(lines) for lines in messages]
    return raw_output if raw else _process(raw_output)
