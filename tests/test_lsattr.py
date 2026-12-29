import os
import json
import unittest
import jc.parsers.lsattr
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr-error.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_error = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr-R.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_R = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr-spaces.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_spaces = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsattr-e2fsprogs-1.47.out'), 'r', encoding='utf-8') as f:
        generic_lsattr_e2fsprogs_1_47 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsattr-e2fsprogs-1.44.out'), 'r', encoding='utf-8') as f:
        generic_lsattr_e2fsprogs_1_44 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsattr-e2fsprogs-1.42.out'), 'r', encoding='utf-8') as f:
        generic_lsattr_e2fsprogs_1_42 = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr-error.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_error_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr-R.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_R_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/lsattr-spaces.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_lsattr_spaces_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsattr-e2fsprogs-1.47.json'), 'r', encoding='utf-8') as f:
        generic_lsattr_e2fsprogs_1_47_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsattr-e2fsprogs-1.44.json'), 'r', encoding='utf-8') as f:
        generic_lsattr_e2fsprogs_1_44_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsattr-e2fsprogs-1.42.json'), 'r', encoding='utf-8') as f:
        generic_lsattr_e2fsprogs_1_42_json = json.loads(f.read())

    def test_lsattr_line_separators(self):
        """
        Test 'lsattr' with line-break characters other than LF in a file name
        """
        data = '---------------C------ ./a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n--------------e---x--m ./dax file\n'
        result = jc.parsers.lsattr.parse(data, quiet=True)
        self.assertEqual(result[0]['file'], './a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['file'], './dax file')

    def test_lsattr_nodata(self):
        """
        Test 'lsattr' with no data
        """
        self.assertEqual(jc.parsers.lsattr.parse('', quiet=True), [])

    def test_lsattr_error(self):
        """
        Test 'lsattr' with permission error
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.ubuntu_20_4_lsattr_error, quiet=True), self.ubuntu_20_4_lsattr_error_json)

    def test_lsattr_R_ubuntu_20_4(self):
        """
        Test 'sudo lsattr -R' on Ubuntu 20.4
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.ubuntu_20_4_lsattr_R, quiet=True), self.ubuntu_20_4_lsattr_R_json)

    def test_lsattr_ubuntu_20_4(self):
        """
        Test 'sudo lsattr' on Ubuntu 20.4
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.ubuntu_20_4_lsattr, quiet=True), self.ubuntu_20_4_lsattr_json)

    def test_lsattr_spaces(self):
        """
        Test 'lsattr' with filenames containing spaces
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.ubuntu_20_4_lsattr_spaces, quiet=True), self.ubuntu_20_4_lsattr_spaces_json)

    def test_lsattr_e2fsprogs_1_47(self):
        """
        Test 'lsattr' with 22-character attribute field (e2fsprogs 1.47+)
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.generic_lsattr_e2fsprogs_1_47, quiet=True), self.generic_lsattr_e2fsprogs_1_47_json)

    def test_lsattr_e2fsprogs_1_44(self):
        """
        Test 'lsattr' with 18-character attribute field (e2fsprogs 1.44)
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.generic_lsattr_e2fsprogs_1_44, quiet=True), self.generic_lsattr_e2fsprogs_1_44_json)

    def test_lsattr_e2fsprogs_1_42(self):
        """
        Test 'lsattr' with 16-character attribute field (e2fsprogs 1.42)
        """
        self.assertEqual(jc.parsers.lsattr.parse(self.generic_lsattr_e2fsprogs_1_42, quiet=True), self.generic_lsattr_e2fsprogs_1_42_json)

    def test_lsattr_short_attribute_field(self):
        """
        Test 'lsattr' with 13-character attribute field (old e2fsprogs) and
        with the huge file letter of e2fsprogs 1.42
        """
        data = '----i-------- /etc/ld.so.preload\n-------------eh- ./huge file\n'
        expected = [
            {'file': '/etc/ld.so.preload', 'immutable': True},
            {'file': './huge file', 'extents': True}
        ]
        self.assertEqual(jc.parsers.lsattr.parse(data, quiet=True), expected)

    def test_lsattr_unsupported_options(self):
        """
        Test 'lsattr -l' and 'lsattr -p' (e2fsprogs 1.44.1), 'lsattr -v' and
        'lsattr -pv' (e2fsprogs 1.47.3), which are not supported and raise an error
        """
        unsupported = (
            'f1                           No_Dump\n'
            'sub/f2                       ---\n'
            'file with spaces.txt         ---\n',

            '    0 ------d----------- f1\n'
            '    0 ------------------ sub/f2\n'
            '    0 ------------------ file with spaces.txt\n',

            '2924383783 ---------------------- f1\n'
            '1501001873 ---------------------- f2\n',

            '    0 2924383783 ---------------------- f1\n'
            '    0 1501001873 ---------------------- f2\n',

            'lsattr: Operation not supported While reading flags on /proc/1/fd\n'
            'f1                           No_Dump\n'
        )
        for data in unsupported:
            with self.assertRaisesRegex(ParseError, 'Only the default `lsattr` output is supported'):
                jc.parsers.lsattr.parse(data, quiet=True)

            with self.assertRaisesRegex(ParseError, 'Only the default `lsattr` output is supported'):
                jc.parsers.lsattr.parse(data, raw=True, quiet=True)


if __name__ == '__main__':
    unittest.main()