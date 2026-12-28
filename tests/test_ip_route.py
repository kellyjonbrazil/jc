import os
import json
import unittest
import jc.parsers.ip_route

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # INPUT
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ip_route.out'), 'r',
              encoding='utf-8') as f:
        ubuntu_18_4_ip_route = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ip_route.out'), 'r',
              encoding='utf-8') as f:
        centos_7_7_ip_route = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ip_route-types-multipath.out'), 'r',
              encoding='utf-8') as f:
        generic_ip_route_types_multipath = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ip_route-table-all.out'), 'r',
              encoding='utf-8') as f:
        generic_ip_route_table_all = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ip_route-6.out'), 'r',
              encoding='utf-8') as f:
        generic_ip_route_6 = f.read()

    # OUTPUT
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ip_route.json'), 'r',
              encoding='utf-8') as f:
        ubuntu_18_4_ip_route_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ip_route.json'), 'r',
              encoding='utf-8') as f:
        centos_7_7_ip_route_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ip_route-types-multipath.json'), 'r',
              encoding='utf-8') as f:
        generic_ip_route_types_multipath_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ip_route-table-all.json'), 'r',
              encoding='utf-8') as f:
        generic_ip_route_table_all_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ip_route-6.json'), 'r',
              encoding='utf-8') as f:
        generic_ip_route_6_json = json.loads(f.read())

    def test_ip_route_nodata(self):
        """
        Test  'ip_route' with no data
        """
        self.assertEqual(jc.parsers.ip_route.parse('', quiet=True), [])

    def test_ip_route_whitespace_only(self):
        """
        Test 'ip_route' with whitespace-only data. This used to raise an
        UnboundLocalError because the has_data() check ran after the parse loop.
        """
        self.assertEqual(jc.parsers.ip_route.parse('   \n  ', quiet=True), [])

    def test_ip_route_ubuntu_18_4(self):
        """
        Test 'ip_route' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ip_route.parse(self.ubuntu_18_4_ip_route, quiet=True),
                         self.ubuntu_18_4_ip_route_json)

    def test_ip_route_centos_7_7(self):
        """
        Test 'history' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ip_route.parse(self.centos_7_7_ip_route, quiet=True),
                         self.centos_7_7_ip_route_json)

    def test_ip_route_types_multipath(self):
        """
        Test 'ip route' with route types, multipath routes, 'via inet6' and flags
        """
        self.assertEqual(jc.parsers.ip_route.parse(self.generic_ip_route_types_multipath, quiet=True),
                         self.generic_ip_route_types_multipath_json)

    def test_ip_route_table_all(self):
        """
        Test 'ip route show table all' with IPv4 and IPv6 routes
        """
        self.assertEqual(jc.parsers.ip_route.parse(self.generic_ip_route_table_all, quiet=True),
                         self.generic_ip_route_table_all_json)

    def test_ip_route_6(self):
        """
        Test 'ip -6 route'
        """
        self.assertEqual(jc.parsers.ip_route.parse(self.generic_ip_route_6, quiet=True),
                         self.generic_ip_route_6_json)

    def test_ip_route_table_default(self):
        """
        Test 'ip_route' with 'table default'. The table name used to be
        reported as the destination.
        """
        data = '10.7.0.0/24 via 10.66.0.1 dev d0 table default \n'
        expected = [{'ip': '10.7.0.0/24', 'via': '10.66.0.1', 'dev': 'd0', 'table': 'default'}]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

    def test_ip_route_route_type(self):
        """
        Test 'ip_route' with a route type in front of the destination
        """
        data = 'blackhole default table 100 \nunreachable 198.51.100.0/24 metric 5 \n'
        expected = [
            {'type': 'blackhole', 'ip': 'default', 'table': '100'},
            {'type': 'unreachable', 'ip': '198.51.100.0/24', 'metric': 5}
        ]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

    def test_ip_route_via_family(self):
        """
        Test 'ip_route' with an address family between 'via' and the address
        """
        data = '10.8.0.0/24 via inet6 fe80::1 dev d0 \n'
        expected = [{'ip': '10.8.0.0/24', 'via': 'fe80::1', 'dev': 'd0'}]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

    def test_ip_route_values_spelled_like_keywords(self):
        """
        Test 'ip_route' with interface and table names spelled like keywords
        """
        data = ('10.10.0.0/24 via 10.66.0.1 dev via proto static \n'
                '10.11.0.0/24 dev linkdown scope link table src \n'
                '10.12.0.0/24 dev metric realm default \n')
        expected = [
            {'ip': '10.10.0.0/24', 'via': '10.66.0.1', 'dev': 'via', 'proto': 'static'},
            {'ip': '10.11.0.0/24', 'dev': 'linkdown', 'scope': 'link', 'table': 'src'},
            {'ip': '10.12.0.0/24', 'dev': 'metric'}
        ]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

    def test_ip_route_skipped_values(self):
        """
        Test 'ip_route' with metrics, encap options and other values that are
        not in the schema
        """
        data = ('10.11.0.0/24 dev d0 scope link realm 5 mtu lock 1400 \n'
                '10.20.0.0/24  encap ip id 5 src 10.0.0.1 dst 10.0.0.2 ttl 64 via 10.66.0.1 dev d0 \n'
                'fd02::/64 via fd00::1 dev d0 metric 1024 expires 3599sec pref medium\n')
        expected = [
            {'ip': '10.11.0.0/24', 'dev': 'd0', 'scope': 'link', 'mtu': 1400},
            {'ip': '10.20.0.0/24', 'via': '10.66.0.1', 'dev': 'd0'},
            {'ip': 'fd02::/64', 'via': 'fd00::1', 'dev': 'd0', 'metric': 1024, 'pref': 'medium'}
        ]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

    def test_ip_route_nexthop_oneline(self):
        """
        Test 'ip_route' with a multipath route in 'ip -o route' output
        """
        data = ('10.9.0.0/16 proto static metric 20 \\\tnexthop via 10.66.0.1 dev d0 weight 1 '
                '\\\tnexthop via 10.77.0.1 dev d1 weight 2 linkdown \n')
        expected = [{'ip': '10.9.0.0/16', 'proto': 'static', 'metric': 20,
                     'nexthops': [{'via': '10.66.0.1', 'dev': 'd0', 'weight': 1},
                                  {'via': '10.77.0.1', 'dev': 'd1', 'weight': 2, 'status': 'linkdown'}]}]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

    def test_ip_route_nexthop_raw(self):
        """
        Test 'ip_route' raw output with a multipath route
        """
        data = ('10.9.0.0/16 proto static metric 20 \n'
                '\tnexthop via 10.66.0.1 dev d0 weight 1 \n')
        expected = [{'ip': '10.9.0.0/16', 'proto': 'static', 'metric': '20',
                     'nexthops': [{'via': '10.66.0.1', 'dev': 'd0', 'weight': '1'}]}]
        self.assertEqual(jc.parsers.ip_route.parse(data, raw=True, quiet=True), expected)

    def test_ip_route_mtu(self):
        """
        Test 'ip_route' with routes that have an mtu and other metrics
        """
        data = ('10.8.0.0/16 dev eth0 scope link src 192.0.2.10 mtu 1400 \n'
                '10.9.0.0/16 via 192.0.2.1 dev eth0 metric 50 mtu lock 1280 advmss 1240 hoplimit 32 \n'
                '198.18.0.0/15 mtu 1300 \n'
                '\tnexthop via 192.0.2.2 dev eth0 weight 1 \n'
                '\tnexthop via 192.0.2.3 dev eth0 weight 2 \n'
                '2001:db8:1::/48 via 2001:db8::1 dev eth0 metric 1024 mtu 1280 pref medium\n')
        expected = [
            {'ip': '10.8.0.0/16', 'dev': 'eth0', 'scope': 'link', 'src': '192.0.2.10', 'mtu': 1400},
            {'ip': '10.9.0.0/16', 'via': '192.0.2.1', 'dev': 'eth0', 'metric': 50, 'mtu': 1280},
            {'ip': '198.18.0.0/15', 'mtu': 1300,
             'nexthops': [{'via': '192.0.2.2', 'dev': 'eth0', 'weight': 1},
                          {'via': '192.0.2.3', 'dev': 'eth0', 'weight': 2}]},
            {'ip': '2001:db8:1::/48', 'via': '2001:db8::1', 'dev': 'eth0', 'metric': 1024, 'mtu': 1280, 'pref': 'medium'}
        ]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.ip_route.parse(data, raw=True, quiet=True)[0]['mtu'], '1400')

    def test_ip_route_get(self):
        """
        Test 'ip_route' with 'ip route get' output, which has a cache line below the route
        """
        data = ('10.8.1.1 dev eth0 src 192.0.2.10 uid 0 \n'
                '    cache mtu 1400 \n')
        expected = [{'ip': '10.8.1.1', 'dev': 'eth0', 'src': '192.0.2.10', 'mtu': 1400}]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)

        data = ('local 192.0.2.10 dev lo src 192.0.2.10 uid 0 \n'
                '    cache <local> \n')
        expected = [{'type': 'local', 'ip': '192.0.2.10', 'dev': 'lo', 'src': '192.0.2.10'}]
        self.assertEqual(jc.parsers.ip_route.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
