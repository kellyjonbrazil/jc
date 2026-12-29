import os
import json
import unittest
import jc.parsers.pip_list
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pip-list-v-editable.out'), 'r', encoding='utf-8') as f:
        generic_pip_list_v_editable = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pip-list-v-editable.json'), 'r', encoding='utf-8') as f:
        generic_pip_list_v_editable_json = json.loads(f.read())

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pip-list.out'), 'r', encoding='utf-8') as f:
        centos_7_7_pip_list = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/pip-list.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_pip_list = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/pip-list-legacy.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_pip_list_legacy = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/pip-list.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_pip_list = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/pip-list.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_pip_list = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pip-list.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pip_list_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/pip-list.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_pip_list_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/pip-list-legacy.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_pip_list_legacy_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/pip-list.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_pip_list_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/pip-list.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_pip_list_json = json.loads(f.read())


    def test_pip_list_nodata(self):
        """
        Test 'pip_list' with no data
        """
        self.assertEqual(jc.parsers.pip_list.parse('', quiet=True), [])

    def test_pip_list_centos_7_7(self):
        """
        Test 'pip_list' on Centos 7.7
        """
        self.assertEqual(jc.parsers.pip_list.parse(self.centos_7_7_pip_list, quiet=True), self.centos_7_7_pip_list_json)

    def test_pip_list_ubuntu_18_4(self):
        """
        Test 'pip_list' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.pip_list.parse(self.ubuntu_18_4_pip_list, quiet=True), self.ubuntu_18_4_pip_list_json)

    def test_pip_list_legacy_ubuntu_18_4(self):
        """
        Test 'pip_list' with legacy output on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.pip_list.parse(self.ubuntu_18_4_pip_list_legacy, quiet=True), self.ubuntu_18_4_pip_list_legacy_json)

    def test_pip_list_osx_10_11_6(self):
        """
        Test 'pip_list' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.pip_list.parse(self.osx_10_11_6_pip_list, quiet=True), self.osx_10_11_6_pip_list_json)

    def test_pip_list_osx_10_14_6(self):
        """
        Test 'pip_list' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.pip_list.parse(self.osx_10_14_6_pip_list, quiet=True), self.osx_10_14_6_pip_list_json)

    def test_pip_list_separator_lines(self):
        """
        Test 'pip list' with separator lines removed
        """
        data = 'Package    Version\n---------- -------\nfoo        1.0\nbar        2.0\n'
        self.assertEqual(jc.parsers.pip_list.parse(data, raw=True, quiet=True),
                         [{'package': 'foo', 'version': '1.0'}, {'package': 'bar', 'version': '2.0'}])

    def test_pip_list_dashes_in_row(self):
        """
        Test 'pip list' with '---' inside a package row
        """
        data = 'Package   Version\n--------- -------\nmy---pkg  1.0\nother     2.0\n'
        self.assertEqual(
            jc.parsers.pip_list.parse(data, quiet=True),
            [{'package': 'my---pkg', 'version': '1.0'}, {'package': 'other', 'version': '2.0'}]
        )

    def test_pip_list_editable_project_location(self):
        """
        Test 'pip list' with Editable project location column and paths with spaces
        """
        data = (
            'Package    Version Editable project location\n'
            '---------- ------- -------------------------\n'
            'my-pkg     1.0.0   /home/user/my project\n'
            'requests   2.31.0\n'
        )
        self.assertEqual(
            jc.parsers.pip_list.parse(data, quiet=True),
            [
                {
                    'package': 'my-pkg',
                    'version': '1.0.0',
                    'editable_project_location': '/home/user/my project',
                },
                {
                    'package': 'requests',
                    'version': '2.31.0',
                },
            ]
        )

    def test_pip_list_verbose_spaces_and_empty_installer(self):
        """
        Test 'pip list -v' with spaces in Location, empty Installer, and Editable project location
        """
        data = (
            'Package    Version Location                      Installer Editable project location\n'
            '---------- ------- ----------------------------- --------- -------------------------\n'
            'my-pkg     1.0.0   /Users/Jane Doe/site-packages           /Users/Jane Doe/my pkg\n'
            'requests   2.31.0  /Users/Jane Doe/site-packages pip\n'
        )
        self.assertEqual(
            jc.parsers.pip_list.parse(data, quiet=True),
            [
                {
                    'package': 'my-pkg',
                    'version': '1.0.0',
                    'location': '/Users/Jane Doe/site-packages',
                    'editable_project_location': '/Users/Jane Doe/my pkg',
                },
                {
                    'package': 'requests',
                    'version': '2.31.0',
                    'location': '/Users/Jane Doe/site-packages',
                    'installer': 'pip',
                },
            ]
        )

    def test_pip_list_v_editable(self):
        """
        Test 'pip list -v' of pip 26.0.1 with editable packages, paths with
        spaces and wide characters, and a package without an installer
        """
        self.assertEqual(jc.parsers.pip_list.parse(self.generic_pip_list_v_editable, quiet=True), self.generic_pip_list_v_editable_json)

    def test_pip_list_freeze_and_json(self):
        """
        Test 'pip list --format=freeze' and '--format=json' (pip 21.2.4 to
        26.2.2), which are not supported and raise an error
        """
        freeze = 'pip==21.2.4\nsetuptools==57.5.0\nwheel==0.37.0\n'
        json_format = '[{"name": "pip", "version": "21.2.4"}, {"name": "setuptools", "version": "57.5.0"}, {"name": "wheel", "version": "0.37.0"}]\n'

        for data in (freeze, 'pip==26.2.2\n', json_format):
            with self.assertRaisesRegex(ParseError, '--format=freeze or --format=json'):
                jc.parsers.pip_list.parse(data, quiet=True)

            with self.assertRaisesRegex(ParseError, '--format=freeze or --format=json'):
                jc.parsers.pip_list.parse(data, raw=True, quiet=True)


if __name__ == '__main__':
    unittest.main()
