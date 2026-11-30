import os
import unittest
from unittest import mock
import jc
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    fixtures = {}
    for name in ('two-messages', 'mutt', 'git-format-patch', 'python-mailbox', 'formail',
                 'mutt-attachment', 'dovecot', 'apple-mail'):
        with open(os.path.join(THIS_DIR, os.pardir, f'tests/fixtures/generic/mbox--{name}.out'), 'r', encoding='utf-8') as f:
            fixtures[name] = f.read()

    def assertSameAsMbox(self, data, raw=False):
        """Streaming output matches the mbox parser for split('\\n') and file-style lines"""
        expected = jc.parse('mbox', data, raw=raw, quiet=True)
        for lines in (data.split('\n'), data.splitlines(keepends=True)):
            self.assertEqual(expected, list(jc.parse('mbox_s', lines, raw=raw, quiet=True)))

    def test_mbox_s_nodata(self):
        """
        Test 'mbox_s' with no data
        """
        self.assertEqual([], list(jc.parse('mbox_s', [], quiet=True)))
        self.assertEqual([], list(jc.parse('mbox_s', [''], quiet=True)))

    def test_mbox_s_fixtures(self):
        """
        Test that 'mbox_s' gives the same messages as 'mbox' for all mbox fixtures
        """
        for name, data in self.fixtures.items():
            for raw in (False, True):
                with self.subTest(fixture=name, raw=raw):
                    self.assertSameAsMbox(data, raw=raw)

    def test_mbox_s_end_of_input(self):
        """
        Test the last message with no final newline, one newline, and an extra empty line
        """
        for ending in ('', '\n', '\n\n', '\n\n\n'):
            with self.subTest(ending=ending):
                self.assertSameAsMbox('From a Mon Jan  1 00:00:00 2024\nSubject: x\n\nbody' + ending)

    def test_mbox_s_crlf(self):
        """
        Test that CRLF line endings are kept in the body like the mbox parser keeps them
        """
        data = ('From a Mon Jan  1 00:00:00 2024\r\nSubject: one\r\n\ttwo\r\n\r\nline 1\r\n\r\n'
                'From b Mon Jan  1 00:00:00 2024\r\n\r\nline 2\r\n')
        self.assertSameAsMbox(data)
        result = list(jc.parse('mbox_s', data.split('\n'), quiet=True))
        self.assertEqual(['line 1\r\n', 'line 2\r\n'], [x['body'] for x in result])

    def test_mbox_s_lazy(self):
        """
        Test that a message is returned soon after the next envelope line is read, not at the end of the input
        """
        read = []
        all_lines = self.fixtures['formail'].splitlines(keepends=True)

        def lines():
            for line in all_lines:
                read.append(line)
                yield line

        result = jc.parse('mbox_s', lines(), quiet=True)
        first = next(result)
        self.assertEqual('Your invoice', first['subject'])
        # one line of look-ahead: the envelope line and the line after it
        self.assertTrue(read[-2].startswith('From news@example.net'))
        self.assertLess(len(read), len(all_lines))

    def test_mbox_s_ignore_exceptions(self):
        """
        Test that a line that is not a string gives an error object when it is read, and parsing continues
        """
        data = self.fixtures['formail'].splitlines(keepends=True)
        data.insert(3, 42)
        result = list(jc.parse('mbox_s', data, quiet=True, ignore_exceptions=True))
        self.assertEqual([False, True, True], [x['_jc_meta']['success'] for x in result])
        self.assertEqual(['Your invoice', 'Newsletter'], [x['subject'] for x in result if x['_jc_meta']['success']])

    def test_mbox_s_message_error(self):
        """
        Test that an error while building a message raises, or gives an error object with ignore_exceptions
        """
        data = self.fixtures['formail'].splitlines(keepends=True)
        original = jc.parsers.mbox._parse_message

        def failing(lines):
            if lines[0].startswith('From billing@'):
                raise ParseError('bad message')
            return original(lines)

        with mock.patch('jc.parsers.mbox._parse_message', failing):
            with self.assertRaises(ParseError):
                list(jc.parse('mbox_s', data, quiet=True))

            result = list(jc.parse('mbox_s', data, quiet=True, ignore_exceptions=True))

        self.assertEqual(False, result[0]['_jc_meta']['success'])
        self.assertEqual('From billing@example.com  Mon Nov 30 00:49:11 2026', result[0]['_jc_meta']['line'])
        self.assertEqual('Newsletter', result[1]['subject'])

    def test_mbox_s_not_iterable(self):
        """
        Test that input that is a string instead of lines raises TypeError
        """
        with self.assertRaises(TypeError):
            list(jc.parse('mbox_s', 'From a Mon Jan  1 00:00:00 2024\n', quiet=True))


if __name__ == '__main__':
    unittest.main()
