import unittest

import jc
from tests import utils_for_test as test_utils


class MyTests(unittest.TestCase):
    def test_empty(self):
        test_utils.run_no_data(self, __file__, [])

    def test_fixtures(self):
        test_utils.run_all_fixtures(self, __file__)

    def test_raw_crlf_and_unterminated_body(self):
        text = ('From - Thu Jan  1 00:00:00 1970\r\n'
                'Subject: one\r\n\ttwo\r\n\r\n'
                'line\u2028separator\r\n\r\n\r\n'
                'From - unknown\r\n\r\n>From last')
        first, last = jc.parse('mbox', text, raw=True)
        self.assertEqual(first['subject'], 'one\ttwo')
        self.assertEqual(first['body'], 'line\u2028separator\r\n\r\n')
        self.assertEqual(last['body'], '>From last')
        self.assertNotIn('date_epoch_utc', first)
        self.assertNotIn('envelope_date_epoch', first)

    def test_dates_and_mime_body(self):
        body = '--part\nContent-Transfer-Encoding: base64\n\nSGVsbG8=\n--part--\n'
        text = ('From sender Thu Jan  1 00:00:00 UTC 1970\n'
                'Date: 31 Dec 1969 16:00 -0800\n'
                'Content-Type: multipart/mixed; boundary=part\n\n' + body)
        record, = jc.parse('mbox', text)
        self.assertEqual(record['date_epoch_utc'], 0)
        self.assertEqual(record['body'], body)

    def test_envelope_with_numeric_zone(self):
        for date in ('Tue Jan  2 13:00:00 2024 +0100', 'Tue Jan  2 13:00:00 +0100 2024'):
            with self.subTest(date=date):
                record, = jc.parse('mbox', 'From sender ' + date + '\n\n')
                self.assertEqual(record['envelope_date_epoch'], 1704196800)
