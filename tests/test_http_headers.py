import unittest
import os
import sys
import io
import json
import contextlib
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc.parsers.http_headers

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--reserved-names.out'), 'r', encoding='utf-8') as f:
        reserved_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--reserved-names.json'), 'r', encoding='utf-8') as f:
        reserved_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--header-names.out'), 'r', encoding='utf-8') as f:
        header_names_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--header-names.json'), 'r', encoding='utf-8') as f:
        header_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--non-ascii-names.out'), 'r', encoding='utf-8') as f:
        non_ascii_names_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--non-ascii-names.json'), 'r', encoding='utf-8') as f:
        non_ascii_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--start-line-in-headers.out'), 'r', encoding='utf-8') as f:
        start_line_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--start-line-in-headers.json'), 'r', encoding='utf-8') as f:
        start_line_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--other-methods.out'), 'r', encoding='utf-8') as f:
        other_methods_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--other-methods.json'), 'r', encoding='utf-8') as f:
        other_methods_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--folded-header.out'), 'r', encoding='utf-8') as f:
        folded_header_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--folded-header.json'), 'r', encoding='utf-8') as f:
        folded_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--repeated-header.out'), 'r', encoding='utf-8') as f:
        repeated_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--repeated-header.json'), 'r', encoding='utf-8') as f:
        repeated_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--quoted-commas.out'), 'r', encoding='utf-8') as f:
        quoted_commas_in = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--quoted-commas.json'), 'r', encoding='utf-8') as f:
        quoted_commas_json = json.loads(f.read())

    def test_http_headers_epoch_zero(self):
        data = (
            'HTTP/1.0 200 OK\n'
            'Expires: Thu, 01 Jan 1970 00:00:00 GMT\n'
            'Last-Modified: Thu, 01 Jan 1970 00:00:00 GMT\n'
        )
        result = jc.parsers.http_headers.parse(data, quiet=True)[0]
        self.assertEqual(result['expires_epoch_utc'], 0)
        self.assertEqual(result['last-modified_epoch_utc'], 0)

    def test_http_headers_invalid_date(self):
        data = (
            'HTTP/1.0 200 OK\n'
            'Expires: 0\n'
            'Last-Modified: not a date\n'
        )
        result = jc.parsers.http_headers.parse(data, quiet=True)[0]
        self.assertEqual(result['expires'], '0')
        self.assertNotIn('expires_epoch_utc', result)
        self.assertNotIn('last-modified_epoch_utc', result)

    def test_http_headers_nodata(self):
        """
        Test 'http_headers' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_http_headers_all_fixtures(self):
        """
        Test 'http_headers' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_http_headers_whitespace_only_line(self):
        """
        Test 'http_headers' with a whitespace-only line
        """
        data = 'GET / HTTP/1.1\nHost: example.com\n \nAccept: */*\n'
        expected = [{
            '_type': 'request',
            '_request_method': 'GET',
            '_request_uri': '/',
            '_request_version': 'HTTP/1.1',
            'host': 'example.com',
            'accept': ['*/*'],
        }]
        self.assertEqual(jc.parsers.http_headers.parse(data, quiet=True), expected)

    def test_http_headers_whitespace_only_line_in_response(self):
        """
        Test 'http_headers' with a whitespace-only line in a response
        """
        data = 'HTTP/1.1 200 OK\nContent-Type: text/html\n\t \nServer: nginx\n'
        expected = [{
            '_type': 'response',
            '_response_version': 'HTTP/1.1',
            '_response_status': 200,
            '_response_reason': 'OK',
            'content-type': 'text/html',
            'server': ['nginx'],
        }]
        self.assertEqual(jc.parsers.http_headers.parse(data, quiet=True), expected)


    def test_http_headers_line_separator(self):
        """
        Test 'http_headers' with a line-break character other than LF inside a field
        """
        data = 'HTTP/1.1 200 OK\r\nContent-Disposition: attachment; filename="a"\u2028HTTP/1.1 302 Found\u2028Location: https://example.com/\r\nContent-Length: 0\r\n\r\n'
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['_response_status'], 200)
        self.assertEqual(result[0]['content-disposition'], 'attachment; filename="a"\u2028HTTP/1.1 302 Found\u2028Location: https://example.com/')

    def test_http_headers_reserved_names_warning(self):
        """
        Test 'http_headers' ignores headers named like generated keys and warns
        """
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            result = jc.parsers.http_headers.parse(self.reserved_in)
        self.assertEqual(result, self.reserved_json)
        self.assertIn('_response_status', err.getvalue())
        self.assertIn('date_epoch_utc', err.getvalue())

    def test_http_headers_reserved_names_quiet(self):
        """
        Test 'http_headers' ignores headers named like generated keys silently when quiet
        """
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            result = jc.parsers.http_headers.parse(self.reserved_in, quiet=True)
        self.assertEqual(result, self.reserved_json)
        self.assertEqual(err.getvalue(), '')

    def test_http_headers_reserved_names_raw(self):
        """
        Test 'http_headers' keeps generated keys intact in raw output
        """
        result = jc.parsers.http_headers.parse(self.reserved_in, raw=True, quiet=True)
        self.assertEqual(result[0]['_response_status'], 451)
        self.assertNotIn('date_epoch_utc', result[0])

    def test_http_headers_header_names(self):
        """
        Test 'http_headers' with headers named like a method or HTTP version and headers with no space after the colon
        """
        self.assertEqual(jc.parsers.http_headers.parse(self.header_names_in, quiet=True), self.header_names_json)

    def test_http_headers_response_reason(self):
        """
        Test 'http_headers' returns the reason phrase as a string, and null when there is none
        """
        data = 'HTTP/1.1 404 Not Found\r\nserver: nginx\r\n\r\nHTTP/2 200\r\nserver: nginx\r\n'
        for raw in (False, True):
            result = jc.parsers.http_headers.parse(data, raw=raw, quiet=True)
            self.assertEqual(['Not Found', None], [x['_response_reason'] for x in result])
            self.assertEqual(['nginx', 'nginx'], [x['server'][0] for x in result])

    def test_http_headers_non_ascii_names(self):
        """
        Test 'http_headers' lower-cases ASCII letters only, so a header name with U+212A (Kelvin sign) is not another name
        """
        result = jc.parsers.http_headers.parse(self.non_ascii_names_in, quiet=True)
        self.assertEqual(result, self.non_ascii_names_json)
        self.assertEqual(result[0]['set-cookie'], ['theme=dark'])
        self.assertEqual(result[0]['set-coo\u212aie'], 'session=second')
        self.assertEqual(result[0]['x-auth-token'], 'real')

    def test_http_headers_non_ascii_names_request(self):
        """
        Test 'http_headers' does not report a request header name with U+212A (Kelvin sign) as `cookie`
        """
        data = 'GET / HTTP/1.1\r\nHost: example.com\r\nCookie: a=1\r\nCoo\u212aie: b=2\r\n\r\n'
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual(result[0]['cookie'], ['a=1'])
        self.assertEqual(result[0]['coo\u212aie'], 'b=2')

    def test_http_headers_start_line_in_headers(self):
        """
        Test 'http_headers' with headers that look like a start line inside a message
        """
        result = jc.parsers.http_headers.parse(self.start_line_in, quiet=True)
        self.assertEqual(result, self.start_line_json)
        self.assertEqual([x['_response_status'] for x in result], [200, 200])
        self.assertEqual(result[0]['http/1.1 301 moved'], 'Permanently')
        self.assertEqual(result[0]['get http'], '//internal.example/admin HTTP/1.1')
        self.assertEqual(result[0]['location'], 'https://example.com/')

        # a whitespace-only line does not end the message
        data = self.start_line_in.replace('HTTP/1.1 301', ' \nHTTP/1.1 301')
        self.assertEqual(jc.parsers.http_headers.parse(data, quiet=True), self.start_line_json)

    def test_http_headers_no_empty_line_between_messages(self):
        """
        Test 'http_headers' with start lines without a colon that do not follow an empty line
        """
        data = 'GET / HTTP/1.1\nHost: example.com\nHTTP/1.1 103 Early Hints\nLink: </a.css>; rel=preload\nHTTP/1.1 200 OK\nServer: nginx\n'
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual([x['_type'] for x in result], ['request', 'response', 'response'])
        self.assertEqual([x.get('_response_status') for x in result], [None, 103, 200])
        self.assertEqual(result[1]['link'], ['</a.css>; rel=preload'])
        self.assertEqual(result[2]['server'], ['nginx'])

    def test_http_headers_other_methods(self):
        """
        Test 'http_headers' starts a new request for methods outside of RFC 9110 (e.g. PROPFIND)
        """
        result = jc.parsers.http_headers.parse(self.other_methods_in, quiet=True)
        self.assertEqual(result, self.other_methods_json)
        self.assertEqual([x['_request_method'] for x in result[:4]], ['GET', 'PROPFIND', 'PURGE', 'M-SEARCH'])
        self.assertEqual([x['_request_uri'] for x in result[:4]], ['/account', '/files:1', 'http://cache.example/a', '*'])
        self.assertEqual([x['host'] for x in result[:2]], ['shop.example', 'dav.example'])
        self.assertEqual([x['cookie'] for x in result[:2]], [['session=a'], ['session=b']])
        self.assertNotIn('depth', result[0])
        self.assertEqual(result[4]['x-original-request'], 'REPORT /b:c HTTP/1.1')

    def test_http_headers_other_methods_position(self):
        """
        Test 'http_headers' only takes a request line with a colon as a request line at the start of a message
        """
        data = (
            'REPORT /a b:c HTTP/1.1\r\nHost: a\r\n\r\n'
            'lock\t/d:e\thttp/2 \r\nHost: b\r\n \r\n'
            'HTTP/1.1 200 OK\r\nX-Note :f HTTP/1.1\r\nX-Via: PROPFIND /g HTTP/1.1\r\nX-Path /h:i HTTP/1.1\r\n'
        )
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual([x['_type'] for x in result], ['request', 'request', 'response'])
        self.assertEqual([x['_request_method'] for x in result[:2]], ['REPORT', 'lock'])
        self.assertEqual([x['_request_uri'] for x in result[:2]], ['/a b:c', '/d:e'])
        self.assertEqual([x['_request_version'] for x in result[:2]], ['HTTP/1.1', 'http/2'])
        self.assertEqual([x['host'] for x in result[:2]], ['a', 'b'])
        self.assertEqual(result[2]['x-note '], 'f HTTP/1.1')
        self.assertEqual(result[2]['x-via'], 'PROPFIND /g HTTP/1.1')
        self.assertEqual(result[2]['x-path /h'], 'i HTTP/1.1')

    def test_http_headers_folded_header(self):
        """
        Test 'http_headers' with header values folded over several lines, also when a continuation line looks like a status line
        """
        result = jc.parsers.http_headers.parse(self.folded_header_in, quiet=True)
        self.assertEqual(result, self.folded_header_json)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['content-security-policy'], ["default-src 'self'; script-src https://example.com"])
        self.assertEqual(result[0]['x-note'], 'a HTTP/1.1 200 OK')
        self.assertEqual(result[0]['set-cookie'], ['id=1; Path=/; Secure'])

    def test_http_headers_folded_header_request(self):
        """
        Test 'http_headers' with folded lines in a request that have no colon or follow a whitespace-only line
        """
        data = 'GET / HTTP/1.1\r\nAccept: text/html,\r\n \r\n application/json\r\nCookie: a=1;\r\n\tb=2\r\nX-Note: a\r\n POST /b HTTP/1.1\r\n\r\n'
        expected = [{
            '_type': 'request',
            '_request_method': 'GET',
            '_request_uri': '/',
            '_request_version': 'HTTP/1.1',
            'accept': ['text/html', 'application/json'],
            'cookie': ['a=1; b=2'],
            'x-note': 'a POST /b HTTP/1.1',
        }]
        self.assertEqual(jc.parsers.http_headers.parse(data, quiet=True), expected)

    def test_http_headers_repeated_header_warning(self):
        """
        Test 'http_headers' keeps one value of a repeated single-value header and warns, and keeps every value of a list header
        """
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            result = jc.parsers.http_headers.parse(self.repeated_in)
        self.assertEqual(result, self.repeated_json)
        self.assertEqual(result[0]['x-forwarded-for'], ['10.0.0.1', '192.0.2.10', '198.51.100.7'])
        self.assertEqual(result[0]['te'], ['trailers', 'deflate'])
        self.assertEqual(result[0]['x-note'], 'a')
        self.assertEqual(result[1]['location'], 'https://a.example/')
        self.assertEqual(result[1]['content-disposition'], 'attachment; filename="a.txt"')
        self.assertEqual(result[1]['content-type'], 'text/html')
        self.assertIn('only the first value is kept: location', err.getvalue())
        self.assertIn('only the last value is kept: content-type', err.getvalue())
        self.assertNotIn('x-note', err.getvalue())

    def test_http_headers_repeated_header_quiet(self):
        """
        Test 'http_headers' keeps one value of a repeated single-value header silently when quiet
        """
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            result = jc.parsers.http_headers.parse(self.repeated_in, quiet=True)
        self.assertEqual(result, self.repeated_json)
        self.assertEqual(err.getvalue(), '')

    def test_http_headers_retry_after_expires(self):
        """
        Test 'http_headers' keeps Retry-After and Expires as strings and adds retry-after_seconds for a number of seconds
        """
        data = (
            'HTTP/1.1 503 Service Unavailable\r\nRetry-After: 120\r\nExpires: 0\r\n\r\n'
            'HTTP/1.1 503 Service Unavailable\r\nRetry-After: 1\u00b20\r\nExpires: -1\r\n\r\n'
            'HTTP/1.1 503 Service Unavailable\r\nRetry-After: Wed, 21 Oct 2026 07:28:00 GMT\r\nExpires: Wed, 21 Oct 2026 07:28:00 GMT\r\nRetry-After_seconds: 5\r\n\r\n'
        )
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual([x['retry-after'] for x in result], ['120', '1\u00b20', 'Wed, 21 Oct 2026 07:28:00 GMT'])
        self.assertEqual([x['expires'] for x in result], ['0', '-1', 'Wed, 21 Oct 2026 07:28:00 GMT'])
        self.assertEqual([x.get('retry-after_seconds') for x in result], [120, None, None])
        self.assertEqual(result[2]['retry-after_epoch_utc'], 1792567680)
        self.assertEqual(result[2]['expires_epoch_utc'], 1792567680)
        self.assertNotIn('expires_epoch_utc', result[0])

        result = jc.parsers.http_headers.parse(data, raw=True, quiet=True)
        self.assertEqual(result[0]['retry-after'], '120')
        self.assertNotIn('retry-after_seconds', result[2])

    def test_http_headers_int_whole_value(self):
        """
        Test 'http_headers' converts an integer header only when the whole value is a number
        """
        data = (
            'HTTP/1.1 200 OK\r\nContent-Length: 5, 5\r\nAge: 60\r\nMax-Forwards: -1\r\nRTT: 1e3\r\n'
            'DPR: 1.5\r\nDevice-Memory: 0.5\r\nDownlink: 1,7\r\nX-Cache-Hits: 1 2, 3, \u00b2\r\n\r\n'
        )
        expected = [{
            '_type': 'response',
            '_response_version': 'HTTP/1.1',
            '_response_status': 200,
            '_response_reason': 'OK',
            'content-length': None,
            'age': 60,
            'max-forwards': None,
            'rtt': None,
            'dpr': 1,
            'device-memory': 0,
            'downlink': None,
            'x-cache-hits': [None, 3, None]
        }]
        self.assertEqual(jc.parsers.http_headers.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.http_headers.parse(data, raw=True, quiet=True)[0]['content-length'], '5, 5')

    def test_http_headers_quoted_commas(self):
        """
        Test 'http_headers' does not split list headers at commas inside quoted strings or Link URIs
        """
        result = jc.parsers.http_headers.parse(self.quoted_commas_in, quiet=True)
        self.assertEqual(result, self.quoted_commas_json)
        self.assertEqual(result[0]['link'], [
            '<https://a.example/1>; rel=prev; title="x, <https://b.example/>; rel=next, y"',
            '</items?ids=1,2>; rel=next'
        ])
        self.assertEqual(result[0]['alt-svc'], ['h3=":443"; ma=86400', 'h2="alt.example:443"; persist=1'])

    def test_http_headers_quoted_commas_escapes(self):
        """
        Test 'http_headers' with an escaped quote in a quoted string, and entity-tags where a backslash is not an escape
        """
        result = jc.parsers.http_headers.parse(self.quoted_commas_in, quiet=True)
        self.assertEqual(result[0]['www-authenticate'], ['Basic realm="a, \\"b\\", c"', 'Bearer'])
        self.assertEqual(result[0]['if-none-match'], ['"a\\"', '"b,c"', 'W/"d"'])

    def test_http_headers_quoted_commas_unclosed(self):
        """
        Test 'http_headers' splits a list header with an unclosed quoted string at every comma, and Via at every comma
        """
        result = jc.parsers.http_headers.parse(self.quoted_commas_in, quiet=True)
        self.assertEqual(result[0]['forwarded'], ['for=10.0.0.1;by="', 'for=203.0.113.9'])
        self.assertEqual(result[0]['via'], ['1.1 p (a', 'b)', '1.1 "q'])

        data = 'HTTP/1.1 200 OK\r\nLink: <https://a.example/x, y\r\nAccept-Ranges: "a\\\r\n'
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual(result[0]['link'], ['<https://a.example/x', 'y'])
        self.assertEqual(result[0]['accept-ranges'], ['"a\\'])


    def test_http_headers_wget_q_s(self):
        """
        Test 'wget -q -S' output (GNU Wget 1.21.3): every line is indented by
        two spaces and a redirect gives two responses (the whole output is
        compared with the fixture by run_all_fixtures)
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/http_headers--wget-q-S.out'), 'r', encoding='utf-8') as f:
            result = jc.parsers.http_headers.parse(f.read(), quiet=True)
        self.assertEqual([r['_response_status'] for r in result], [301, 200])
        self.assertEqual(result[0]['location'], '/new')

    def test_http_headers_shared_indent(self):
        """
        Test that only the indent shared by every line with text is removed:
        folded lines still continue the header before them and a line of
        spaces still does not end a message
        """
        data = '  HTTP/1.1 200 OK\n  A: 1\n    continued\n \n  B: 2\n\n  HTTP/1.1 404 Not Found\n  C: 3\n'
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual([r['_response_status'] for r in result], [200, 404])
        self.assertEqual((result[0]['a'], result[0]['b']), ('1 continued', '2'))
        self.assertEqual(result[1]['c'], '3')

        data = 'HTTP/1.1 200 OK\nA: 1\n  \nB: 2\n X-Folded: y\n'
        result = jc.parsers.http_headers.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['b'], '2 X-Folded: y')


if __name__ == '__main__':
    unittest.main()
