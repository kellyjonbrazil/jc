import os
import json
import unittest
from datetime import datetime
import jc

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/mbox--two-messages.out'), 'r', encoding='utf-8') as f:
        two_messages = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/mbox--mutt.out'), 'r', encoding='utf-8') as f:
        mutt = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/mbox--two-messages.json'), 'r', encoding='utf-8') as f:
        expected = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/mbox--mutt-raw.json'), 'r', encoding='utf-8') as f:
        mutt_raw = json.loads(f.read())

    def test_empty(self):
        """An empty mailbox contains no messages."""
        self.assertEqual(jc.parse('mbox', ''), [])

    def test_fixtures(self):
        """Preserve repeated headers, encoded words and body quoting across messages."""
        self.assertEqual(jc.parse('mbox', self.two_messages), self.expected)

    def test_mutt_export(self):
        """Parse an Fcc mailbox written by Mutt 2.2.12 using test addresses."""
        self.assertEqual(jc.parse('mbox', self.mutt, raw=True), self.mutt_raw)
        record, = jc.parse('mbox', self.mutt)
        local_epoch = int(datetime(2026, 11, 29, 23, 40, 16).timestamp())
        self.assertEqual(record['envelope_date_epoch'], local_epoch)
        self.assertIsNone(record['envelope_date_epoch_utc'])

    def test_raw_crlf_and_unterminated_body(self):
        """Unfold headers while preserving body line endings and a missing final newline."""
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
        self.assertNotIn('envelope_date_epoch_utc', first)
        self.assertIsNone(first['envelope_sender'])

    def test_final_separator(self):
        """Drop exactly one terminating empty line for either mailbox line ending."""
        for newline in ('\n', '\r\n'):
            with self.subTest(newline=newline):
                text = newline.join(['From - unknown', '', 'body', '', '', ''])
                record, = jc.parse('mbox', text)
                self.assertEqual(record['body'], 'body' + newline * 2)

    def test_dates_and_mime_body(self):
        """Keep MIME content as stored and convert an explicitly zoned Date header."""
        body = '--part\nContent-Transfer-Encoding: base64\n\nSGVsbG8=\n--part--\n'
        text = ('From sender Thu Jan  1 00:00:00 UTC 1970\n'
                'Date: 31 Dec 1969 16:00 -0800\n'
                'Content-Type: multipart/mixed; boundary=part\n\n' + body)
        record, = jc.parse('mbox', text)
        self.assertEqual(record['date_epoch_utc'], 0)
        self.assertEqual(record['body'], body)

    def test_envelope_with_numeric_zone(self):
        """Use only the UTC field for either placement of a numeric envelope zone."""
        for date in ('Tue Jan  2 13:00:00 2024 +0100', 'Tue Jan  2 13:00:00 +0100 2024'):
            with self.subTest(date=date):
                record, = jc.parse('mbox', 'From sender ' + date + '\n\n')
                self.assertIsNone(record['envelope_date_epoch'])
                self.assertEqual(record['envelope_date_epoch_utc'], 1704196800)

    def test_header_date_suffix(self):
        """Recognize a named UTC zone with a trailing comment or whitespace."""
        for suffix in ('UT', 'gmt (mail server)  ', 'UTC\t'):
            with self.subTest(suffix=suffix):
                record, = jc.parse('mbox', 'From - unknown\nDate: 1 Jan 1970 00:00 ' + suffix)
                self.assertEqual(record['date_epoch_utc'], 0)

    def test_long_dates(self):
        """Preserve oversized dates verbatim and skip the derived timestamps."""
        date = 'unrecognized date ' * 20
        record, = jc.parse('mbox', 'From sender ' + date + '\nDate: ' + date + '\n\n')
        self.assertEqual(record['date'], date)
        self.assertEqual(record['envelope_date'], date)
        for key in ('date_epoch_utc', 'envelope_date_epoch', 'envelope_date_epoch_utc'):
            self.assertIsNone(record[key])
