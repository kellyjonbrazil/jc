import unittest
import os
import sys
import io
import json
import contextlib
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
import jc.parsers.curl_head
sys.path.pop()

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.

# create output with:
# curl -ILvs http://google.com 2> curl_head--ILvs-google-com.out
# cat curl_head--ILvs-google-com.out | jc --curl-head > curl_head--ILvs-google-com.json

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

    def test_curl_head_nodata(self):
        """
        Test 'curl_head' with no data
        """
        test_utils.run_no_data(self, __file__, [])


    def test_curl_head_all_fixtures(self):
        """
        Test 'curl_head' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)


    def test_curl_head_whitespace_only_line(self):
        """
        Test 'curl_head' with whitespace-only lines
        """
        data = 'GET / HTTP/1.1\nHost: example.com\n \nAccept: */*\n'
        expected = [
            {
                '_type': 'request',
                '_request_method': 'GET',
                '_request_uri': '/',
                '_request_version': 'HTTP/1.1',
                'host': 'example.com',
                'accept': ['*/*']
            }
        ]
        self.assertEqual(jc.parsers.curl_head.parse(data, quiet=True), expected)


    def test_curl_head_line_separator(self):
        """
        Test 'curl_head' with a line-break character other than LF inside a field
        """
        data = '*   Trying 127.0.0.1:80...\n> HEAD /download/1 HTTP/1.1\n> \n< HTTP/1.1 200 OK\n< Content-Disposition: attachment; filename="a.txt"\u2028> POST /admin HTTP/1.1\u2028< HTTP/1.1 201 Created\u2028< X-Rest: ""\n< X-Content-Type-Options: nosniff\n< \n'
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual([x['_type'] for x in result], ['request', 'response'])
        self.assertEqual(result[1]['content-disposition'], 'attachment; filename="a.txt"\u2028> POST /admin HTTP/1.1\u2028< HTTP/1.1 201 Created\u2028< X-Rest: ""')
        self.assertEqual(result[1]['x-content-type-options'], 'nosniff')

    def test_curl_head_reserved_names(self):
        """
        Test 'curl_head' ignores headers named like generated keys
        """
        data = '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n' + ''.join('< ' + x + '\n' for x in self.reserved_in.splitlines())
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            result = jc.parsers.curl_head.parse(data)
        self.assertEqual(result[1], self.reserved_json[0])
        self.assertEqual(result[0]['_type'], 'request')
        self.assertIn('_response_status', err.getvalue())

        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual(err.getvalue(), '')

    def test_curl_head_header_names(self):
        """
        Test 'curl_head' with headers named like a method or HTTP version and headers with no space after the colon
        """
        data = '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n' + ''.join('< ' + x + '\n' for x in self.header_names_in.splitlines())
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['_type'], 'request')
        self.assertEqual(result[1], self.header_names_json[0])

    def test_curl_head_non_ascii_names(self):
        """
        Test 'curl_head' lower-cases ASCII letters only, so a header name with U+212A (Kelvin sign) is not another name
        """
        data = '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n' + ''.join('< ' + x + '\n' for x in self.non_ascii_names_in.splitlines())
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['_type'], 'request')
        self.assertEqual(result[1], self.non_ascii_names_json[0])

    def test_curl_head_start_line_in_headers(self):
        """
        Test 'curl_head' with headers that look like a start line inside a message
        """
        self.assertEqual(jc.parsers.curl_head.parse(self.start_line_in, quiet=True), self.start_line_json)

        data = '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n' + ''.join('< ' + x + '\n' for x in self.start_line_in.splitlines())
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual(result[0]['_type'], 'request')
        self.assertEqual(result[1:], self.start_line_json)

        # a removed "* " line does not end the message
        data = data.replace('< HTTP/1.1 301', '* Added cookie a="b" for domain a\n< HTTP/1.1 301')
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual(result[1:], self.start_line_json)

    def test_curl_head_interim_response(self):
        """
        Test 'curl_head' with verbose output, which has no empty line after an interim response
        """
        data = '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n< HTTP/1.1 103 Early Hints\n< Link: </a.css>; rel=preload\n< HTTP/1.1 200 OK\n< Content-Length: 0\n< \n* Closing connection 0\n'
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual([x['_type'] for x in result], ['request', 'response', 'response'])
        self.assertEqual([x.get('_response_status') for x in result], [None, 103, 200])
        self.assertEqual(result[2]['content-length'], 0)

    def test_curl_head_headers_cut_off(self):
        """
        Test 'curl_head' with a response cut off before its empty line, followed by a request with a colon in the target
        """
        data = (
            '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n< HTTP/1.1 200 OK\n< A: b\n'
            '* Connection died\n* Connected\n> HEAD http://b/wiki/File:x HTTP/1.1\n> Host: b\n> \n< HTTP/1.1 200 OK\n< C: d\n< \n'
        )
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual([x['_type'] for x in result], ['request', 'response', 'request', 'response'])
        self.assertEqual(result[1]['a'], 'b')
        self.assertEqual(result[2]['_request_uri'], 'http://b/wiki/File:x')
        self.assertEqual(result[2]['host'], 'b')
        self.assertEqual(result[3]['c'], 'd')

    def test_curl_head_other_methods(self):
        """
        Test 'curl_head' with a request method outside of RFC 9110 (`curl -v -L -X PROPFIND`)
        """
        data = (
            '* Connected\n> PROPFIND /a:b HTTP/1.1\n> Host: a\n> \n< HTTP/1.1 302 Found\n< Location: http://b/c:d\n< \n'
            '* Connected\n> PROPFIND /c:d HTTP/1.1\n> Host: b\n> \n< HTTP/1.1 207 Multi-Status\n< Server: b\n* TLS\n< X-Path /e:f HTTP/1.1\n< \n'
        )
        result = jc.parsers.curl_head.parse(data, quiet=True)
        self.assertEqual([x['_type'] for x in result], ['request', 'response', 'request', 'response'])
        self.assertEqual([x['_request_uri'] for x in result[::2]], ['/a:b', '/c:d'])
        self.assertEqual([x['host'] for x in result[::2]], ['a', 'b'])
        self.assertEqual(result[3]['x-path /e'], 'f HTTP/1.1')
        self.assertEqual(result[1], {'_type': 'response', '_response_version': 'HTTP/1.1', '_response_status': 302, '_response_reason': 'Found', 'location': 'http://b/c:d'})

    def test_curl_head_folded_header(self):
        """
        Test 'curl_head' with header values folded over several lines in standard and verbose output
        """
        self.assertEqual(jc.parsers.curl_head.parse(self.folded_header_in, quiet=True), self.folded_header_json)

        # verbose output, also with the data lines curl prints between header lines of a TLS connection
        for extra in ('', '{ [5 bytes data]\n'):
            data = '* Connected\n> HEAD / HTTP/1.1\n> Host: a\n> \n' + ''.join('< ' + x + '\n' + extra for x in self.folded_header_in.splitlines())
            result = jc.parsers.curl_head.parse(data, quiet=True)
            self.assertEqual(len(result), 2)
            self.assertEqual(result[0]['_type'], 'request')
            self.assertEqual(result[1], self.folded_header_json[0])


if __name__ == '__main__':
    unittest.main()
