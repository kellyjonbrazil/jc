import os
import json
import unittest
import jc.parsers.syslog_bsd_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# To create streaming output use:
# $ cat syslog.out | jc --syslog-bsd-s | jello -c > syslog-bsd-streaming.json


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-3164.out'), 'r', encoding='utf-8') as f:
        syslog_bsd = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-3164-streaming.json'), 'r', encoding='utf-8') as f:
        syslog_bsd_streaming_json = json.loads(f.read())


    def test_syslog_bsd_s_nodata(self):
        """
        Test 'syslog_bsd' with no data
        """
        self.assertEqual(list(jc.parsers.syslog_bsd_s.parse([], quiet=True)), [])

    def test_syslog_bsd_s(self):
        """
        Test bsd Syslog
        """
        self.assertEqual(list(jc.parsers.syslog_bsd_s.parse(self.syslog_bsd.splitlines(), quiet=True)), self.syslog_bsd_streaming_json)


    def test_syslog_bsd_s_unparsable_ignore_exceptions(self):
        """
        Test 'syslog_bsd_s' with an unparsable line: an unparsable record without ignore_exceptions, an error record with it
        """
        data = ['<3444>Oct 11 22:14:15 mymachine su: failed', '<34>Oct 11 22:14:15 mymachine su: failed']
        result = list(jc.parsers.syslog_bsd_s.parse(data, quiet=True))
        self.assertEqual(result[0], {'unparsable': data[0]})
        self.assertEqual(result[1]['hostname'], 'mymachine')

        result = list(jc.parsers.syslog_bsd_s.parse(data, quiet=True, ignore_exceptions=True))
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], {'_jc_meta': {'success': False, 'error': 'ParseError: Not syslog data', 'line': data[0]}})
        self.assertEqual(result[1]['hostname'], 'mymachine')
        self.assertEqual(result[1]['content'], 'failed')
        self.assertEqual(result[1]['_jc_meta'], {'success': True})


    def test_syslog_bsd_s_indented_line_unparsable(self):
        """
        Test 'syslog_bsd_s' with an indented continuation line
        """
        data = ['Oct 11 22:14:15 dc01 sshd: ok', '\tcontinued text here']
        result = list(jc.parsers.syslog_bsd_s.parse(data, quiet=True))
        self.assertEqual(result[0]['hostname'], 'dc01')
        self.assertEqual(result[1], {'unparsable': '\tcontinued text here'})

    def test_syslog_bsd_s_missing_tag_no_error(self):
        """
        Test 'syslog_bsd_s' with a line that has no tag after the hostname
        """
        data = ['Oct 11 22:14:16 kernel: [    0.0] boot']
        result = list(jc.parsers.syslog_bsd_s.parse(data, quiet=True))
        self.assertEqual(result, [{'priority': None, 'date': 'Oct 11 22:14:16', 'hostname': 'kernel', 'tag': None, 'content': '[    0.0] boot'}])

    def test_syslog_bsd_s_content_separator_and_whitespace(self):
        """
        Test 'syslog_bsd_s' removes only one ':' separator and keeps non-ASCII trailing whitespace
        """
        data = ['Oct 11 22:14:16 host app: ::1 connected', 'Oct 11 22:14:16 host app: tail\xa0\u3000']
        result = list(jc.parsers.syslog_bsd_s.parse(data, quiet=True))
        self.assertEqual(result[0]['content'], '::1 connected')
        self.assertEqual(result[1]['content'], 'tail\xa0\u3000')

    def test_syslog_bsd_s_ipv6_hostname_double_colon(self):
        """
        Test 'syslog_bsd_s' with an IPv6 hostname ending in '::'
        """
        data = ['Oct 11 22:14:16 2001:db8:7:: prog: msg']
        result = list(jc.parsers.syslog_bsd_s.parse(data, quiet=True))
        self.assertEqual(result[0]['hostname'], '2001:db8:7::')
        self.assertEqual(result[0]['tag'], 'prog')
        self.assertEqual(result[0]['content'], 'msg')


    def test_syslog_bsd_s_iso_dates(self):
        """
        Test 'syslog_bsd_s' with /var/log/syslog and auth.log of Ubuntu 24.04, where rsyslog writes ISO dates
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/syslog-bsd-iso-dates.out'), 'r', encoding='utf-8') as f:
            log = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/syslog-bsd-iso-dates.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(list(jc.parsers.syslog_bsd_s.parse(log.splitlines(), quiet=True)), expected)


    def test_syslog_bsd_s_iso_date_formats(self):
        """
        Test 'syslog_bsd_s' with different forms of ISO dates, with and without a priority
        """
        dates = {
            '2026-12-31T22:14:15Z': 1798755255,
            '2026-12-31T22:14:15.003000+00:00': 1798755255,
            '2026-12-31T22:14:15+0100': None,
            '2026-12-31T22:14:15.003+05:30': None
        }
        for date, epoch_utc in dates.items():
            for prefix, priority in (('', None), ('<34>', 34)):
                line = f'{prefix}{date} mymachine su: failed for bob'
                result = list(jc.parsers.syslog_bsd_s.parse([line], quiet=True))
                self.assertEqual(result, [{
                    'priority': priority,
                    'date': date,
                    'hostname': 'mymachine',
                    'tag': 'su',
                    'content': 'failed for bob',
                    'epoch': 1798784055,
                    'epoch_utc': epoch_utc
                }])


    def test_syslog_bsd_s_epoch_only_with_a_year(self):
        """
        Test 'syslog_bsd_s' without timestamp fields for a date that has no year, and in the raw output
        """
        line = 'Dec 31 22:14:15 mymachine su: failed for bob'
        self.assertNotIn('epoch', list(jc.parsers.syslog_bsd_s.parse([line], quiet=True))[0])
        line = '2026-12-31T22:14:15Z mymachine su: failed for bob'
        self.assertNotIn('epoch', list(jc.parsers.syslog_bsd_s.parse([line], raw=True, quiet=True))[0])


if __name__ == '__main__':
    unittest.main()
