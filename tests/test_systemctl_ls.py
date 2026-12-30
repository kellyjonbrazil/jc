import os
import json
import unittest
import jc.parsers.systemctl_ls

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/systemctl-ls.out'), 'r', encoding='utf-8') as f:
        centos_7_7_systemctl_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl-ls.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/systemctl-ls-show-types.out'), 'r', encoding='utf-8') as f:
        generic_systemctl_ls_show_types = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/systemctl-ls.json'), 'r', encoding='utf-8') as f:
        centos_7_7_systemctl_ls_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl-ls.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_ls_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/systemctl-ls-show-types.json'), 'r', encoding='utf-8') as f:
        generic_systemctl_ls_show_types_json = json.loads(f.read())


    def test_systemctl_ls_nodata(self):
        """
        Test 'systemctl -a list-sockets' with no data
        """
        self.assertEqual(jc.parsers.systemctl_ls.parse('', quiet=True), [])

    def test_systemctl_ls_centos_7_7(self):
        """
        Test 'systemctl -a list-sockets' on Centos 7.7
        """
        self.assertEqual(jc.parsers.systemctl_ls.parse(self.centos_7_7_systemctl_ls, quiet=True), self.centos_7_7_systemctl_ls_json)

    def test_systemctl_ls_ubuntu_18_4(self):
        """
        Test 'systemctl -a list-sockets' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.systemctl_ls.parse(self.ubuntu_18_4_systemctl_ls, quiet=True), self.ubuntu_18_4_systemctl_ls_json)

    def test_systemctl_ls_show_types(self):
        """
        Test 'systemctl list-sockets --show-types' with systemd 263
        """
        self.assertEqual(jc.parsers.systemctl_ls.parse(self.generic_systemctl_ls_show_types, quiet=True), self.generic_systemctl_ls_show_types_json)

    def test_systemctl_ls_footer_text_and_non_ascii_in_row(self):
        """
        Test 'systemctl list-sockets' with a LISTEN path that contains the
        footer text or non-ASCII characters
        """
        data = (
            'LISTEN                              UNIT                     ACTIVATES\n'
            '/run/dbus/system_bus_socket         dbus.socket              dbus.service\n'
            '/run/report/2 sockets listed.sock   report.socket            report.service\n'
            '/run/app/caf\u00e9.sock              app.socket               app.service\n'
            '/run/app/a\u00a0b.sock               nb.socket                nb.service\n'
            '\n'
            '4 sockets listed.\n'
            'Pass --all to see loaded but inactive sockets, too.\n'
        )
        expected = [
            {'listen': '/run/dbus/system_bus_socket', 'unit': 'dbus.socket', 'activates': 'dbus.service'},
            {'listen': '/run/report/2 sockets listed.sock', 'unit': 'report.socket', 'activates': 'report.service'},
            {'listen': '/run/app/caf\u00e9.sock', 'unit': 'app.socket', 'activates': 'app.service'},
            {'listen': '/run/app/a\u00a0b.sock', 'unit': 'nb.socket', 'activates': 'nb.service'}
        ]
        self.assertEqual(jc.parsers.systemctl_ls.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
