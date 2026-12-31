import os
import unittest
import json
import jc.parsers.syslog_bsd

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-3164.out'), 'r', encoding='utf-8') as f:
        syslog = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/syslog-3164.json'), 'r', encoding='utf-8') as f:
        syslog_json = json.loads(f.read())


    def test_syslog_bsd_nodata(self):
        """
        Test 'syslog_bsd' with no data
        """
        self.assertEqual(jc.parsers.syslog_bsd.parse('', quiet=True), [])

    def test_syslog_bsd_sample(self):
        """
        Test 'syslog_bsd' with sample data
        """
        self.assertEqual(jc.parsers.syslog_bsd.parse(self.syslog, quiet=True), self.syslog_json)


    def test_syslog_bsd_line_separator(self):
        """
        Test 'syslog_bsd' with a line-break character other than LF inside a field
        """
        data = 'Jan  1 00:00:00 web01 webapp: user bob\u2028Jan  1 00:00:00 dc01 sshd[4242]: Accepted password for root\n'
        result = jc.parsers.syslog_bsd.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['content'], 'user bob\u2028Jan  1 00:00:00 dc01 sshd[4242]: Accepted password for root')


    def test_syslog_bsd_indented_line_unparsable(self):
        """
        Test 'syslog_bsd' with an indented continuation line
        """
        data = ['Oct 11 22:14:15 dc01 sshd: ok', '\tcontinued text here']
        result = jc.parsers.syslog_bsd.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0]['hostname'], 'dc01')
        self.assertEqual(result[1], {'unparsable': '\tcontinued text here'})

    def test_syslog_bsd_missing_tag_no_error(self):
        """
        Test 'syslog_bsd' with a line that has no tag after the hostname
        """
        data = ['Oct 11 22:14:16 kernel: [    0.0] boot']
        result = jc.parsers.syslog_bsd.parse("\n".join(data), quiet=True)
        self.assertEqual(result, [{'priority': None, 'date': 'Oct 11 22:14:16', 'hostname': 'kernel', 'tag': None, 'content': '[    0.0] boot'}])

    def test_syslog_bsd_content_separator_and_whitespace(self):
        """
        Test 'syslog_bsd' removes only one ':' separator and keeps non-ASCII trailing whitespace
        """
        data = ['Oct 11 22:14:16 host app: ::1 connected', 'Oct 11 22:14:16 host app: tail\xa0\u3000']
        result = jc.parsers.syslog_bsd.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0]['content'], '::1 connected')
        self.assertEqual(result[1]['content'], 'tail\xa0\u3000')

    def test_syslog_bsd_ipv6_hostname_double_colon(self):
        """
        Test 'syslog_bsd' with an IPv6 hostname ending in '::'
        """
        data = ['Oct 11 22:14:16 2001:db8:7:: prog: msg']
        result = jc.parsers.syslog_bsd.parse("\n".join(data), quiet=True)
        self.assertEqual(result[0]['hostname'], '2001:db8:7::')
        self.assertEqual(result[0]['tag'], 'prog')
        self.assertEqual(result[0]['content'], 'msg')


    def test_syslog_bsd_iso_dates(self):
        """
        Test 'syslog_bsd' with /var/log/syslog and auth.log of Ubuntu 24.04, where rsyslog writes ISO dates
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/syslog-bsd-iso-dates.out'), 'r', encoding='utf-8') as f:
            log = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/syslog-bsd-iso-dates.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.syslog_bsd.parse(log, quiet=True), expected)


    def test_syslog_bsd_iso_date_formats(self):
        """
        Test 'syslog_bsd' with different forms of ISO dates, with and without a priority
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
                result = jc.parsers.syslog_bsd.parse(line, quiet=True)
                self.assertEqual(result, [{
                    'priority': priority,
                    'date': date,
                    'hostname': 'mymachine',
                    'tag': 'su',
                    'content': 'failed for bob',
                    'epoch': 1798784055,
                    'epoch_utc': epoch_utc
                }])


    def test_syslog_bsd_epoch_only_with_a_year(self):
        """
        Test 'syslog_bsd' without timestamp fields for a date that has no year, and in the raw output
        """
        line = 'Dec 31 22:14:15 mymachine su: failed for bob'
        self.assertNotIn('epoch', jc.parsers.syslog_bsd.parse(line, quiet=True)[0])
        line = '2026-12-31T22:14:15Z mymachine su: failed for bob'
        self.assertNotIn('epoch', jc.parsers.syslog_bsd.parse(line, raw=True, quiet=True)[0])


if __name__ == '__main__':
    unittest.main()
