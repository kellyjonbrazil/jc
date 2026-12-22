import os
import json
import unittest
import jc.parsers.systemctl_luf

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/systemctl-luf.out'), 'r', encoding='utf-8') as f:
        centos_7_7_systemctl_luf = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl-luf.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_luf = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/systemctl-luf.json'), 'r', encoding='utf-8') as f:
        centos_7_7_systemctl_luf_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl-luf.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_luf_json = json.loads(f.read())


    def test_systemctl_luf_nodata(self):
        """
        Test 'systemctl -a list-sockets' with no data
        """
        self.assertEqual(jc.parsers.systemctl_luf.parse('', quiet=True), [])

    def test_systemctl_luf_centos_7_7(self):
        """
        Test 'systemctl -a list-sockets' on Centos 7.7
        """
        self.assertEqual(jc.parsers.systemctl_luf.parse(self.centos_7_7_systemctl_luf, quiet=True), self.centos_7_7_systemctl_luf_json)

    def test_systemctl_luf_ubuntu_18_4(self):
        """
        Test 'systemctl -a list-sockets' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.systemctl_luf.parse(self.ubuntu_18_4_systemctl_luf, quiet=True), self.ubuntu_18_4_systemctl_luf_json)

    def test_systemctl_luf_non_ascii(self):
        """
        Test 'systemctl list-unit-files' with non-ASCII characters in a unit name
        """
        data = (
            'UNIT FILE            STATE   VENDOR PRESET\n'
            'caf\u00e9.service     enabled enabled\n'
            'ssh.service          enabled enabled\n'
            '\n'
            '2 unit files listed.\n'
        )
        expected = [
            {'unit_file': 'caf\u00e9.service', 'state': 'enabled', 'vendor': 'enabled'},
            {'unit_file': 'ssh.service', 'state': 'enabled', 'vendor': 'enabled'}
        ]
        self.assertEqual(jc.parsers.systemctl_luf.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
