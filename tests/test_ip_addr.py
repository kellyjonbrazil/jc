import os
import sys
import unittest
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc
from jc.cli import JcCli


class MyTests(unittest.TestCase):

    def test_ip_addr_nodata(self):
        """
        Test 'ip_addr' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_ip_addr_all_fixtures(self):
        """
        Test 'ip_addr' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_ip_addr_whitespace_only(self):
        """
        Test 'ip_addr' with whitespace-only input
        """
        self.assertEqual(jc.parse('ip_addr', '   \n\t\n  ', quiet=True), [])

    def test_ip_addr_raw_mode(self):
        """
        Test 'ip_addr' raw=True keeps numeric fields as strings and omits derived seconds
        """
        sample = (
            '2: ens18: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UP group default qlen 1000\n'
            '    link/ether bc:24:11:24:69:fc brd ff:ff:ff:ff:ff:ff\n'
            '    inet 10.0.0.7/24 brd 10.0.0.255 scope global dynamic ens18\n'
            '       valid_lft 122991sec preferred_lft 122991sec\n'
            '    RX:   bytes  packets errors dropped  missed   mcast\n'
            '    60525770052 63473854      0    1062       0       0\n'
        )
        result = jc.parse('ip_addr', sample, raw=True, quiet=True)
        self.assertEqual(len(result), 1)
        iface = result[0]
        self.assertEqual(iface['ifindex'], '2')
        self.assertEqual(iface['mtu'], '1500')
        self.assertEqual(iface['qlen'], '1000')
        self.assertEqual(iface['rx_bytes'], '60525770052')
        addr = iface['addr_info'][0]
        self.assertEqual(addr['prefixlen'], '24')
        self.assertEqual(addr['valid_lft'], '122991sec')
        self.assertNotIn('valid_lft_sec', addr)
        self.assertNotIn('preferred_lft_sec', addr)

    def test_ip_addr_crlf_and_unicode_separator(self):
        """
        Test 'ip_addr' handles CRLF endings and keeps U+2028 inside alias text
        """
        sample = (
            '1: eth0: <UP> mtu 1500 qdisc noqueue state UP\r\n'
            '    link/ether 00:11:22:33:44:55 brd ff:ff:ff:ff:ff:ff\r\n'
            '    alias line1\u2028line2\r\n'
            '    inet 192.0.2.1/24 scope global eth0\r\n'
            '       valid_lft forever preferred_lft forever\r\n'
        )
        result = jc.parse('ip_addr', sample, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['alias'], 'line1\u2028line2')
        self.assertEqual(result[0]['addr_info'][0]['local'], '192.0.2.1')

    def test_ip_addr_truncated_input(self):
        """
        Test 'ip_addr' handles truncated blocks and orphan continuation lines cleanly
        """
        sample = (
            '       valid_lft forever preferred_lft forever\n'
            '1: eth0: <> mtu 1500 state DOWN\n'
            '    RX: bytes packets errors dropped missed mcast\n'
        )
        result = jc.parse('ip_addr', sample, quiet=True)
        self.assertEqual(result, [
            {
                'ifindex': 1,
                'ifname': 'eth0',
                'flags': [],
                'mtu': 1500,
                'state': 'DOWN',
                'addr_info': [],
            }
        ])

    def test_ip_addr_detailed_lines(self):
        """
        Test 'ip_addr' parses link-level -d fields and ignores extra link detail lines
        """
        sample = (
            '3: docker0: <NO-CARRIER,BROADCAST,MULTICAST,UP> mtu 1500 qdisc noqueue state DOWN group default\n'
            '    link/ether 42:9f:a8:04:72:ff brd ff:ff:ff:ff:ff:ff promiscuity 0 allmulti 0 minmtu 68 maxmtu 65535\n'
            '    bridge forward_delay 1500 hello_time 200 max_age 2000 stp_state 0\n'
            '    inet 172.17.0.1/16 brd 172.17.255.255 scope global docker0\n'
            '       valid_lft forever preferred_lft forever\n'
        )
        result = jc.parse('ip_addr', sample, quiet=True)
        self.assertEqual(len(result), 1)
        iface = result[0]
        self.assertEqual(iface['promiscuity'], 0)
        self.assertEqual(iface['allmulti'], 0)
        self.assertEqual(iface['minmtu'], 68)
        self.assertEqual(iface['maxmtu'], 65535)
        self.assertEqual(len(iface['addr_info']), 1)
        self.assertEqual(iface['addr_info'][0]['local'], '172.17.0.1')

    def test_ip_addr_magic_commands(self):
        """
        Test that magic syntax maps 'ip a', 'ip addr', and 'ip address' to --ip-addr
        """
        for command in ('jc ip a', 'jc -p ip addr show', 'jc ip address show dev lo'):
            with self.subTest(command=command):
                cli = JcCli()
                cli.args = command.split()
                cli.magic_parser()
                self.assertEqual(cli.magic_found_parser, '--ip-addr')


if __name__ == '__main__':
    unittest.main()
