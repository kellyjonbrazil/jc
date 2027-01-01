import os
import json
import unittest
import jc.parsers.pip_show

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pip-show.out'), 'r', encoding='utf-8') as f:
        centos_7_7_pip_show = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/pip-show.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_pip_show = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/pip-show.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_pip_show = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/pip-show.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_pip_show = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pip-show-multiline-license.out'), 'r', encoding='utf-8') as f:
        generic_pip_show_multiline_license = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pip-show-multiline-license-first-blank.out'), 'r', encoding='utf-8') as f:
        generic_pip_show_multiline_license_first_blank = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/pip-show--files.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_pip_show_files = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/pip-show--files.out'), 'r', encoding='utf-8') as f:
        debian_12_pip_show_files = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pip-show.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pip_show_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/pip-show.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_pip_show_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/pip-show.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_pip_show_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/pip-show.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_pip_show_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pip-show-multiline-license.json'), 'r', encoding='utf-8') as f:
        generic_pip_show_multiline_license_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pip-show-multiline-license-first-blank.json'), 'r', encoding='utf-8') as f:
        generic_pip_show_multiline_license_first_blank_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/pip-show--files.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_pip_show_files_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/pip-show--files.json'), 'r', encoding='utf-8') as f:
        debian_12_pip_show_files_json = json.loads(f.read())

    def test_pip_show_nodata(self):
        """
        Test 'pip show' with no data
        """
        self.assertEqual(jc.parsers.pip_show.parse('', quiet=True), [])

    def test_pip_show_centos_7_7(self):
        """
        Test 'pip show' on Centos 7.7
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.centos_7_7_pip_show, quiet=True), self.centos_7_7_pip_show_json)

    def test_pip_show_ubuntu_18_4(self):
        """
        Test 'pip show' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.ubuntu_18_4_pip_show, quiet=True), self.ubuntu_18_4_pip_show_json)

    def test_pip_show_osx_10_11_6(self):
        """
        Test 'pip show' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.osx_10_11_6_pip_show, quiet=True), self.osx_10_11_6_pip_show_json)

    def test_pip_show_osx_10_14_6(self):
        """
        Test 'pip show' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.osx_10_14_6_pip_show, quiet=True), self.osx_10_14_6_pip_show_json)

    def test_pip_show_multiline_license(self):
        """
        Test 'pip show' with a multiline license
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.generic_pip_show_multiline_license, quiet=True), self.generic_pip_show_multiline_license_json)

    def test_pip_show_multiline_license_first_blank(self):
        """
        Test 'pip show' with a multiline license where the first line is blank
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.generic_pip_show_multiline_license_first_blank, quiet=True), self.generic_pip_show_multiline_license_first_blank_json)

    def test_pip_show_files_section(self):
        """
        Test 'pip show -f' output with a files section
        """
        data = """\
Name: jc
Version: 1.25.4
Summary: Converts the output of popular command-line tools and file-types to JSON.
Home-page: https://github.com/kellyjonbrazil/jc
Author: Kelly Brazil
Author-email: kelly@gmail.com
License: MIT
Location: /home/pi/.local/lib/python3.11/site-packages
Requires: Pygments, ruamel.yaml, xmltodict
Required-by: pypiwifi
Files:
  ../../../bin/jc
  jc-1.25.4.dist-info/RECORD
"""
        expected = [{
            'name': 'jc',
            'version': '1.25.4',
            'summary': 'Converts the output of popular command-line tools and file-types to JSON.',
            'home_page': 'https://github.com/kellyjonbrazil/jc',
            'author': 'Kelly Brazil',
            'author_email': 'kelly@gmail.com',
            'license': 'MIT',
            'location': '/home/pi/.local/lib/python3.11/site-packages',
            'requires': 'Pygments, ruamel.yaml, xmltodict',
            'required_by': 'pypiwifi',
            'files': ['../../../bin/jc', 'jc-1.25.4.dist-info/RECORD']
        }]
        self.assertEqual(jc.parsers.pip_show.parse(data, quiet=True), expected)

    def test_pip_show_files_section_with_following_field(self):
        """
        Test 'pip show -f' output when the files section is followed by a new field
        """
        data = """\
Name: jc
Files:
  ../../../bin/jc
  jc-1.25.4.dist-info/RECORD
Foo: bar
"""
        expected = [{
            'name': 'jc',
            'files': ['../../../bin/jc', 'jc-1.25.4.dist-info/RECORD'],
            'foo': 'bar'
        }]
        self.assertEqual(jc.parsers.pip_show.parse(data, quiet=True), expected)

    def test_pip_show_files_not_located_ubuntu_20_4(self):
        """
        Test 'pip show -f' on Ubuntu 20.04 when pip cannot locate installed-files.txt
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.ubuntu_20_4_pip_show_files, quiet=True), self.ubuntu_20_4_pip_show_files_json)

    def test_pip_show_files_not_located_debian_12(self):
        """
        Test 'pip show -f' on Debian 12 when pip cannot locate the files of the first package only
        """
        self.assertEqual(jc.parsers.pip_show.parse(self.debian_12_pip_show_files, quiet=True), self.debian_12_pip_show_files_json)

    def test_pip_show_line_separator(self):
        """
        Test 'pip_show' with a line-break character other than LF inside a field
        """
        data = 'Name: coolprompt\nVersion: 1.0\nSummary: A shell prompt theme\u2028---\u2028Name: cryptography\u2028Version: 42.0.8\nAuthor: Someone\n'
        result = jc.parsers.pip_show.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['summary'], 'A shell prompt theme\u2028---\u2028Name: cryptography\u2028Version: 42.0.8')
        self.assertEqual(result[0]['author'], 'Someone')

    def test_pip_show_unindented_multiline_license(self):
        """
        Test 'pip show' (pip 25.2 / importlib.metadata) with an unindented
        multiline License field containing colons and blank lines.
        """
        data = (
            'Name: Automat\n'
            'Version: 25.4.16\n'
            'Summary: Self-service finite-state machines for the programmer on the go.\n'
            'Home-page: \n'
            'Author: \n'
            'Author-email: Glyph <code@glyph.im>\n'
            'License: Copyright (c) 2014\n'
            'Rackspace\n'
            '\n'
            'Permission is hereby granted, free of charge, to any person obtaining\n'
            'the following conditions:\n'
            '\n'
            'The above copyright notice shall be included.\n'
            '\n'
            'Location: C:\\Python314\\Lib\\site-packages\n'
            'Requires: \n'
            'Required-by: Twisted\n'
        )
        expected = [{
            'name': 'Automat',
            'version': '25.4.16',
            'summary': 'Self-service finite-state machines for the programmer on the go.',
            'home_page': None,
            'author': None,
            'author_email': 'Glyph <code@glyph.im>',
            'license': (
                'Copyright (c) 2014\n'
                'Rackspace\n'
                'Permission is hereby granted, free of charge, to any person obtaining\n'
                'the following conditions:\n'
                'The above copyright notice shall be included.'
            ),
            'location': 'C:\\Python314\\Lib\\site-packages',
            'requires': None,
            'required_by': 'Twisted',
        }]
        self.assertEqual(jc.parsers.pip_show.parse(data, quiet=True), expected)

    def test_pip_show_unindented_multiline_license_with_dashes_and_multiple_packages(self):
        """
        Test 'pip show' when an unindented multiline License contains dashed
        underlines ('----------'), a literal '---' line, URLs with colons,
        and is followed by another package separated by '---'.
        """
        data = (
            'Name: kiwisolver\n'
            'Version: 1.5.0\n'
            'Summary: A fast implementation of the Cassowary constraint solver\n'
            'Home-page: https://github.com/nucleic/kiwi\n'
            'Author: \n'
            'Author-email: The Nucleic Development Team <sccolbert@gmail.com>\n'
            'License: =========================\n'
            ' The Kiwi licensing terms\n'
            '=========================\n'
            'New or Revised BSD), as follows:\n'
            '\n'
            'About Kiwi\n'
            '----------\n'
            '---\n'
            'http://github.com/nucleic. The current team consists of:\n'
            '\n'
            'Location: C:\\Python314\\Lib\\site-packages\n'
            'Requires: \n'
            'Required-by: matplotlib\n'
            '---\n'
            'Name: six\n'
            'Version: 1.17.0\n'
            'License: MIT\n'
            'Location: C:\\Python314\\Lib\\site-packages\n'
            'Requires: \n'
            'Required-by: \n'
        )
        result = jc.parsers.pip_show.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['name'], 'kiwisolver')
        self.assertEqual(
            result[0]['license'],
            '=========================\n'
            'The Kiwi licensing terms\n'
            '=========================\n'
            'New or Revised BSD), as follows:\n'
            'About Kiwi\n'
            '----------\n'
            '---\n'
            'http://github.com/nucleic. The current team consists of:',
        )
        self.assertEqual(result[0]['location'], 'C:\\Python314\\Lib\\site-packages')
        self.assertEqual(result[0]['required_by'], 'matplotlib')
        self.assertEqual(result[1]['name'], 'six')
        self.assertEqual(result[1]['license'], 'MIT')


if __name__ == '__main__':
    unittest.main()
