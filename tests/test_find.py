import os
import unittest
import json
import jc.parsers.find

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/find.out'), 'r', encoding='utf-8') as f:
        centos_7_7_find = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/find.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_find = f.read()

    #output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/find.json'), 'r', encoding='utf-8') as f:
        centos_7_7_find_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/find.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_find_json = json.loads(f.read())

    def test_find_line_separators(self):
        """
        Test 'find' with line-break characters other than LF in a file name
        """
        data = './a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n./b\n'
        result = jc.parsers.find.parse(data, quiet=True)
        self.assertEqual(result[0]['node'], 'a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['node'], 'b')

    def test_find_print0(self):
        """Test find -print0 with a newline in a file name."""
        data = './one\0./two\nlines\0'
        self.assertEqual(jc.parsers.find.parse(data, raw=True, quiet=True), ['./one', './two\nlines'])
        self.assertEqual(jc.parsers.find.parse(data, quiet=True), [
            {'path': '.', 'node': 'one'},
            {'path': '.', 'node': 'two\nlines'}
        ])

    def test_find_nodata(self):
        """
        Test 'find' with no data
        """
        self.assertEqual(jc.parsers.find.parse('', quiet=True), [])

    def test_find_centos_7_7(self):
        """
        Test 'find' on Centos 7.7
        """
        self.assertEqual(jc.parsers.find.parse(self.centos_7_7_find, quiet=True), self.centos_7_7_find_json)

    def test_find_ubuntu_18_4(self):
        """
        Test 'find' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.find.parse(self.ubuntu_18_4_find, quiet=True), self.ubuntu_18_4_find_json)
    def test_find_no_slash(self):
        """
        Test 'find' with lines that have no slash
        """
        self.assertEqual(jc.parsers.find.parse('file.txt\n.\n./\n./a/b\n/etc\n', quiet=True), [
            {'path': None, 'node': 'file.txt'},
            {'path': None, 'node': '.'},
            {'path': '.', 'node': None},
            {'path': './a', 'node': 'b'},
            {'path': None, 'node': 'etc'}
        ])


    def test_find_ls(self):
        """
        Test 'find . -ls' with GNU find on Ubuntu 24.04
        """
        path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/find-ls')
        with open(path + '.out', 'r', encoding='utf-8') as f:
            data = f.read()
        with open(path + '.json', 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())

        self.assertEqual(jc.parsers.find.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.find.parse(data, raw=True, quiet=True), data.splitlines())

    def test_find_ls_not_escaped(self):
        """
        Test 'find . -ls' output with names that are printed as they are. The
        text is from bfs 4.1.1, which does not escape them
        """
        data = (
            '  2605315      4 drwxr-xr-x   3 root     root         4096 Dec 30 19:55 .\n'
            '  2605317      0 -rw-r--r--   1 root     root            0 Dec 30 19:55 ./new\n'
            'line\n'
            '  2605319      0 -rw-r--r--   1 root     root            0 Dec 30 19:55 ./back\\nslash\n'
            '  2605320      0 lrwxrwxrwx   1 root     root            3 Dec 30 19:55 ./link -> a b\n'
        )
        result = jc.parsers.find.parse(data, quiet=True)
        self.assertEqual([entry['node'] for entry in result], ['.', 'new\nline', 'back\\nslash', 'link'])
        self.assertEqual(result[3]['link_to'], 'a b')

    def test_find_ls_errors_and_group_with_spaces(self):
        """
        Test 'find -ls' output with an error message and a group name with spaces
        """
        data = (
            "find: './private': Permission denied\n"
            '  2605316      8 -rw-r--r--   1 CORP\\\\jdoe CORP\\\\domain users     5012 Dec 30 19:55 ./a\\ b\n'
        ).replace('\\\\', '\\')
        result = jc.parsers.find.parse(data, quiet=True)
        self.assertEqual(result[0], {'path': None, 'node': None, 'error': "find: './private': Permission denied"})
        self.assertEqual(result[1]['owner'], 'CORP\\jdoe')
        self.assertEqual(result[1]['group'], 'CORP\\domain users')
        self.assertEqual((result[1]['size'], result[1]['node']), (5012, 'a b'))

    def test_find_names_like_ls(self):
        """
        Test that plain 'find' output is not read as 'find -ls' output
        """
        line = '1 4 -rw-r--r-- 1 root root 0 Dec 30 19:55 a'
        self.assertEqual(jc.parsers.find.parse(f'./dir\n./dir/{line}\n', quiet=True), [
            {'path': '.', 'node': 'dir'}, {'path': './dir', 'node': line}
        ])

    def test_find_ls_bsd_day_first(self):
        """
        Test 'find -ls' of FreeBSD's find (on Chimera Linux), which does not
        escape names, and prints the day first
        """
        data = (
            '234883791        0 drwxr-xr-x    2 root     root           17 30 Dec 21:19 /t/sp ace\n'
            '218158737        8 -rw-r--r--    1 root     root            2 30 Dec 21:19 /t/new\n'
            'line\n'
            '218158739        0 lrwxrwxrwx    1 root     root            1 30 Dec 21:19 /t/lnk -> a\n'
            '218158743        0 -rw-r--r--    1 root     root            0  2 Jan  2020 /t/old\n'
        )
        result = jc.parsers.find.parse(data, quiet=True)
        self.assertEqual([(x['path'], x['node'], x.get('link_to')) for x in result], [
            ('/t', 'sp ace', None), ('/t', 'new\nline', None), ('/t', 'lnk', 'a'), ('/t', 'old', None)
        ])
        self.assertEqual([(x['size'], x['date']) for x in result], [
            (17, '30 Dec 21:19'), (2, '30 Dec 21:19'), (1, '30 Dec 21:19'), (0, '2 Jan 2020')
        ])

    def test_find_ls_macos_devices(self):
        """
        Test 'find -ls' on macOS 26.7.3, which prints a device number as one
        hex value
        """
        data = (
            '56938200        0 lrwxr-xr-x    1 joeuser          staff                  10 Dec 30 14:10 t/lnk -> two  words\n'
            '   336        0 crw-rw-rw-    1 root             wheel            0x3000002 Dec 30 14:10 /dev/null\n'
            '   625        0 brw-r-----    1 root             operator         0x1000005 Nov 23 19:00 /dev/disk0\n'
        )
        result = jc.parsers.find.parse(data, quiet=True)
        self.assertEqual([(x['node'], x.get('link_to')) for x in result], [('lnk', 'two  words'), ('null', None), ('disk0', None)])
        self.assertEqual([(x.get('size'), x.get('major_number'), x.get('minor_number')) for x in result],
                         [(10, None, None), (None, 3, 2), (None, 1, 5)])


if __name__ == '__main__':
    unittest.main()