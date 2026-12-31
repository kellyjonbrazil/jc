import os
import json
import unittest
import jc.parsers.syslog_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# To create streaming output use:
# $ cat syslog.out | jc --syslog-s | jello -c > syslog-streaming.json


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424.out'), 'r', encoding='utf-8') as f:
        syslog = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-long-sd.out'), 'r', encoding='utf-8') as f:
        syslog_long_sd = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-streaming.json'), 'r', encoding='utf-8') as f:
        syslog_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-long-sd-streaming.json'), 'r', encoding='utf-8') as f:
        syslog_long_sd_streaming_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-escaped-backslash.out'), 'r', encoding='utf-8') as f:
        syslog_5424_escaped_backslash = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-5424-escaped-backslash-streaming.json'), 'r', encoding='utf-8') as f:
        syslog_5424_escaped_backslash_streaming_json = json.loads(f.read())

    def test_syslog_s_nodata(self):
        """
        Test 'syslog' with no data
        """
        self.assertEqual(list(jc.parsers.syslog_s.parse([], quiet=True)), [])

    def test_syslog_s(self):
        """
        Test syslog file
        """
        self.assertEqual(list(jc.parsers.syslog_s.parse(self.syslog.splitlines(), quiet=True)), self.syslog_streaming_json)

    def test_syslog_s_5424_escaped_quote_in_param_value(self):
        """
        Test 'syslog_s' with escaped quotes, backslashes and brackets in structured data parameter values
        """
        data = '<34>1 2003-10-11T22:14:15.003Z mymachine.example.com su - ID47 [exampleSDID@32473 iut="3" eventSource="App \\"lication\\"" path="C:\\\\dir\\\\" note="a\\]b" eventID="1011"] message'
        result = list(jc.parsers.syslog_s.parse([data], quiet=True))[0]
        self.assertEqual(result['structured_data'], [{
            'identity': 'exampleSDID@32473',
            'parameters': {'iut': '3', 'eventSource': 'App "lication"', 'path': 'C:\\dir\\', 'note': 'a]b', 'eventID': '1011'}
        }])
        self.assertEqual(result['message'], 'message')

    def test_syslog_s_5424_long_sd(self):
        """
        Test syslog_s with a long word in structured data
        """
        self.assertEqual(list(jc.parsers.syslog_s.parse(self.syslog_long_sd.splitlines(), quiet=True)), self.syslog_long_sd_streaming_json)

    def test_syslog_s_5424_escaped_backslash(self):
        """
        Test syslog 5424 lines with escaped backslashes before escapable characters
        """
        self.assertEqual(list(jc.parsers.syslog_s.parse(self.syslog_5424_escaped_backslash.splitlines(), quiet=True)), self.syslog_5424_escaped_backslash_streaming_json)


    def test_syslog_s_5424_message_backslashes_kept(self):
        """
        Test 'syslog_s' keeps backslashes in the message, which has no escaping
        """
        data = '<134>1 2026-11-19T10:00:00.000Z web1 app 4242 - - {"user": "a\\",\\"b", "path": "C:\\\\Temp\\\\"} open \\\\srv\\share a\\] b'
        result = list(jc.parsers.syslog_s.parse([data], quiet=True))[0]
        self.assertEqual(result['message'], '{"user": "a\\",\\"b", "path": "C:\\\\Temp\\\\"} open \\\\srv\\share a\\] b')


    def test_syslog_s_unparsable_ignore_exceptions(self):
        """
        Test 'syslog_s' with an unparsable line: an unparsable record without ignore_exceptions, an error record with it
        """
        data = ['not a syslog line', '<34>1 2003-10-11T22:14:15.003Z mymachine su - ID47 - message']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
        self.assertEqual(result[0], {'unparsable': data[0]})
        self.assertEqual(result[1]['hostname'], 'mymachine')

        result = list(jc.parsers.syslog_s.parse(data, quiet=True, ignore_exceptions=True))
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], {'_jc_meta': {'success': False, 'error': 'ParseError: Not syslog data', 'line': data[0]}})
        self.assertEqual(result[1]['hostname'], 'mymachine')
        self.assertEqual(result[1]['message'], 'message')
        self.assertEqual(result[1]['_jc_meta'], {'success': True})


    def test_syslog_s_indented_line_unparsable(self):
        """
        Test 'syslog_s' with an indented line
        """
        data = [' <34>1 2003-10-11T22:14:15Z h a 1 ID - msg']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
        self.assertEqual(result, [{'unparsable': data[0].strip()}])

    def test_syslog_s_priority_100_to_109(self):
        """
        Test 'syslog_s' with a priority between 100 and 109
        """
        data = ['<104>1 2003-10-11T22:14:15Z h a 1 ID - msg']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
        self.assertEqual(result[0]['priority'], 104)
        self.assertEqual(result[0]['message'], 'msg')

    def test_syslog_s_text_after_structured_data_unparsable(self):
        """
        Test 'syslog_s' with text the pattern cannot take after the structured data
        """
        data = ['<34>1 2003-10-11T22:14:15Z h a 1 ID [app]@32473 a="1"] some text',
                '<34>1 2003-10-11T22:14:15Z h a 1 ID [app a="1"]  ']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
        self.assertEqual(result[0], {'unparsable': data[0]})
        self.assertEqual(result[1]['structured_data'], [{'identity': 'app', 'parameters': {'a': '1'}}])
        self.assertEqual(result[1]['message'], '')

    def test_syslog_s_sd_names_with_dash_and_no_params(self):
        """
        Test 'syslog_s' with SD-NAMEs containing '-' and an element without parameters
        """
        data = ['<34>1 2003-10-11T22:14:15Z h a 1 ID [x@1 user="alice" requested-user="bob"][session@32473] hi']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
        self.assertEqual(result[0]['structured_data'], [
            {'identity': 'x@1', 'parameters': {'user': 'alice', 'requested-user': 'bob'}},
            {'identity': 'session@32473', 'parameters': {}}
        ])
        self.assertEqual(result[0]['message'], 'hi')

    def test_syslog_s_5424_repeated_param(self):
        """
        Test 'syslog_s' with a parameter name used more than once in a structured data element
        """
        data = ['<13>1 2026-01-01T00:00:00.0Z host app 42 - [origin ip="192.0.2.1"] one',
                '<13>1 2026-01-01T00:00:00.0Z host app 42 - [origin ip="192.0.2.1" ip="192.0.2.129" software="x"][meta sequenceId="1"] two',
                '<13>1 2026-01-01T00:00:00.0Z host app 42 - [origin ip="192.0.2.1" software="x" ip="192.0.2.129" ip="192.0.2.1"][ex@32473 ip="198.51.100.7" tag="a\\"b" tag="c\\]d"] three']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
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

    def test_syslog_s_5424_procid(self):
        """
        Test 'syslog_s' proc_id is an integer only when the PROCID is a number
        """
        data = ['<14>1 2003-10-11T22:14:15.003Z myhost myapp 4242 - - started',
                '<14>1 2003-10-11T22:14:15.003Z myhost myapp - - - started',
                '<14>1 2003-10-11T22:14:15.003Z myhost myapp [APP/TASK/job-12/0] - - started',
                '<14>1 2003-10-11T22:14:15.003Z myhost myapp web.1 - - started']
        result = list(jc.parsers.syslog_s.parse(data, quiet=True))
        self.assertEqual([x['proc_id'] for x in result], [4242, None, None, None])
        result = list(jc.parsers.syslog_s.parse(data, raw=True, quiet=True))
        self.assertEqual([x['proc_id'] for x in result], ['4242', None, '[APP/TASK/job-12/0]', 'web.1'])

    def test_syslog_s_5424_brackets_in_structured_data(self):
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
                result = list(jc.parsers.syslog_s.parse([data], quiet=True))[0]
                self.assertEqual(result['structured_data'], [{'identity': 'a', 'parameters': expected}])
                self.assertEqual(result['message'], 'msg')


if __name__ == '__main__':
    unittest.main()
