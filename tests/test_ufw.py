import contextlib
import io
import os
import json
import unittest
import jc.parsers.ufw

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ufw-verbose.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_ufw_verbose = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ufw-numbered.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_ufw_numbered = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw.out'), 'r', encoding='utf-8') as f:
        generic_ufw = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw-numbered.out'), 'r', encoding='utf-8') as f:
        generic_ufw_numbered = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw-numbered2.out'), 'r', encoding='utf-8') as f:
        generic_ufw_numbered2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw-inactive.out'), 'r', encoding='utf-8') as f:
        generic_ufw_inactive = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ufw-verbose.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_ufw_verbose_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ufw-numbered.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_ufw_numbered_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw.json'), 'r', encoding='utf-8') as f:
        generic_ufw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw-numbered.json'), 'r', encoding='utf-8') as f:
        generic_ufw_numbered_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw-numbered2.json'), 'r', encoding='utf-8') as f:
        generic_ufw_numbered2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ufw-inactive.json'), 'r', encoding='utf-8') as f:
        generic_ufw_inactive_json = json.loads(f.read())


    def test_ufw_line_separators(self):
        """
        Test 'ufw status' with line-break characters other than LF in a rule comment
        """
        data = 'Status: active\n\nTo                         Action      From\n--                         ------      ----\n443/tcp                    DENY IN     192.168.0.1                # nice a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n22/tcp                     ALLOW IN    Anywhere\n'
        result = jc.parsers.ufw.parse(data, quiet=True)
        self.assertEqual(result['rules'][0]['comment'], 'nice a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result['rules'][1]['to_ports'], [22])

    def test_ufw_nodata(self):
        """
        Test 'ufw' with no data
        """
        self.assertEqual(jc.parsers.ufw.parse('', quiet=True), {})

    def test_ufw_ubuntu_18_04_verbose(self):
        """
        Test 'ufw status verbose' on Ubuntu 18.04
        """
        self.assertEqual(jc.parsers.ufw.parse(self.ubuntu_18_04_ufw_verbose, quiet=True), self.ubuntu_18_04_ufw_verbose_json)

    def test_ufw_ubuntu_18_04_numbered(self):
        """
        Test 'ufw status numbered' on Ubuntu 18.04
        """
        self.assertEqual(jc.parsers.ufw.parse(self.ubuntu_18_04_ufw_numbered, quiet=True), self.ubuntu_18_04_ufw_numbered_json)

    def test_ufw_generic_verbose(self):
        """
        Test 'ufw status verbose' sample
        """
        self.assertEqual(jc.parsers.ufw.parse(self.generic_ufw, quiet=True), self.generic_ufw_json)

    def test_ufw_generic_verbose_numbered(self):
        """
        Test 'ufw status verbose numbered' sample
        """
        self.assertEqual(jc.parsers.ufw.parse(self.generic_ufw_numbered, quiet=True), self.generic_ufw_numbered_json)

    def test_ufw_generic_verbose_numbered2(self):
        """
        Test 'ufw status verbose numbered' sample
        """
        self.assertEqual(jc.parsers.ufw.parse(self.generic_ufw_numbered2, quiet=True), self.generic_ufw_numbered2_json)

    def test_ufw_generic_inactive(self):
        """
        Test 'ufw status' when firewall is inactive
        """
        self.assertEqual(jc.parsers.ufw.parse(self.generic_ufw_inactive, quiet=True), self.generic_ufw_inactive_json)

    HEADER = 'To                         Action      From\n--                         ------      ----\n'

    def _rules(self, rows):
        return jc.parsers.ufw.parse(self.HEADER + rows, quiet=True)['rules']

    def test_ufw_comment_with_header_words(self):
        """
        Test a rule whose comment contains the header words or dashes is kept
        """
        rows = (
            '22/tcp                     ALLOW IN    Anywhere                   # To Action From\n'
            '80                         ALLOW IN    Anywhere                   # ------\n'
            '443                        DENY IN     Anywhere                   # see ALLOW list\n'
            '25                         ALLOW IN    Anywhere\n'
        )
        result = self._rules(rows)
        self.assertEqual([r['to_ports'] for r in result], [[22], [80], [443], [25]])
        self.assertEqual([r['comment'] for r in result], ['To Action From', '------', 'see ALLOW list', None])
        self.assertEqual(result[2]['action'], 'DENY')

    def test_ufw_action_column(self):
        """
        Test the action is read from the Action column, not from words in the to column
        """
        result = self._rules(
            'Mail DENY list             ALLOW IN    Anywhere\n'
            '22                         ALLOW0      Anywhere\n'
            '25                         ALLOW OUT   Anywhere\n'
        )
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['action'], 'ALLOW')
        self.assertEqual(result[0]['action_direction'], 'IN')
        self.assertEqual(result[0]['to_service'], 'Mail DENY list')
        self.assertEqual(result[0]['from_ip'], '0.0.0.0')
        self.assertEqual(result[1]['to_ports'], [25])

    def test_ufw_markers_and_app_names(self):
        """
        Test (out), (log, out) and parenthesised app names are removed
        """
        result = self._rules(
            '80,443/tcp (Nginx Full)    ALLOW IN    Anywhere\n'
            '22/tcp (OpenSSH)           ALLOW IN    Anywhere\n'
            'Anywhere on tun0 (out)     ALLOW OUT   Anywhere (out)\n'
            '22                         ALLOW OUT   Anywhere (log, out)\n'
        )
        self.assertEqual(result[0]['to_ports'], [80, 443])
        self.assertEqual(result[0]['to_transport'], 'tcp')
        self.assertIsNone(result[0]['to_service'])
        self.assertEqual(result[1]['to_ports'], [22])
        self.assertEqual(result[1]['to_transport'], 'tcp')
        self.assertIsNone(result[1]['to_service'])
        self.assertEqual(result[2]['to_interface'], 'tun0')
        self.assertEqual(result[2]['from_interface'], 'any')
        self.assertEqual(result[3]['to_ports'], [22])
        self.assertTrue(result[3]['log'])

    def test_ufw_ipv6_address_without_marker(self):
        """
        Test network_protocol is ipv6 when an address is IPv6
        """
        result = self._rules('2001:db8::5 22/tcp         ALLOW       2001:db8:2::/48\n')
        self.assertEqual(result[0]['network_protocol'], 'ipv6')
        self.assertEqual(result[0]['to_ip'], '2001:db8::5')
        self.assertEqual(result[0]['from_ip'], '2001:db8:2::')
        self.assertEqual(result[0]['from_ip_prefix'], 48)

    def test_ufw_to_from_positional(self):
        """
        Test addresses, interfaces and Anywhere are only read from their positions
        """
        result = self._rules(
            'Relay 10.0.0.5 proxy       ALLOW       Anywhere\n'
            'Sync on LAN on eth1        ALLOW       Anywhere\n'
            'eth0Anywhere               ALLOW       Anywhere\n'
        )
        self.assertEqual(result[0]['to_service'], 'Relay 10.0.0.5 proxy')
        self.assertEqual(result[0]['to_ip'], '0.0.0.0')
        self.assertEqual(result[1]['to_service'], 'Sync on LAN')
        self.assertEqual(result[1]['to_interface'], 'eth1')
        self.assertEqual(result[2]['to_service'], 'eth0Anywhere')
        self.assertEqual(result[2]['to_interface'], 'any')

    def test_ufw_ipv6_from_address_to_anywhere(self):
        """
        Test an IPv6 From address with Anywhere on the To side: the To side
        is the IPv6 any address
        """
        result = self._rules(
            '22                         ALLOW IN    2001:db8::/32\n'
            'OpenSSH                    ALLOW IN    2001:db8::/32\n'
            '80/tcp                     ALLOW IN    10.0.0.0/8\n'
        )
        self.assertEqual([(r['network_protocol'], r['to_ip'], r['to_ip_prefix']) for r in result],
                         [('ipv6', '::', 0), ('ipv6', '::', 0), ('ipv4', '0.0.0.0', 0)])
        self.assertEqual(result[0]['from_ip'], '2001:db8::')

    def test_ufw_line_without_action_warns(self):
        """
        Test a rule line without an action is skipped with a warning
        """
        data = self.HEADER + '22/tcp                     ALLOW IN    Anywhere\nnot a rule line\n'
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            result = jc.parsers.ufw.parse(data)
        self.assertEqual(len(result['rules']), 1)
        self.assertIn('1 rule line(s) without an action were skipped', stderr.getvalue())

        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            jc.parsers.ufw.parse(data, quiet=True)
        self.assertEqual(stderr.getvalue(), '')


if __name__ == '__main__':
    unittest.main()
