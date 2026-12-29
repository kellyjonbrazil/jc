import os
import unittest
import json
import jc.parsers.hash
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/hash.out'), 'r', encoding='utf-8') as f:
        centos_7_7_hash = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/hash-blanks-in-commands.out'), 'r', encoding='utf-8') as f:
        generic_hash_blanks_in_commands = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/hash.json'), 'r', encoding='utf-8') as f:
        centos_7_7_hash_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/hash-blanks-in-commands.json'), 'r', encoding='utf-8') as f:
        generic_hash_blanks_in_commands_json = json.loads(f.read())


    def test_hash_line_separators(self):
        """
        Test 'hash' with line-break characters other than LF in a command path
        """
        data = 'hits\tcommand\n   2\t/usr/bin/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n   1\t/usr/bin/ls\n'
        result = jc.parsers.hash.parse(data, quiet=True)
        self.assertEqual(result[0]['command'], '/usr/bin/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['command'], '/usr/bin/ls')

    def test_hash_blanks_in_commands(self):
        """
        Test 'hash' with command paths that start or end with blanks. The
        hits and the command are separated by a single tab.
        """
        self.assertEqual(jc.parsers.hash.parse(self.generic_hash_blanks_in_commands, quiet=True), self.generic_hash_blanks_in_commands_json)

    def test_hash_nodata(self):
        """
        Test 'hash' parser with no data
        """
        self.assertEqual(jc.parsers.hash.parse('', quiet=True), [])

    def test_hash_empty_table(self):
        """
        Test bash 'hash' with an empty hash table (bash 4.1.2 and 5.3.9), also
        with a translated message
        """
        self.assertEqual(jc.parsers.hash.parse('hash: hash table empty\n', quiet=True), [])
        self.assertEqual(jc.parsers.hash.parse('hash : table de hachage vide\n', quiet=True), [])

    def test_hash_translated_header(self):
        """
        Test bash 'hash' with a translated header line (nl and vi)
        """
        expected = [{'hits': 2, 'command': '/usr/bin/ls'}, {'hits': 1, 'command': '/usr/bin/cat'}]
        for header in ('treffers commando', 'g\u1ee3i \u00fd\tl\u1ec7nh'):
            data = header + '\n   2\t/usr/bin/ls\n   1\t/usr/bin/cat\n'
            self.assertEqual(jc.parsers.hash.parse(data, quiet=True), expected)

    def test_hash_other_forms(self):
        """
        Test 'hash' in dash, BusyBox ash, zsh, ksh93 and mksh, and bash
        'hash -l' and 'hash -t', which are not supported and raise an error
        """
        forms = [
            # dash and BusyBox ash
            '/usr/bin/sort\n/usr/bin/cat\n/usr/bin/uname\n/usr/bin/ls\n',
            '/usr/bin/ls\n',
            # zsh, ksh93 and mksh
            'cat=/usr/bin/cat\nls=/usr/bin/ls\nsort=/usr/bin/sort\nuname=/usr/bin/uname\n',
            'ls=/usr/bin/ls\n',
            # bash hash -l
            'builtin hash -p /usr/bin/ls ls\nbuiltin hash -p /usr/bin/cat cat\n',
            # bash hash -t with one and with two names
            '/usr/bin/ls\n',
            'ls\t/usr/bin/ls\ncat\t/usr/bin/cat\n',
        ]
        for data in forms:
            with self.assertRaisesRegex(ParseError, 'Only `hash` without options in bash'):
                jc.parsers.hash.parse(data, quiet=True)

            with self.assertRaisesRegex(ParseError, 'Only `hash` without options in bash'):
                jc.parsers.hash.parse(data, raw=True, quiet=True)

    def test_hash_centos_7_7(self):
        """
        Test 'hash' on Centos 7.7
        """
        self.assertEqual(jc.parsers.hash.parse(self.centos_7_7_hash, quiet=True), self.centos_7_7_hash_json)


if __name__ == '__main__':
    unittest.main()
