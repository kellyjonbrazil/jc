import os
import json
import unittest
import jc.parsers.du

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    def test_du_filename_whitespace(self):
        names = [' leading.txt', 'trailing.txt ', '\u00a0report.txt',
                 'name\twith\ttabs', 'plain.txt']
        data = ''.join('5\t' + name + '\n' for name in names)
        for raw in (False, True):
            with self.subTest(raw=raw):
                result = jc.parsers.du.parse(data, raw=raw, quiet=True)
                expected_size = '5' if raw else 5
                self.assertEqual(result, [
                    {'size': expected_size, 'name': name} for name in names
                ])

    def test_du_space_separated_input(self):
        self.assertEqual(
            jc.parsers.du.parse('5 name with spaces\n', quiet=True),
            [{'size': 5, 'name': 'name with spaces'}]
        )

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/du.out'), 'r', encoding='utf-8') as f:
        centos_7_7_du = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/du.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_du = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/du.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_du = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/du.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_du = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/du.json'), 'r', encoding='utf-8') as f:
        centos_7_7_du_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/du.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_du_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/du.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_du_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/du.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_du_json = json.loads(f.read())


    def test_du_line_separators(self):
        """
        Test 'du' with line-break characters other than LF in a file name
        """
        data = '134164\t/usr/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n43188\t/usr/sbin\n'
        result = jc.parsers.du.parse(data, quiet=True)
        self.assertEqual(result[0]['name'], '/usr/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['name'], '/usr/sbin')

    def test_du_nodata(self):
        """
        Test 'du' with no data
        """
        self.assertEqual(jc.parsers.du.parse('', quiet=True), [])

    def test_du_centos_7_7(self):
        """
        Test 'du' on Centos 7.7
        """
        self.assertEqual(jc.parsers.du.parse(self.centos_7_7_du, quiet=True), self.centos_7_7_du_json)

    def test_du_ubuntu_18_4(self):
        """
        Test 'du' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.du.parse(self.ubuntu_18_4_du, quiet=True), self.ubuntu_18_4_du_json)

    def test_du_osx_10_11_6(self):
        """
        Test 'du' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.du.parse(self.osx_10_11_6_du, quiet=True), self.osx_10_11_6_du_json)

    def test_du_osx_10_14_6(self):
        """
        Test 'du' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.du.parse(self.osx_10_14_6_du, quiet=True), self.osx_10_14_6_du_json)

    def test_du_null_terminated(self):
        data = '4\t./a b\0' '8\t./new\nline\0'
        self.assertEqual(jc.parsers.du.parse(data, quiet=True), [
            {'size': 4, 'name': './a b'},
            {'size': 8, 'name': './new\nline'}
        ])

    def test_du_h_time(self):
        """
        Test 'du -h --time' on Ubuntu 24.04
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/du-h-time.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/du-h-time.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.du.parse(data, quiet=True), expected)

    def test_du_time_full_iso(self):
        """
        Test 'du -a --time --time-style=full-iso' on Ubuntu 24.04
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/du-time-full-iso.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/du-time-full-iso.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.du.parse(data, quiet=True), expected)

    def test_du_time_raw(self):
        """
        Test 'du -h --time --time-style=iso' with raw output
        """
        self.assertEqual(
            jc.parsers.du.parse('12K\t2026-12-19\t./gzip\n', raw=True, quiet=True),
            [{'size': '12K', 'date': '2026-12-19', 'name': './gzip'}]
        )

    def test_du_units(self):
        """
        Test 'du' with the units of -h, --si and --block-size, and with bytes in the same listing
        """
        for size, size_bytes in {
            '12K': 12288, '1.5M': 1572864, '1,5M': 1572864, '1,234K': 1263616, '0B': 0, '512B': 512,
            '4.1k': 4100, '4MB': 4000000, '4kB': 4000, '4MiB': 4194304, '2T': 2199023255552
        }.items():
            result = jc.parsers.du.parse(f'{size}\t./a\n100\t./b\n', quiet=True)
            self.assertEqual(result[0]['size_bytes'], size_bytes)
            self.assertEqual(result[1], {'size': 100, 'size_bytes': 100, 'name': './b'})

    def test_du_decimal_comma(self):
        """
        Test 'du -h' in a locale with a decimal comma
        """
        self.assertEqual(jc.parsers.du.parse('1,2G\t./toolchains\n4,0K\t./tmp\n', quiet=True), [
            {'size': 1, 'size_bytes': 1288490188, 'name': './toolchains'},
            {'size': 4, 'size_bytes': 4096, 'name': './tmp'}
        ])

    def test_du_time_lines_without_date(self):
        """
        Test 'du -c --time' of uutils (Ubuntu 25.10), which prints the total without a date, and a
        file name with a newline
        """
        data = '4\t2026-12-31 09:01\t/w/a\n4\t2026-12-31 09:01\t/w\n8\ttotal\n'
        result = jc.parsers.du.parse(data, raw=True, quiet=True)
        self.assertEqual(result, [
            {'size': '4', 'date': '2026-12-31 09:01', 'name': '/w/a'},
            {'size': '4', 'date': '2026-12-31 09:01', 'name': '/w'},
            {'size': '8', 'name': 'total'}
        ])

        data = '0\t2026-12-31 09:01\t/nl/n\nl\n0\t2026-12-31 09:01\t/nl\n'
        result = jc.parsers.du.parse(data, raw=True, quiet=True)
        self.assertEqual([x.get('name') for x in result], ['/nl/n', None, '/nl'])

    def test_du_name_with_date_and_tab(self):
        """
        Test 'du' with a file name that starts with a date and a tab, in a listing without dates
        """
        data = '4\t2026-12-19\tnotes\n8\t.\n'
        self.assertEqual(jc.parsers.du.parse(data, quiet=True), [
            {'size': 4, 'name': '2026-12-19\tnotes'},
            {'size': 8, 'name': '.'}
        ])


if __name__ == '__main__':
    unittest.main()
