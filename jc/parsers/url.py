r"""jc - JSON Convert URL string parser

Normalized, Encoded, and Decoded versions of the original URL and URL parts
are included in the output. Encoding and Decoding is best effort.

> Note: The Encoded fields keep characters that are already percent-encoded
> (`%XX`), so they work for raw, partly encoded and encoded URLs. Do not use
> the Decoded fields for a URL that has already been Decoded.

This parser will work with naked and wrapped URL strings:

- `/path`
- `scheme://host/path`
- `URL:scheme://host/path`
- `<scheme://host/path>`
- `<URL:scheme://host/path>`

Usage (cli):

    $ echo "http://example.com/test/path?q1=foo&q2=bar#frag" | jc --url

Usage (module):

    import jc
    result = jc.parse('url', url_string)

Schema:

    {
      "url":                       string,
      "scheme":                    string or null,
      "netloc":                    string or null,
      "path":                      string or null,
      "parent":                    string or null,
      "filename":                  string or null,
      "stem":                      string or null,
      "extension":                 string or null,
      "path_list": [               array or null
                                   string
      ],
      "query":                     string or null,
      "query_obj": {               object or null
        <query-key>: [             array or null
          <query-value>            string            # [0]
        ]
      },
      "fragment":                  string or null,
      "username":                  string or null,
      "password":                  string or null,
      "hostname":                  string or null,
      "port":                      integer or null,  # [1]
      "encoded": {
        "url":                     string,
        "scheme":                  string or null,
        "netloc":                  string or null,
        "path":                    string or null,
        "parent":                  string or null,
        "filename":                string or null,
        "stem":                    string or null,
        "extension":               string or null,
        "path_list": [             array or null
                                   string
        ],
        "query":                   string or null,
        "fragment":                string or null,
        "username":                string or null,
        "password":                string or null,
        "hostname":                string or null,
        "port":                    integer or null,  # [1]
      },
      "decoded": {
        "url":                     string,
        "scheme":                  string or null,
        "netloc":                  string or null,
        "path":                    string or null,
        "parent":                  string or null,  # [2]
        "filename":                string or null,  # [2]
        "stem":                    string or null,
        "extension":               string or null,
        "path_list": [             array or null
                                   string
        ],
        "query":                   string or null,
        "fragment":                string or null,
        "username":                string or null,
        "password":                string or null,
        "hostname":                string or null,
        "port":                    integer or null,  # [1]
      }
    }

    [0] Duplicate query-keys will have their values consolidated into the
        array of query-values. A query-key with no value (`key` or `key=`)
        has an empty string as its query-value

    [1] Invalid port values will be converted to null/None and a warning
        message will be printed to `STDERR` if quiet=False

    [2] The parent and filename of the path as written, decoded. An encoded
        `/` (%2F) belongs to its path segment, so decoded values can contain
        `/` that is not a separator. Only path_list keeps the segments apart

Examples:

    $ echo "http://example.com/test/path?q1=foo&q1=bar&q2=baz#frag" \\
           | jc --url -p
    {
      "url": "http://example.com/test/path?q1=foo&q1=bar&q2=baz#frag",
      "scheme": "http",
      "netloc": "example.com",
      "path": "/test/path",
      "parent": "/test",
      "filename": "path",
      "stem": "path",
      "extension": null,
      "path_list": [
        "test",
        "path"
      ],
      "query": "q1=foo&q1=bar&q2=baz",
      "query_obj": {
        "q1": [
          "foo",
          "bar"
        ],
        "q2": [
          "baz"
        ]
      },
      "fragment": "frag",
      "username": null,
      "password": null,
      "hostname": "example.com",
      "port": null,
      "encoded": {
        "url": "http://example.com/test/path?q1=foo&q1=bar&q2=baz#frag",
        "scheme": "http",
        "netloc": "example.com",
        "path": "/test/path",
        "parent": "/test",
        "filename": "path",
        "stem": "path",
        "extension": null,
        "path_list": [
          "test",
          "path"
        ],
        "query": "q1=foo&q1=bar&q2=baz",
        "fragment": "frag",
        "username": null,
        "password": null,
        "hostname": "example.com",
        "port": null
      },
      "decoded": {
        "url": "http://example.com/test/path?q1=foo&q1=bar&q2=baz#frag",
        "scheme": "http",
        "netloc": "example.com",
        "path": "/test/path",
        "parent": "/test",
        "filename": "path",
        "stem": "path",
        "extension": null,
        "path_list": [
          "test",
          "path"
        ],
        "query": "q1=foo&q1=bar&q2=baz",
        "fragment": "frag",
        "username": null,
        "password": null,
        "hostname": "example.com",
        "port": null
      }
    }

    $ echo "ftp://localhost/filepath" | jc --url -p
    {
      "url": "ftp://localhost/filepath",
      "scheme": "ftp",
      "netloc": "localhost",
      "path": "/filepath",
      "parent": "/",
      "filename": "filepath",
      "stem": "filepath",
      "extension": null,
      "path_list": [
        "filepath"
      ],
      "query": null,
      "query_obj": null,
      "fragment": null,
      "username": null,
      "password": null,
      "hostname": "localhost",
      "port": null,
      "encoded": {
        "url": "ftp://localhost/filepath",
        "scheme": "ftp",
        "netloc": "localhost",
        "path": "/filepath",
        "parent": "/",
        "filename": "filepath",
        "stem": "filepath",
        "extension": null,
        "path_list": [
          "filepath"
        ],
        "query": null,
        "fragment": null,
        "username": null,
        "password": null,
        "hostname": "localhost",
        "port": null
      },
      "decoded": {
        "url": "ftp://localhost/filepath",
        "scheme": "ftp",
        "netloc": "localhost",
        "path": "/filepath",
        "parent": "/",
        "filename": "filepath",
        "stem": "filepath",
        "extension": null,
        "path_list": [
          "filepath"
        ],
        "query": null,
        "fragment": null,
        "username": null,
        "password": null,
        "hostname": "localhost",
        "port": null
      }
    }
"""
import pathlib
import re
from urllib.parse import (
    urlsplit, unwrap, parse_qs, urlunsplit, quote, quote_plus, unquote, unquote_plus
)
from typing import Dict, Tuple
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = 'URL string parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'string', 'slurpable']


__version__ = info.version


def _urlunsplit(parts) -> str:
    """
    Join the split URL parts like `urlunsplit()`, but keep an empty netloc in
    front of a path that starts with `//`.

    Depending on the python version, `urlunsplit()` drops it and the first
    path segment is then read as the netloc when the URL is split again.
    """
    scheme, netloc, path, query, fragment = parts

    if netloc or path[:2] != '//':
        return urlunsplit(parts)

    url = '//' + path

    if scheme:
        url = scheme + ':' + url

    if query:
        url = url + '?' + query

    if fragment:
        url = url + '#' + fragment

    return url


# an existing percent-encoded character
_ESCAPE = re.compile(r'%[0-9A-Fa-f]{2}')


def _quote_keep_escapes(text: str, safe: str, plus: bool = False) -> str:
    """
    Percent-encode text like quote() (or quote_plus()), but keep existing
    percent-encoded characters (`%XX`) as they are, so a URL that is already
    partly or fully encoded is not encoded twice. A `%` that does not start
    a valid escape is encoded as `%25`.
    """
    quote_func = quote_plus if plus else quote
    out = []
    pos = 0
    for match in _ESCAPE.finditer(text):
        out.append(quote_func(text[pos:match.start()], safe=safe))
        out.append(match.group())
        pos = match.end()

    out.append(quote_func(text[pos:], safe=safe))
    return ''.join(out)


def _stem_extension(filename: str) -> Tuple[str, str]:
    """
    Return the stem and extension of a file name, as pathlib's stem and
    suffix do for a name without `/`. A decoded name can contain `/` (%2F):
    the extension never does.
    """
    i = filename.rfind('.')
    if 0 < i < len(filename) - 1 and '/' not in filename[i:]:
        return filename[:i], filename[i + 1:]

    return filename, ''


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    return proc_data


def _urlsplit(url: str):
    """
    urlsplit() wrapper. Python 3.16+ urlsplit() raises ValueError when
    the port in the netloc is not a valid integer. Retry with the port
    removed and restore the original netloc so the invalid port is
    still reported (as null) in the output.
    """
    try:
        return urlsplit(url)
    except ValueError:
        m = re.match(r'\s*(?:[a-zA-Z][a-zA-Z0-9+.-]*:)?//([^/?#]*)', url)
        if m is None:
            raise
        netloc = m.group(1)
        host, sep, _ = netloc.rpartition(':')
        if not sep or not host:
            raise
        return urlsplit(url.replace(netloc, host, 1))._replace(netloc=netloc)


def _port_text(netloc: str) -> str:
    """
    Return the port text of a netloc, the same part urlsplit() reads the
    port from. Returns an empty string if there is no port.
    """
    hostinfo = netloc.rpartition('@')[2]
    _, have_open_br, bracketed = hostinfo.partition('[')
    if have_open_br:
        _, _, port = bracketed.partition(']')
        _, _, port = port.partition(':')
    else:
        _, _, port = hostinfo.partition(':')
    return port


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> Dict:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        Dictionary. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: Dict = {}

    # Best-effort to find safe characters in each URL part. Python
    # urllib.parse.quote will always treat the following as safe: `_.-~`
    # https://docs.python.org/3/library/urllib.parse.html#urllib.parse.quote
    #
    # Below are additional safe chars per URL part:

    # https://datatracker.ietf.org/doc/html/rfc3986#section-3.1 (scheme)
    SCHEME_SAFE = '+'

    # https://datatracker.ietf.org/doc/html/rfc3986#section-3.2 (netloc)
    NETLOC_SAFE = '+@:[]'

    # https://datatracker.ietf.org/doc/html/rfc3986#section-3.3 (path)
    PATH_SAFE = '+/@:;,='

    # https://datatracker.ietf.org/doc/html/rfc3986#section-3.4 (query)
    QUERY_SAFE = '+/@:;,=&?'

    # https://datatracker.ietf.org/doc/html/rfc3986#section-3.5 (fragment)
    FRAGMENT_SAFE = '+/@:;,=&?'

    if jc.utils.has_data(data):
        parts = _urlsplit(unwrap(data))
        normalized = _urlsplit(_urlunsplit(parts))

        # Encode or decode each component of the already split URL. The
        # results are used as they are and are not joined and split again,
        # because a decoded component can contain a delimiter (`/`, `?`, `#`,
        # `@`, `[`) that would then move text into a different component.
        quoted_parts = normalized._replace(scheme=_quote_keep_escapes(normalized.scheme, SCHEME_SAFE),
                                           netloc=_quote_keep_escapes(normalized.netloc, NETLOC_SAFE),
                                           path=_quote_keep_escapes(normalized.path, PATH_SAFE),
                                           query=_quote_keep_escapes(normalized.query, QUERY_SAFE, plus=True),
                                           fragment=_quote_keep_escapes(normalized.fragment, FRAGMENT_SAFE))
        unquoted_parts = normalized._replace(scheme=unquote(normalized.scheme),
                                             netloc=unquote(normalized.netloc),
                                             path=unquote(normalized.path),
                                             query=unquote_plus(normalized.query),
                                             fragment=unquote(normalized.fragment))
        quoted = _urlunsplit(quoted_parts)
        unquoted = _urlunsplit(unquoted_parts)

        my_path = None
        encoded_path = None
        decoded_path = None
        parent = None
        encoded_parent = None
        decoded_parent = None
        filename = None
        encoded_filename = None
        decoded_filename = None
        stem = None
        encoded_stem = None
        decoded_stem = None
        extension = None
        encoded_extension = None
        decoded_extension = None
        path_list = None
        encoded_path_list = None
        decoded_path_list = None
        query_obj = None
        encoded_username = None
        decoded_username = None
        encoded_password = None
        decoded_password = None
        encoded_hostname = None
        decoded_hostname = None
        normalized_port = None
        encoded_port = None
        decoded_port = None

        if normalized.path:
            # normalize the path by removing any duplicate `/` chars
            my_path = re.sub(r'/+', '/', normalized.path)
            encoded_path = re.sub(r'/+', '/', quoted_parts.path)
            decoded_path = re.sub(r'/+', '/', unquoted_parts.path)

            # get parent, file, stem, and extension info from path
            parent = str(pathlib.PurePosixPath(my_path).parent)
            encoded_parent = str(pathlib.PurePosixPath(encoded_path).parent)

            filename = str(pathlib.PurePosixPath(my_path).name)
            encoded_filename = str(pathlib.PurePosixPath(encoded_path).name)

            stem = str(pathlib.PurePosixPath(my_path).stem)
            encoded_stem = str(pathlib.PurePosixPath(encoded_path).stem)

            extension = str(pathlib.PurePosixPath(my_path).suffix)[1:]
            encoded_extension = str(pathlib.PurePosixPath(encoded_path).suffix)[1:]

            # the decoded parent and filename are the decoded parent and
            # filename of the path as written, so a decoded `/` (%2F) stays
            # part of the filename and is not a separator
            decoded_parent = unquote(parent)
            decoded_filename = unquote(filename)
            decoded_stem, decoded_extension = _stem_extension(decoded_filename)

            # remove the leading '/', if there is one, and split
            path_list = my_path.lstrip('/').split('/')
            encoded_path_list = encoded_path.lstrip('/').split('/')

            if path_list[-1] == '':
                path_list.pop()

            if encoded_path_list[-1] == '':
                encoded_path_list.pop()

            # decode each segment of the split path, so a decoded `/` (%2F)
            # stays part of its segment and is not a separator
            decoded_path_list = [unquote(x) for x in path_list]

        if normalized.query:
            # keep parameters with no value (`key` or `key=`) as ''
            query_obj = parse_qs(normalized.query, keep_blank_values=True)

        if normalized.username:
            encoded_username = _quote_keep_escapes(normalized.username, NETLOC_SAFE)
            decoded_username = unquote(normalized.username)

        if normalized.password:
            encoded_password = _quote_keep_escapes(normalized.password, NETLOC_SAFE)
            decoded_password = unquote(normalized.password)

        if normalized.hostname:
            encoded_hostname = _quote_keep_escapes(normalized.hostname, NETLOC_SAFE)
            decoded_hostname = unquote(normalized.hostname)

        # handle port differently since an encoded port can cause a ValueError if it's not an integer
        try:
            if normalized.port:
                normalized_port = normalized.port
                encoded_port = int(quote(str(normalized.port), safe=NETLOC_SAFE))
                decoded_port = int(unquote(str(normalized.port)))

        except ValueError:
            # The port may be percent-encoded: decode the port text taken
            # from the original netloc, otherwise set to None if it can't be
            # converted. The decoded netloc is not split again, since a
            # decoded `@` or `:` would move a different part of it into the
            # port.
            try:
                port_text = unquote(_port_text(normalized.netloc))
                if port_text:
                    if not re.fullmatch(r'[0-9]+', port_text) or int(port_text) > 65535:
                        raise ValueError('invalid port')

                    normalized_port = int(port_text)
                    encoded_port = normalized_port
                    decoded_port = normalized_port

            except ValueError:
                if not quiet:
                  jc.utils.warning_message(['Unable to convert invalid port value. Setting to null.'])

                normalized_port = None
                encoded_port = None
                decoded_port = None

        raw_output = {
            'url': _urlunsplit(normalized) or None,
            'scheme': normalized.scheme or None,
            'netloc': normalized.netloc or None,
            'path': my_path or None,
            'parent': parent or None,
            'filename': filename or None,
            'stem': stem or None,
            'extension': extension or None,
            'path_list': path_list or None,
            'query': normalized.query or None,
            'query_obj': query_obj or None,
            'fragment': normalized.fragment or None,
            'username': normalized.username or None,
            'password': normalized.password or None,
            'hostname': normalized.hostname or None,
            'port': normalized_port or None,
            'encoded': {
                'url': quoted or None,
                'scheme': quoted_parts.scheme or None,
                'netloc': quoted_parts.netloc or None,
                'path': encoded_path or None,
                'parent': encoded_parent or None,
                'filename': encoded_filename or None,
                'stem': encoded_stem or None,
                'extension': encoded_extension or None,
                'path_list': encoded_path_list or None,
                'query': quoted_parts.query or None,
                'fragment': quoted_parts.fragment or None,
                'username': encoded_username or None,
                'password': encoded_password or None,
                'hostname': encoded_hostname or None,
                'port': encoded_port or None,
            },
            'decoded': {
                'url': unquoted or None,
                'scheme': unquoted_parts.scheme or None,
                'netloc': unquoted_parts.netloc or None,
                'path': decoded_path or None,
                'parent': decoded_parent or None,
                'filename': decoded_filename or None,
                'stem': decoded_stem or None,
                'extension': decoded_extension or None,
                'path_list': decoded_path_list or None,
                'query': unquoted_parts.query or None,
                'fragment': unquoted_parts.fragment or None,
                'username': decoded_username or None,
                'password': decoded_password or None,
                'hostname': decoded_hostname or None,
                'port': decoded_port or None,
            }
        }

    return raw_output if raw else _process(raw_output)
