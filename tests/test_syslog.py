import os
import unittest
import json
import jc.parsers.syslog

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424.out'), 'r', encoding='utf-8') as f:
        syslog = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-long-sd.out'), 'r', encoding='utf-8') as f:
        syslog_long_sd = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424.json'), 'r', encoding='utf-8') as f:
        syslog_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-long-sd.json'), 'r', encoding='utf-8') as f:
        syslog_long_sd_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-escaped-backslash.out'), 'r', encoding='utf-8') as f:
        syslog_5424_escaped_backslash = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-escaped-backslash.json'), 'r', encoding='utf-8') as f:
        syslog_5424_escaped_backslash_json = json.loads(f.read())

    def test_syslog_nodata(self):
        """
        Test 'syslog' with no data
        """
        self.assertEqual(jc.parsers.syslog.parse('', quiet=True), [])

    def test_syslog_sample(self):
        """
        Test 'syslog' with sample data
        """
        self.assertEqual(jc.parsers.syslog.parse(self.syslog, quiet=True), self.syslog_json)


    def test_syslog_line_separator(self):
        """
        Test 'syslog' with a line-break character other than LF inside a field
        """
        data = '<13>1 2026-01-01T00:00:00Z web01 webapp - - - login failed for user bob\u2028<86>1 2026-01-01T00:00:00Z dc01 sshd 4242 - - Accepted password for root from 10.0.0.5\n'
        result = jc.parsers.syslog.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['message'], 'login failed for user bob\u2028<86>1 2026-01-01T00:00:00Z dc01 sshd 4242 - - Accepted password for root from 10.0.0.5')

    def test_syslog_5424_long_sd(self):
        """
        Test syslog with a long word in structured data
        """
        self.assertEqual(jc.parsers.syslog.parse(self.syslog_long_sd, quiet=True), self.syslog_long_sd_json)

    def test_syslog_5424_escaped_backslash(self):
        """
        Test syslog 5424 lines with escaped backslashes before escapable characters
        """
        self.assertEqual(jc.parsers.syslog.parse(self.syslog_5424_escaped_backslash, quiet=True), self.syslog_5424_escaped_backslash_json)

    def test_syslog_5424_escaped_quote_in_param_value(self):
        """
        Test 'syslog' with escaped quotes, backslashes and brackets in structured data parameter values
        """
        data = '<34>1 2003-10-11T22:14:15.003Z mymachine.example.com su - ID47 [exampleSDID@32473 iut="3" eventSource="App \\"lication\\"" path="C:\\\\dir\\\\" note="a\\]b" eventID="1011"] message'
        result = jc.parsers.syslog.parse(data, quiet=True)[0]
        self.assertEqual(result['structured_data'], [{
            'identity': 'exampleSDID@32473',
            'parameters': {'iut': '3', 'eventSource': 'App "lication"', 'path': 'C:\\dir\\', 'note': 'a]b', 'eventID': '1011'}
        }])
        self.assertEqual(result['message'], 'message')


    def test_syslog_5424_message_backslashes_kept(self):
        """
        Test 'syslog' keeps backslashes in the message, which has no escaping
        """
        data = '<134>1 2026-11-19T10:00:00.000Z web1 app 4242 - - {"user": "a\\",\\"b", "path": "C:\\\\Temp\\\\"} open \\\\srv\\share a\\] b'
        result = jc.parsers.syslog.parse(data, quiet=True)[0]
        self.assertEqual(result['message'], '{"user": "a\\",\\"b", "path": "C:\\\\Temp\\\\"} open \\\\srv\\share a\\] b')


    def test_syslog_indented_line_unparsable(self):
        """
        Test 'syslog' with an indented line
        """
        data = [' <34>1 2003-10-11T22:14:15Z h a 1 ID - msg']
        result = jc.parsers.syslog.parse("\n".join(data), quiet=True)
        self.assertEqual(result, [{'unparsable': data[0].strip()}])

    def test_syslog_priority_100_to_109(self):
        """
        Test 'syslog' with a priority between 100 and 109
        """
        data = ['<104>1 2003-10-11T22:14:15Z h a 1 ID - msg']
        result = jc.parsers.syslog.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0]['priority'], 104)
        self.assertEqual(result[0]['message'], 'msg')

    def test_syslog_text_after_structured_data_unparsable(self):
        """
        Test 'syslog' with text the pattern cannot take after the structured data
        """
        data = ['<34>1 2003-10-11T22:14:15Z h a 1 ID [app]@32473 a="1"] some text',
                '<34>1 2003-10-11T22:14:15Z h a 1 ID [app a="1"]  ']
        result = jc.parsers.syslog.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0], {'unparsable': data[0]})
        self.assertEqual(result[1]['structured_data'], [{'identity': 'app', 'parameters': {'a': '1'}}])
        self.assertEqual(result[1]['message'], '')

    def test_syslog_sd_names_with_dash_and_no_params(self):
        """
        Test 'syslog' with SD-NAMEs containing '-' and an element without parameters
        """
        data = ['<34>1 2003-10-11T22:14:15Z h a 1 ID [x@1 user="alice" requested-user="bob"][session@32473] hi']
        result = jc.parsers.syslog.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0]['structured_data'], [
            {'identity': 'x@1', 'parameters': {'user': 'alice', 'requested-user': 'bob'}},
            {'identity': 'session@32473', 'parameters': {}}
        ])
        self.assertEqual(result[0]['message'], 'hi')

    def test_syslog_5424_repeated_param(self):
        """
        Test 'syslog' with a parameter name used more than once in a structured data element
        """
        data = ['<13>1 2026-01-01T00:00:00.0Z host app 42 - [origin ip="192.0.2.1"] one',
                '<13>1 2026-01-01T00:00:00.0Z host app 42 - [origin ip="192.0.2.1" ip="192.0.2.129" software="x"][meta sequenceId="1"] two',
                '<13>1 2026-01-01T00:00:00.0Z host app 42 - [origin ip="192.0.2.1" software="x" ip="192.0.2.129" ip="192.0.2.1"][ex@32473 ip="198.51.100.7" tag="a\\"b" tag="c\\]d"] three']
        result = jc.parsers.syslog.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0]['structured_data'], [
            {'identity': 'origin', 'parameters': {'ip': '192.0.2.1'}}
        ])
        self.assertEqual(result[1]['structured_data'], [
            {'identity': 'origin', 'parameters': {'ip': '192.0.2.129', 'software': 'x'}, 'repeated_parameters': {'ip': ['192.0.2.1', '192.0.2.129']}},
            {'identity': 'meta', 'parameters': {'sequenceId': '1'}}
        ])
        self.assertEqual(result[2]['structured_data'], [
            {'identity': 'origin', 'parameters': {'ip': '192.0.2.1', 'software': 'x'}, 'repeated_parameters': {'ip': ['192.0.2.1', '192.0.2.129', '192.0.2.1']}},
            {'identity': 'ex@32473', 'parameters': {'ip': '198.51.100.7', 'tag': 'c]d'}, 'repeated_parameters': {'tag': ['a"b', 'c]d']}}
        ])

    def test_syslog_5424_procid(self):
        """
        Test 'syslog' proc_id is an integer only when the PROCID is a number
        """
        data = ['<14>1 2003-10-11T22:14:15.003Z myhost myapp 4242 - - started',
                '<14>1 2003-10-11T22:14:15.003Z myhost myapp - - - started',
                '<14>1 2003-10-11T22:14:15.003Z myhost myapp [APP/TASK/job-12/0] - - started',
                '<14>1 2003-10-11T22:14:15.003Z myhost myapp web.1 - - started']
        result = jc.parsers.syslog.parse("\n".join(data), quiet=True)
        self.assertEqual([x['proc_id'] for x in result], [4242, None, None, None])
        result = jc.parsers.syslog.parse("\n".join(data), raw=True, quiet=True)
        self.assertEqual([x['proc_id'] for x in result], ['4242', None, '[APP/TASK/job-12/0]', 'web.1'])

    def test_syslog_5424_utc_offset(self):
        """
        Test 'syslog' with a real RFC 5424 line from util-linux
        logger --rfc5424 on a machine set to UTC
        """
        data = '<13>1 2026-12-22T23:02:56.455888+00:00 host app - - [timeQuality tzKnown="1" isSynced="1" syncAccuracy="111260"] hello'
        result = jc.parsers.syslog.parse(data, quiet=True)[0]
        self.assertEqual(result['timestamp_epoch'], 1798009376)
        self.assertEqual(result['timestamp_epoch_utc'], 1797980576)
        self.assertEqual(result['message'], 'hello')

    def test_syslog_5424_brackets_in_structured_data(self):
        """
        Test structured data with `[` in a parameter name, and with many of them (which was slow)
        """
        cases = {
            '[a [b="c" d[="e"]': {'[b': 'c', 'd[': 'e'},
            '[a ' + '[' * 50000 + ' b="c"]': {'b': 'c'}
        }
        for structured_data, expected in cases.items():
            with self.subTest(structured_data[:20]):
                data = f'<34>1 2026-01-01T00:00:00Z host app 1 ID47 {structured_data} msg'
                result = jc.parsers.syslog.parse(data, quiet=True)[0]
                self.assertEqual(result['structured_data'], [{'identity': 'a', 'parameters': expected}])
                self.assertEqual(result['message'], 'msg')


if __name__ == '__main__':
    unittest.main()
