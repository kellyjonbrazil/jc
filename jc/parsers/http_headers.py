r"""jc - JSON Convert HTTP headers parser

Converts HTTP request and response headers into a list of dictionaries.
Well-known headers are processed to allow multiple instances which are
aggregated into an array along with any comma-separated values. Integer,
float, and datetimes are converted where defined in the specifications.

https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers
https://datatracker.ietf.org/doc/html/rfc2616
https://datatracker.ietf.org/doc/html/rfc3229
https://datatracker.ietf.org/doc/html/rfc7089
https://datatracker.ietf.org/doc/html/rfc7231
https://datatracker.ietf.org/doc/html/rfc5789

If you are converting HTTP headers from `curl` verbose output, use the
`curl-head` parser which will strip the `>` and `<` characters and remove
non-header lines that begin with `*`.

Usage (cli):

    $ cat headers.txt | jc --http-headers

or

    $ wget -q -S -O /dev/null https://example.com 2>&1 | jc --http-headers

Usage (module):

    import jc
    result = jc.parse('http_headers', http_headers_output)

Schema:

    [
      {
        "_type":                                string,  # request or response
        "_request_method":                      string,
        "_request_uri":                         string,
        "_request_version":                     string,
        "_response_version":                    string,
        "_response_status":                     integer,
        "_response_reason":                     string/null,
        "<header>":                             string,  # [0]

        # well-known headers:

        "a-im": [
                                                string
        ],
        "accept": [
                                                string
        ],
        "accept-ch": [
                                                string
        ],
        "accept-charset": [
                                                string
        ],
        "accept-ch-lifetime":                   integer,
        "accept-encoding": [
                                                string
        ],
        "accept-language": [
                                                string
        ],
        "accept-patch": [
                                                string
        ],
        "accept-post": [
                                                string
        ],
        "accept-ranges": [
                                                string
        ],
        "access-control-allow-headers": [
                                                string
        ],
        "access-control-allow-methods": [
                                                string
        ],
        "access-control-expose-headers": [
                                                string
        ],
        "access-control-max-age":               integer,
        "access-control-request-headers": [
                                                string
        ],
        "age":                                  integer,
        "allow": [
                                                string
        ],
        "alt-svc": [
                                                string
        ],
        "cache-control": [
                                                string
        ],
        "clear-site-data": [
                                                string
        ],
        "connection": [
                                                string
        ],
        "content-encoding": [
                                                string
        ],
        "content-dpr":                          integer,
        "content-language": [
                                                string
        ],
        "content-length":                       integer,
        "content-security-policy": [
                                                string
        ],
        "content-security-policy-report-only": [
                                                string
        ],
        "cookie": [
                                                string
        ],
        "critical-ch": [
                                                string
        ],
        "date":                                 string,
        "date_epoch_utc":                       integer,
        "expect-ct": [
                                                string
        ],
        "expires":                              string,
        "expires_epoch_utc":                    integer,
        "device-memory":                        integer,
        "downlink":                             integer,
        "dpr":                                  integer,
        "forwarded": [
                                                string
        ],
        "if-match": [
                                                string
        ],
        "if-modified-since":                    string,
        "if-modified-since_epoch_utc":          integer,
        "if-none-match": [
                                                string
        ],
        "if-range":                             string,
        "if-range_epoch_utc":                   integer,
        "if-unmodified-since":                  string,
        "if-unmodified-since_epoch_utc":        integer,
        "im": [
                                                string
        ],
        "keep-alive": [
                                                string
        ],
        "large-allocation":                     integer,
        "last-modified":                        string,
        "last-modified_epoch_utc":              integer,
        "link": [
                                                string
        ],
        "max-forwards":                         integer,
        "memento-datetime":                     string,
        "memento-datetime_epoch_utc":           integer,
        "permissions-policy": [
                                                string
        ],
        "permissions-policy-report-only": [
                                                string
        ],
        "pragma": [
                                                string
        ],
        "proxy-authenticate": [
                                                string
        ],
        "reporting-endpoints": [
                                                string
        ],
        "retry-after":                          string,
        "retry-after_epoch_utc":                integer,
        "retry-after_seconds":                  integer,
        "rtt":                                  integer,
        "sec-ch-ua": [
                                                string
        ],
        "sec-ch-ua-full-version-list": [
                                                string
        ],
        "sec-websocket-protocol": [
                                                string
        ],
        "server": [
                                                string
        ],
        "server-timing": [
                                                string
        ],
        "set-cookie": [
                                                string
        ],
        "te": [
                                                string
        ],
        "timing-allow-origin": [
                                                string
        ],
        "trailer": [
                                                string
        ],
        "transfer-encoding": [
                                                string
        ],
        "upgrade": [
                                                string
        ],
        "upgrade-insecure-requests":            integer,
        "vary": [
                                                string
        ],
        "via": [
                                                string
        ],
        "warning": [
                                                string
        ],
        "www-authenticate": [
                                                string
        ],
        "x-cache-hits": [
                                                integer
        ],
        "x-content-duration":                   float,
        "x-forwarded-for": [
                                                string
        ]
      }
    ]

    [0] if repeated with different values, the last value is kept (the
        first for location and content-disposition) with a warning

Examples:

    $ cat headers.txt | jc --http-headers -p
    [
      {
        "_type": "request",
        "_request_method": "HEAD",
        "_request_uri": "/",
        "_request_version": "HTTP/1.1",
        "host": "example.com",
        "user-agent": "curl/8.1.2",
        "accept": [
          "*/*"
        ]
      },
      {
        "_type": "response",
        "_response_version": "HTTP/1.1",
        "_response_status": 200,
        "_response_reason": "OK",
        "accept-ranges": [
          "bytes"
        ],
        "age": 140203,
        "cache-control": [
          "max-age=604800"
        ],
        "content-type": "text/html; charset=UTF-8",
        "date": "Sun, 04 Feb 2024 02:25:07 GMT",
        "etag": "\"3147526947\"",
        "expires": "Sun, 11 Feb 2024 02:25:07 GMT",
        "last-modified": "Thu, 17 Oct 2019 07:18:26 GMT",
        "server": [
          "ECS (sac/252F)"
        ],
        "x-cache": "HIT",
        "content-length": 1256,
        "date_epoch_utc": 1707013507,
        "expires_epoch_utc": 1707618307,
        "last-modified_epoch_utc": 1571296706
      }
    ]

    $ cat headers.txt | jc --http-headers -p -r
    [
      {
        "_type": "request",
        "_request_method": "HEAD",
        "_request_uri": "/",
        "_request_version": "HTTP/1.1",
        "host": "example.com",
        "user-agent": "curl/8.1.2",
        "accept": [
          "*/*"
        ]
      },
      {
        "_type": "response",
        "_response_version": "HTTP/1.1",
        "_response_status": 200,
        "_response_reason": "OK",
        "accept-ranges": [
          "bytes"
        ],
        "age": "140203",
        "cache-control": [
          "max-age=604800"
        ],
        "content-type": "text/html; charset=UTF-8",
        "date": "Sun, 04 Feb 2024 02:25:07 GMT",
        "etag": "\"3147526947\"",
        "expires": "Sun, 11 Feb 2024 02:25:07 GMT",
        "last-modified": "Thu, 17 Oct 2019 07:18:26 GMT",
        "server": [
          "ECS (sac/252F)"
        ],
        "x-cache": "HIT",
        "content-length": "1256"
      }
    ]
"""
import re
from typing import List, Dict, Tuple, Optional
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = 'HTTP headers parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'file']


__version__ = info.version

# a request line is recognized by its form: a method (any token, e.g.
# PROPFIND), a target that doesn't start with a colon, and the HTTP version
REQUEST_LINE_RE = re.compile(
    r"([!#$%&'*+.^_`|~0-9A-Za-z-]+)[ \t]+([^ \t:].*)[ \t]([Hh][Tt][Tt][Pp]/[0-9]+(?:\.[0-9]+)?)[ \t]*$"
)

INT_HEADERS = {
    'accept-ch-lifetime',
    'access-control-max-age',
    'age',
    'content-dpr',
    'content-length',
    'device-memory',
    'downlink',
    'dpr',
    'large-allocation',
    'max-forwards',
    'rtt',
    'upgrade-insecure-requests'
}

# integer headers whose value can have a fraction (e.g. `DPR: 1.5`)
DECIMAL_INT_HEADERS = {
    'content-dpr',
    'device-memory',
    'downlink',
    'dpr'
}

# an integer header converts only when the whole value is a number
INT_RE = re.compile(r'[0-9]+')
DECIMAL_RE = re.compile(r'[0-9]+(?:\.[0-9]+)?')

FLOAT_HEADERS = {
    'x-content-duration'
}

DT_HEADERS = {
    'date',
    'expires',
    'if-modified-since',
    'if-unmodified-since',
    'last-modified',
    'memento-datetime'
}

# a date or a number of seconds
DT_OR_INT_HEADERS = {
    'retry-after'
}

DT_OR_STR_HEADERS = {
    'if-range'
}

MULTI_HEADERS = {
    'content-security-policy',
    'content-security-policy-report-only',
    'cookie',
    'set-cookie'
}

SPLIT_AND_MULTI_HEADERS = {
    'a-im',
    'accept',
    'accept-ch',
    'accept-charset',
    'accept-encoding',
    'accept-language',
    'accept-patch',
    'accept-post',
    'accept-ranges',
    'access-control-allow-headers',
    'access-control-allow-methods',
    'access-control-expose-headers',
    'access-control-request-headers',
    'allow',
    'alt-svc',
    'cache-control',
    'clear-site-data',
    'connection',
    'content-encoding',
    'content-language',
    'critical-ch',
    'expect-ct',
    'forwarded',
    'if-match',
    'if-none-match',
    'im',
    'keep-alive',
    'link',
    'permissions-policy',
    'permissions-policy-report-only',
    'pragma',
    'proxy-authenticate',
    'reporting-endpoints',
    'sec-ch-ua',
    'sec-ch-ua-full-version-list',
    'sec-websocket-protocol',
    'server',
    'server-timing',
    'te',
    'timing-allow-origin',
    'trailer',
    'transfer-encoding',
    'upgrade',
    'vary',
    'via',
    'warning',
    'www-authenticate',
    'x-cache-hits',
    'x-forwarded-for'
}

# list headers of entity-tags, where a backslash does not escape the next
# character
ENTITY_TAG_HEADERS = {
    'if-match',
    'if-none-match'
}

# list headers with comments in parentheses and no quoted strings, split at
# every comma
COMMENT_HEADERS = {
    'server',
    'via'
}

# single-value headers where clients use the first of several lines
FIRST_VALUE_HEADERS = {
    'content-disposition',
    'location'
}

# keys generated by the parser (start line fields and computed timestamps)
GENERATED_KEYS = {
    '_type',
    '_request_method',
    '_request_uri',
    '_request_version',
    '_response_version',
    '_response_status',
    '_response_reason'
}

for _name in DT_HEADERS | DT_OR_INT_HEADERS | DT_OR_STR_HEADERS:
    GENERATED_KEYS.add(_name + '_epoch_utc')

for _name in DT_OR_INT_HEADERS:
    GENERATED_KEYS.add(_name + '_seconds')


def _convert_to_int(value: str, decimal: bool = False) -> Optional[int]:
    """Convert the whole value to an integer, or None if it isn't a number"""
    pattern = DECIMAL_RE if decimal else INT_RE
    if pattern.fullmatch(value):
        return jc.utils.convert_to_int(value)
    return None


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for item in proc_data:

        for key in item.copy():
            if key in INT_HEADERS:
                item[key] = _convert_to_int(item[key], decimal=key in DECIMAL_INT_HEADERS)

            if key in FLOAT_HEADERS:
                item[key] = jc.utils.convert_to_float(item[key])

            if key in DT_HEADERS or key in DT_OR_STR_HEADERS:
                timestamp = jc.utils.timestamp(item[key], format_hint=(3500,)).utc
                if timestamp is not None:
                    item[key + '_epoch_utc'] = timestamp

            if key in DT_OR_INT_HEADERS:
                timestamp = jc.utils.timestamp(item[key], format_hint=(3500,)).utc
                if timestamp is not None:
                    item[key + '_epoch_utc'] = timestamp
                # the header text stays a string. A number of seconds goes
                # in its own field
                if INT_RE.fullmatch(item[key]):
                    item[key + '_seconds'] = int(item[key])

        # special handling
        if 'x-cache-hits' in item:
            item['x-cache-hits'] = [_convert_to_int(val) for val in item['x-cache-hits']]

    return proc_data


def _split_list(value: str, header_name: str) -> List[str]:
    """
    Split a list header value at the commas that separate its members. A
    comma inside a quoted string is part of the member, and so is a comma
    inside the <URI> of a `link` header. `server` and `via` are split at
    every comma. A value with a quoted string or URI that is not closed is
    split at every comma.
    """
    if header_name in COMMENT_HEADERS:
        return [x.strip() for x in value.split(',')]

    quoted_pairs = header_name not in ENTITY_TAG_HEADERS
    uri_references = header_name == 'link'
    value_list = []
    start = 0
    pos = 0
    closer = ''  # the closing character while inside "..." or <...>

    while pos < len(value):
        char = value[pos]
        if closer:
            if char == closer:
                closer = ''
            elif char == '\\' and closer == '"' and quoted_pairs:
                pos += 1
        elif char == '"':
            closer = '"'
        elif char == '<' and uri_references:
            closer = '>'
        elif char == ',':
            value_list.append(value[start:pos].strip())
            start = pos + 1
        pos += 1

    if closer:
        return [x.strip() for x in value.split(',')]

    value_list.append(value[start:].strip())
    return value_list


def _shared_indent(lines: List[str]) -> str:
    """
    Return the spaces and tabs that start every line with text (an empty
    string if one of them has no indent)
    """
    indent: Optional[str] = None
    for line in lines:
        if not line.strip(' \t'):
            continue

        line_indent = line[:len(line) - len(line.lstrip(' \t'))]
        if not line_indent:
            return ''

        if indent is None:
            indent = line_indent
            continue

        i = 0
        while i < len(indent) and i < len(line_indent) and indent[i] == line_indent[i]:
            i += 1
        indent = indent[:i]
        if not indent:
            return ''

    return indent or ''


def _split_header(line: str) -> Tuple[str, str]:
    """Split a header line at the first ':' into a lower-case name and value"""
    key, value = line.split(':', maxsplit=1)
    return jc.utils.ascii_lower(key), value.strip()


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[JSONDictType]:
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

    raw_output: List[Dict] = []
    output_object: Dict = {}

    if jc.utils.has_data(data):

        lines = jc.utils.splitlines(data)

        # `wget -S` indents every line it prints. Remove the indent that all
        # lines with text share, so its lines are not read as continuation
        # lines. A start line is never indented, so other output has no
        # shared indent. Lines of spaces or tabs are kept as they are.
        indent = _shared_indent(lines)
        if indent:
            lines = [line[len(indent):] if line.strip(' \t') else line for line in lines]

        # unfold continuation lines: a line that begins with a space or tab
        # continues the line before it (obs-fold). The parts are joined once
        # with a single space
        unfolded: List[List[str]] = []

        for line in lines:
            if line[:1] in (' ', '\t') and unfolded and unfolded[-1]:
                part = line.strip(' \t')
                if part:
                    unfolded[-1].append(part)
                continue

            unfolded.append([line] if line else [])

        # a message starts on the first line and after each empty line
        message_start = True

        for line_parts in unfolded:

            line = ' '.join(line_parts)

            # Skip blank lines. Only an empty line ends a message: a line of
            # spaces or tabs can be part of a header block
            if not line.strip():
                if not line:
                    message_start = True
                continue

            # a start line is the first line of a message. A later line is
            # only a start line if it can't be a header (no colon): `curl -v`
            # prints no empty line after an interim (1xx) response
            can_be_start_line = message_start or ':' not in line
            message_start = False

            first_word = line.split(maxsplit=1)[0]

            # a start line never has a colon in its first word (the method or
            # the HTTP version), so such a line is always a header
            if can_be_start_line and ':' not in first_word:
                first_word = jc.utils.ascii_lower(first_word)

                request_line = REQUEST_LINE_RE.match(line)
                if request_line:
                    if output_object:
                        raw_output.append(output_object)

                    output_object = {}
                    output_object['_type'] = 'request'
                    output_object['_request_method'] = request_line.group(1)
                    output_object['_request_uri'] = request_line.group(2).rstrip(' \t')
                    output_object['_request_version'] = request_line.group(3)
                    continue

                if first_word.startswith('http/'):
                    if output_object:
                        raw_output.append(output_object)

                    # the reason phrase is optional (e.g. `HTTP/2 200`)
                    version, status, *reason = line.split(maxsplit=2)
                    output_object = {}
                    output_object['_type'] = 'response'
                    output_object['_response_version'] = version
                    output_object['_response_status'] = int(status)
                    output_object['_response_reason'] = reason[0] if reason else None
                    continue

            # headers: the name ends at the first ':'
            key, value = _split_header(line)
            header_name = key.strip()

            if header_name in SPLIT_AND_MULTI_HEADERS:
                value_list = _split_list(value, header_name)
                if key in output_object:
                    output_object[key].extend(value_list)
                else:
                    output_object[key] = []
                    output_object[key].extend(value_list)
                continue

            if header_name in MULTI_HEADERS:
                if key in output_object:
                    output_object[key].append(value)
                else:
                    output_object[key] = []
                    output_object[key].append(value)
                continue

            # All other headers
            if key in GENERATED_KEYS:
                if not quiet:
                    jc.utils.warning_message([f'Ignoring header with reserved name: {key}'])
                continue

            # a repeated header keeps one value: the first where clients use
            # the first (e.g. the Location curl follows), otherwise the last
            if key in output_object and output_object[key] != value:
                keep_first = header_name in FIRST_VALUE_HEADERS
                if not quiet:
                    kept = 'first' if keep_first else 'last'
                    jc.utils.warning_message([f'Repeated header, only the {kept} value is kept: {key}'])
                if keep_first:
                    continue

            output_object[key] = value

    if output_object:
        raw_output.append(output_object)

    return raw_output if raw else _process(raw_output)
