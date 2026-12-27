import os
import json
import unittest
import jc.parsers.history

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/history.out'), 'r', encoding='utf-8') as f:
        centos_7_7_history = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/history.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_history = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/history-bash5-multiline.out'), 'r', encoding='utf-8') as f:
        generic_history_bash5_multiline = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/history.json'), 'r', encoding='utf-8') as f:
        centos_7_7_history_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/history.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_history_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/history-bash5-multiline.json'), 'r', encoding='utf-8') as f:
        generic_history_bash5_multiline_json = json.loads(f.read())


    def test_history_line_separators(self):
        """
        Test 'history' with line-break characters other than LF in a command
        """
        data = '    1  echo a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n    2  ls\n'
        result = jc.parsers.history.parse(data, quiet=True)
        self.assertEqual(result[0]['command'], 'echo a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['command'], 'ls')

    def test_history_modified_entry_marker(self):
        """
        Test 'history' with the '*' marker bash prints after a modified entry number
        """
        result = jc.parsers.history.parse('    1  ls\n    2* echo x\n', quiet=True)
        self.assertEqual(result, [{'line': 1, 'command': 'ls'}, {'line': 2, 'command': 'echo x'}])

    def test_history_multiline_numbered_continuation(self):
        """
        Test 'history' where a continuation line looks like a numbered entry
        """
        data = ('    1  echo one\n'
                '    2  for i in 1 2; do\n'
                '  echo $i\n'
                'done\n'
                '    3  chmod 600 x\n'
                '    4  printf "%s\\n" "a\n'
                '2  b"\n'
                '    5  ls\n'
                '    6  history\n')
        expected = {
            '1': 'echo one',
            '2': 'b"',
            '3': 'chmod 600 x',
            '4': 'printf "%s\\n" "a',
            '5': 'ls',
            '6': 'history'
        }
        self.assertEqual(jc.parsers.history.parse(data, raw=True, quiet=True), expected)

    def test_history_leading_unnumbered_line(self):
        """
        Test 'history' with an unnumbered line before the first entry
        """
        result = jc.parsers.history.parse('done\n    1  ls\n', quiet=True)
        self.assertEqual(result, [{'line': 1, 'command': 'ls'}])

    def test_history_nodata(self):
        """
        Test 'history' with no data
        """
        self.assertEqual(jc.parsers.history.parse('', quiet=True), [])

    def test_history_centos_7_7(self):
        """
        Test 'history' on Centos 7.7
        """
        self.assertEqual(jc.parsers.history.parse(self.centos_7_7_history, quiet=True), self.centos_7_7_history_json)

    def test_history_ubuntu_18_4(self):
        """
        Test 'history' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.history.parse(self.ubuntu_18_4_history, quiet=True), self.ubuntu_18_4_history_json)

    def test_history_bash5_multiline(self):
        """
        Test 'history' on bash 5.3 with multi-line commands
        """
        self.assertEqual(jc.parsers.history.parse(self.generic_history_bash5_multiline, quiet=True), self.generic_history_bash5_multiline_json)


if __name__ == '__main__':
    unittest.main()
