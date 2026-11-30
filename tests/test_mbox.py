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

    # real files written by mail tools: (input, expected output) by fixture name
    real_fixtures = {}
    for name in ('git-format-patch', 'python-mailbox', 'formail', 'mutt-attachment', 'dovecot'):
        with open(os.path.join(THIS_DIR, os.pardir, f'tests/fixtures/generic/mbox--{name}.out'), 'r', encoding='utf-8') as f:
            fixture_in = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, f'tests/fixtures/generic/mbox--{name}.json'), 'r', encoding='utf-8') as f:
            real_fixtures[name] = (fixture_in, json.loads(f.read()))

    def test_real_mailboxes(self):
        """
        Test mailboxes written by git format-patch, Python's mailbox module, formail, Mutt and Dovecot
        """
        for name, (data, expected) in self.real_fixtures.items():
            with self.subTest(fixture=name):
                result = jc.parse('mbox', data, quiet=True)
                self.assertEqual(2, len(result))
                self.assertEqual(expected, result)

    def test_unquoted_from_lines_in_body(self):
        """
        Test that body lines starting with 'From ' without a date do not start a message,
        as git format-patch and Mutt do not quote them
        """
        git_data = self.real_fixtures['git-format-patch'][0]
        result = jc.parse('mbox', git_data, quiet=True)
        self.assertTrue(result[1]['body'].startswith('From the body: this line starts with From.\n'))

        mutt_data = self.real_fixtures['mutt-attachment'][0]
        result = jc.parse('mbox', mutt_data, quiet=True)
        self.assertIn('\nFrom the data team.\n', result[0]['body'])
        self.assertEqual(['Data export', 'Follow-up'], [x['subject'] for x in result])

    def test_space_before_header_colon(self):
        """
        Test that whitespace before a header's colon (obsolete RFC 5322 syntax) is not part of the name
        """
        data = 'From a Mon Jan  1 00:00:00 2024\nSubject : old style\nX-Tab\t: tab\n\nbody\n'
        record, = jc.parse('mbox', data, quiet=True)
        self.assertEqual('old style', record['subject'])
        self.assertEqual([{'name': 'subject', 'value': 'old style'}, {'name': 'x-tab', 'value': 'tab'}],
                         record['headers'])

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/mbox--apple-mail.out'), 'r', encoding='utf-8') as f:
        apple_mail = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/mbox--apple-mail.json'), 'r', encoding='utf-8') as f:
        apple_mail_json = json.loads(f.read())

    def test_apple_mail(self):
        """
        Test an Apple Mail export: a display name in the envelope sender, header values that start on a
        continuation line, forged Content-Length headers, malformed Date headers, and a body line
        that starts with 'From ' after an empty line
        """
        result = jc.parse('mbox', self.apple_mail, quiet=True)
        self.assertEqual(self.apple_mail_json, result)
        self.assertEqual(4, len(result))
        self.assertEqual('<MSGID0001@mail.example.org>', result[0]['message_id'])
        self.assertEqual('by 2001:db8::1 with SMTP id h11csp388520imi; Mon, 16 Nov 2026 11:09:50 -0800 (PST)',
                         result[0]['headers'][1]['value'])
        self.assertTrue(result[1]['envelope_sender'].endswith(' <news@mail.example.net>'))
        self.assertEqual('Mon Nov 16 18:16:36 2026', result[1]['envelope_date'])
        self.assertIn('\nFrom the example service team.\n', result[2]['body'])
        self.assertEqual([None, None], [result[1]['date_epoch_utc'], result[3]['date_epoch_utc']])

    def test_decoded_headers(self):
        """
        Test that RFC 2047 encoded words in Subject, From and To are decoded in the _decoded fields
        """
        cases = (
            ('=?UTF-8?B?WW91ciB3ZWVrbHkgc3VtbWFyeSDinJM=?=', 'Your weekly summary \u2713'),
            ('=?ISO-8859-1?Q?Caf=E9?= menu', 'Caf\u00e9 menu'),
            ('=?utf-8?q?caf=C3=A9?= =?utf-8?q?_au_lait?=', 'caf\u00e9 au lait'),
            ('Re: =?UTF-8?B?w6l0w6k=?= plans', 'Re: \u00e9t\u00e9 plans'),
            ('=?UTF-8?B?w6k?=', '\u00e9'),
            ('=?UTF-8*en?Q?hello?=', 'hello'),
            ('"=?UTF-8?B?Sm9zw6k=?=" <jose@example.com>', '"Jos\u00e9" <jose@example.com>'),
            ('=?UTF-8?Q?bad=FF?=', 'bad\ufffd'),
            # left as written: unknown charset, a codec that is not a text encoding, invalid base64
            ('=?unknown-8bit?Q?x=FF?=', '=?unknown-8bit?Q?x=FF?='),
            ('=?zip?B?eJzLSM3JyQcABiwCFQ==?=', '=?zip?B?eJzLSM3JyQcABiwCFQ==?='),
            ('=?UTF-8?B?!!!?=', '=?UTF-8?B?!!!?='),
            ('plain text', 'plain text'),
        )
        for value, expected in cases:
            with self.subTest(value=value):
                data = 'From a Mon Jan  1 00:00:00 2024\nSubject: ' + value + '\n\nbody\n'
                record, = jc.parse('mbox', data, quiet=True)
                self.assertEqual(value, record['subject'])
                self.assertEqual(expected, record['subject_decoded'])

        record, = jc.parse('mbox', 'From a Mon Jan  1 00:00:00 2024\n\nbody\n', quiet=True)
        self.assertEqual([None, None, None], [record['subject_decoded'], record['from_decoded'], record['to_decoded']])

        raw, = jc.parse('mbox', 'From a Mon Jan  1 00:00:00 2024\nSubject: x\n\nbody\n', raw=True, quiet=True)
        self.assertNotIn('subject_decoded', raw)

        apple = jc.parse('mbox', self.apple_mail, quiet=True)
        self.assertEqual(['Your weekly summary \u2713', 'Your monthly newsletter', 'Account notice', 'Order update'],
                         [x['subject_decoded'] for x in apple])

    def test_header_value_whitespace(self):
        """
        Test that leading and trailing whitespace is removed from header values and decoded fields,
        but kept in raw output
        """
        data = ('From a Mon Jan  1 00:00:00 2024\nSubject: padded \t \nTo:  user@example.com  \n'
                'X-Keywords:                    \nFrom: =?UTF-8?Q?Jos=C3=A9_?= <jose@example.com>\n\nbody\n')
        record, = jc.parse('mbox', data, quiet=True)
        self.assertEqual('padded', record['subject'])
        self.assertEqual('user@example.com', record['to'])
        self.assertEqual('', record['headers'][2]['value'])
        self.assertEqual('Jos\u00e9  <jose@example.com>', record['from_decoded'])

        encoded_space, = jc.parse('mbox', 'From a Mon Jan  1 00:00:00 2024\nSubject: =?UTF-8?Q?trailing_?=\n\nb\n', quiet=True)
        self.assertEqual('trailing', encoded_space['subject_decoded'])

        # raw output keeps the value as written after the separator
        raw, = jc.parse('mbox', data, raw=True, quiet=True)
        self.assertEqual('padded \t ', raw['subject'])
        self.assertEqual('user@example.com  ', raw['to'])
        self.assertEqual('padded \t ', raw['headers'][0]['value'])

    def test_header_value_on_continuation_line(self):
        """
        Test that a header value that starts on a continuation line has no leading whitespace,
        except in raw output
        """
        data = 'From a Mon Jan  1 00:00:00 2024\nMessage-ID:\n <id@example.com>\nX-Report:\n\tA:1;\n B:2\n\nbody\n'
        record, = jc.parse('mbox', data, quiet=True)
        self.assertEqual('<id@example.com>', record['message_id'])
        self.assertEqual('A:1; B:2', record['headers'][1]['value'])

        raw, = jc.parse('mbox', data, raw=True, quiet=True)
        self.assertEqual('\n <id@example.com>', raw['message_id'])
        self.assertEqual('\n\tA:1;\n B:2', raw['headers'][1]['value'])

    def test_envelope_lines(self):
        """
        Test which 'From ' lines start a message after an empty line
        """
        envelopes = (
            'From MAILER-DAEMON Mon Nov 30 00:49:11 2026',
            'From sender@example.com  Mon Nov 30 00:49:11 2026',
            'From aeb6e324cb1201e0947c0a7c8f7b119fe5c36691 Mon Sep 17 00:00:00 2001',
            'From - Tue Jan  2 12:00:00 UTC 2024',
            'From sender Tue Jan  2 13:00:00 +0100 2024',
            'From sender Tue Jan  2 13:00:00 2024 +0100',
            'From user Tue Jan  2 12:00 2024 remote from host',
            'From """  \u039e Example \u039e """  <news@example.net> Mon Nov 16 18:16:36 2026',
        )
        not_envelopes = (
            'From the data team.',
            'From now on the meeting is at 10.',
            'From - unknown',
            'From x Tue Jan  2 12:00:00 20245',
            'From the meeting on Mon Nov 16 18:16:36 2026 we learned a lot',
        )
        for line in envelopes + not_envelopes:
            with self.subTest(line=line):
                data = 'From a Mon Jan  1 00:00:00 2024\n\nbody\n\n' + line + '\n\nmore\n'
                expected = 2 if line in envelopes else 1
                self.assertEqual(expected, len(jc.parse('mbox', data, quiet=True)))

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
                'From - Fri Jan  2 00:00:00 1970\r\n\r\n>From last')
        first, last = jc.parse('mbox', text, raw=True)
        self.assertEqual(first['subject'], 'one\n\ttwo')
        self.assertEqual(jc.parse('mbox', text)[0]['subject'], 'one two')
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
                text = newline.join(['From - Thu Jan  1 00:00:00 1970', '', 'body', '', '', ''])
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
                record, = jc.parse('mbox', 'From - Thu Jan  1 00:00:00 1970\nDate: 1 Jan 1970 00:00 ' + suffix)
                self.assertEqual(record['date_epoch_utc'], 0)

    def test_long_dates(self):
        """Preserve oversized dates verbatim and skip the derived timestamps."""
        date = ' '.join(['unrecognized date'] * 20)
        envelope_date = 'Tue Jan  2 13:00:00 2024 remote from ' + 'x' * 128
        record, = jc.parse('mbox', 'From sender ' + envelope_date + '\nDate: ' + date + '\n\n')
        self.assertEqual(record['date'], date)
        self.assertEqual(record['envelope_date'], envelope_date)
        for key in ('date_epoch_utc', 'envelope_date_epoch', 'envelope_date_epoch_utc'):
            self.assertIsNone(record[key])
