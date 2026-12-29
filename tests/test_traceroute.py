import os
import unittest
import json
import jc.exceptions
import jc.parsers.traceroute

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/traceroute.out'), 'r', encoding='utf-8') as f:
        centos_7_7_traceroute = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-no-header.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_noheader = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-asn.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_asn = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-mult-addresses.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_mult_addresses = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-q.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_q = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute6-mult-addresses.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute6_mult_addresses = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute6.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute.out'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute6.out'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute1.out'), 'r', encoding='utf-8') as f:
        generic_traceroute1 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute2.out'), 'r', encoding='utf-8') as f:
        generic_traceroute2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute3.out'), 'r', encoding='utf-8') as f:
        generic_traceroute3 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute4.out'), 'r', encoding='utf-8') as f:
        generic_traceroute4 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute5.out'), 'r', encoding='utf-8') as f:
        generic_traceroute5 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute6.out'), 'r', encoding='utf-8') as f:
        generic_traceroute6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute7.out'), 'r', encoding='utf-8') as f:
        generic_traceroute7 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute8.out'), 'r', encoding='utf-8') as f:
        generic_traceroute8 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv4.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv4 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-q1-ipv4.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_q1_ipv4 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-ipv6.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_ipv6 = f.read()


    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-no-header.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_no_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/traceroute.json'), 'r', encoding='utf-8') as f:
        centos_7_7_traceroute_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-asn.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_asn_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-mult-addresses.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_mult_addresses_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-q.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_q_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute6-mult-addresses.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute6_mult_addresses_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute6.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute.json'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute6.json'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute1.json'), 'r', encoding='utf-8') as f:
        generic_traceroute1_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute2.json'), 'r', encoding='utf-8') as f:
        generic_traceroute2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute3.json'), 'r', encoding='utf-8') as f:
        generic_traceroute3_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute4.json'), 'r', encoding='utf-8') as f:
        generic_traceroute4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute5.json'), 'r', encoding='utf-8') as f:
        generic_traceroute5_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute6.json'), 'r', encoding='utf-8') as f:
        generic_traceroute6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute7.json'), 'r', encoding='utf-8') as f:
        generic_traceroute7_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute8.json'), 'r', encoding='utf-8') as f:
        generic_traceroute8_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv4.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-q1-ipv4.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_q1_ipv4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-ipv6.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_ipv6_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-hops.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_hops = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-hops.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_hops_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-header.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_header = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-header.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute-numeric-name.out'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute_numeric_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute-numeric-name.json'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute_numeric_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-ipv6-trailing-colons.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_ipv6_trailing_colons = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-ipv6-trailing-colons.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_ipv6_trailing_colons_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6-trailing-colons.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6_trailing_colons = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6-trailing-colons.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6_trailing_colons_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/traceroute6.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_traceroute6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/traceroute6.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_traceroute6_json = json.loads(f.read())

    def test_traceroute_nodata(self):
        """
        Test 'traceroute' with no data
        """
        self.assertEqual(jc.parsers.traceroute.parse('', quiet=True), {})

    def test_traceroute_unparsable_data(self):
        """
        Test 'traceroute' with data that has no hop lines. This used to raise
        an UnboundLocalError instead of returning an empty result.
        """
        expected = {'destination_ip': None, 'destination_name': None,
                    'max_hops': None, 'data_bytes': None, 'hops': []}
        self.assertEqual(jc.parsers.traceroute.parse('foo bar', quiet=True), expected)

    def test_traceroute_only_warning_lines(self):
        """
        Test 'traceroute' where every line is a warning. This used to raise an
        IndexError from lines[0].
        """
        self.assertRaises(
            jc.exceptions.ParseError,
            jc.parsers.traceroute.parse,
            'traceroute: Warning: something', quiet=True)

    def test_traceroute_noheader(self):
        """
        Test 'traceroute' with missing header row
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute_noheader, quiet=True), self.osx_10_14_6_traceroute_no_header_json)

    def test_traceroute_centos_7_7(self):
        """
        Test 'traceroute' on Centos 7.7
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.centos_7_7_traceroute, quiet=True), self.centos_7_7_traceroute_json)

    def test_traceroute_a_osx_10_14_6(self):
        """
        Test 'traceroute -a' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute_asn, quiet=True), self.osx_10_14_6_traceroute_asn_json)

    def test_traceroute_mult_addresses_osx_10_14_6(self):
        """
        Test 'traceroute' with multiple addresses returned via dns on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute_mult_addresses, quiet=True), self.osx_10_14_6_traceroute_mult_addresses_json)

    def test_traceroute_q_osx_10_14_6(self):
        """
        Test 'traceroute -q' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute_q, quiet=True), self.osx_10_14_6_traceroute_q_json)

    def test_traceroute_osx_10_14_6(self):
        """
        Test 'traceroute' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute, quiet=True), self.osx_10_14_6_traceroute_json)

    def test_traceroute6_mult_addresses_osx_10_14_6(self):
        """
        Test 'traceroute6' with multiple addresses returned via dns on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute6_mult_addresses, quiet=True), self.osx_10_14_6_traceroute6_mult_addresses_json)

    def test_traceroute6_osx_10_14_6(self):
        """
        Test 'traceroute6' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_10_14_6_traceroute6, quiet=True), self.osx_10_14_6_traceroute6_json)

    def test_traceroute_freebsd12(self):
        """
        Test 'traceroute' on freebsd12
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.freebsd12_traceroute, quiet=True), self.freebsd12_traceroute_json)

    def test_traceroute6_freebsd12(self):
        """
        Test 'traceroute6' on freebsd12
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.freebsd12_traceroute6, quiet=True), self.freebsd12_traceroute6_json)

    def test_traceroute1_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute1, quiet=True), self.generic_traceroute1_json)

    def test_traceroute2_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute2, quiet=True), self.generic_traceroute2_json)

    def test_traceroute3_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute3, quiet=True), self.generic_traceroute3_json)

    def test_traceroute4_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute4, quiet=True), self.generic_traceroute4_json)

    def test_traceroute5_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute5, quiet=True), self.generic_traceroute5_json)

    def test_traceroute6_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute6, quiet=True), self.generic_traceroute6_json)

    def test_traceroute7_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute7, quiet=True), self.generic_traceroute7_json)

    def test_traceroute8_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute8, quiet=True), self.generic_traceroute8_json)

    def test_traceroute_n_ipv4(self):
        """
        Test 'traceroute -n x.x.x.x'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_n_ipv4, quiet=True), self.generic_traceroute_n_ipv4_json)

    def test_traceroute_n_q1_ipv4(self):
        """
        Test 'traceroute -q1 -n x.x.x.x'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_n_q1_ipv4, quiet=True), self.generic_traceroute_n_q1_ipv4_json)

    def test_traceroute_n_ipv6(self):
        """
        Test 'traceroute6 -n x::x'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_n_ipv6, quiet=True), self.generic_traceroute_n_ipv6_json)

    def test_traceroute_long_ipv6(self):
        """
        Test 'traceroute6' with a long ipv6 response
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_long_ipv6, quiet=True), self.generic_traceroute_long_ipv6_json)

    def test_traceroute_long_hops(self):
        """
        Test 'traceroute' with a long run of digits, a long word and a long run of colons in hop lines
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_long_hops, quiet=True), self.generic_traceroute_long_hops_json)

    def test_traceroute_long_header(self):
        """
        Test 'traceroute' with a long run of digits in the header line
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_long_header, quiet=True), self.generic_traceroute_long_header_json)

    def test_traceroute_numeric_name(self):
        """
        Test 'traceroute' with an all-digit host name at the start of a continuation line
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.freebsd12_traceroute_numeric_name, quiet=True), self.freebsd12_traceroute_numeric_name_json)

    def test_traceroute_ipv6_trailing_colons(self):
        """
        Test 'traceroute6' with hop addresses that end in '::'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_ipv6_trailing_colons, quiet=True), self.generic_traceroute_ipv6_trailing_colons_json)

    def test_traceroute_n_ipv6_trailing_colons(self):
        """
        Test 'traceroute6 -n' with hop addresses that end in '::'
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.generic_traceroute_n_ipv6_trailing_colons, quiet=True), self.generic_traceroute_n_ipv6_trailing_colons_json)

    def test_traceroute_one_ip_per_probe(self):
        """
        Test 'traceroute' with text in or after the host column that also looks like an address or an ASN
        """
        for column, name, ip, asn in (
            ('r1.example.net (203.0.113.7)', 'r1.example.net', '203.0.113.7', None),
            ('r1.example.net (2001:db8:0:1::)', 'r1.example.net', '2001:db8:0:1::', None),
            ('2001:db8:: (2001:db8::)', '2001:db8::', '2001:db8::', None),
            ('2001:4860:4860::8888 (203.0.113.7)', '2001:4860:4860::8888', '203.0.113.7', None),
            ('r1[AS15169].example.net (203.0.113.7)', 'r1[AS15169].example.net', '203.0.113.7', None),
            ('[AS15169]r1 (203.0.113.7)', '[AS15169]r1', '203.0.113.7', None),
            ('[AS15169] r1 (203.0.113.7)', 'r1', '203.0.113.7', 15169),
            ('r1 (203.0.113.7) [AS15169]', 'r1', '203.0.113.7', 15169),
            ('r1.example.net (203.0.113.7) <2/10:0000cafe>', 'r1.example.net', '203.0.113.7', None),
            ('203.0.113.7 <2/10:0000cafe>', None, '203.0.113.7', None),
            ('2001:db8:0:1::', None, '2001:db8:0:1::', None),
            ('fd00::', None, 'fd00::', None),
            ('2001:db8:0:1::1 <2/10:0000cafe>', None, '2001:db8:0:1::1', None),
            ('2001:DB8:0:0:0:0:0:1', None, '2001:DB8:0:0:0:0:0:1', None),
            ('::ffff:192.0.2.1', None, '::ffff:192.0.2.1', None),
        ):
            data = (
                'traceroute to www.example.com (192.0.2.80), 30 hops max, 60 byte packets\n'
                ' 1  ' + column + '  24.038 ms  25.1 ms\n'
            )
            expected = [
                {'annotation': None, 'asn': asn, 'ip': ip, 'name': name, 'rtt': 24.038},
                {'annotation': None, 'asn': asn, 'ip': ip, 'name': name, 'rtt': 25.1}
            ]
            self.assertEqual(jc.parsers.traceroute.parse(data, quiet=True)['hops'][0]['probes'], expected, column)

    def test_traceroute_ip_of_next_probe(self):
        """
        Test 'traceroute' with more than one host in a hop line
        """
        data = (
            'traceroute to www.example.com (192.0.2.80), 30 hops max, 60 byte packets\n'
            ' 1  a (192.0.2.1)  1.0 ms b (2001:db8::)  2.0 ms 192.0.2.3  3.0 ms\n'
        )
        probes = jc.parsers.traceroute.parse(data, quiet=True)['hops'][0]['probes']
        self.assertEqual([(p['name'], p['ip']) for p in probes], [('a', '192.0.2.1'), ('b', '2001:db8::'), (None, '192.0.2.3')])

    def test_traceroute_name_ends_in_address(self):
        """
        Test 'traceroute' with a host name that ends in something that looks like an address
        """
        data = (
            'traceroute to 192.0.2.10 (192.0.2.10), 30 hops max, 60 byte packets\n'
            ' 1  edge.8.8.8.8  0.412 ms\n'
            ' 2  edge.2001:db8::1  1.500 ms\n'
            ' 3  2001:DB8::1  2.500 ms\n'
            ' 4  10.0.0.1  3.100 ms  3.200 ms\n'
        )
        probes = [h['probes'] for h in jc.parsers.traceroute.parse(data, quiet=True)['hops']]
        self.assertEqual([[p['ip'] for p in ps] for ps in probes], [[None], [None], ['2001:DB8::1'], ['10.0.0.1', '10.0.0.1']])

    def test_traceroute6_osx_26_7_3(self):
        """
        Test 'traceroute6' on macOS 26.7.3, where a hop has a host name and no address
        """
        self.assertEqual(jc.parsers.traceroute.parse(self.osx_26_7_3_traceroute6, quiet=True), self.osx_26_7_3_traceroute6_json)

    def test_traceroute6_name_only_forms(self):
        """
        Test the hop lines 'traceroute6' prints on macOS with and without -n and -l (forms from traceroute6.c)
        """
        data = (
            'traceroute6 to example.com (2001:db8::1) from 2001:db8::2, 30 hops max, 28 byte packets\n'
            ' 1  router.example.com  0.080 ms  0.068 ms  0.039 ms\n'
            ' 2  * * *\n'
            ' 3  * host3.example.com  1.080 ms *\n'
            ' 4  host4a  1.080 ms\n'
            '    host4b.example.com  1.068 ms  1.039 ms\n'
            ' 5  2001:db8::5  1.080 ms  1.068 ms  1.039 ms\n'
            ' 6  host6.example.com (2001:db8::6)  1.080 ms  1.068 ms  1.039 ms\n'
            ' 7  [AS64496] host7.example.com  1.080 ms !N  1.068 ms !P\n'
            ' 8  192.0.2.8  1.080 ms  1.068 ms  1.039 ms\n'
        )
        expected = [
            [('router.example.com', None, 0.08, None), ('router.example.com', None, 0.068, None), ('router.example.com', None, 0.039, None)],
            [],
            [('host3.example.com', None, 1.08, None)],
            [('host4a', None, 1.08, None), ('host4b.example.com', None, 1.068, None), ('host4b.example.com', None, 1.039, None)],
            [(None, '2001:db8::5', 1.08, None), (None, '2001:db8::5', 1.068, None), (None, '2001:db8::5', 1.039, None)],
            [('host6.example.com', '2001:db8::6', 1.08, None), ('host6.example.com', '2001:db8::6', 1.068, None), ('host6.example.com', '2001:db8::6', 1.039, None)],
            [('host7.example.com', None, 1.08, '!N'), ('host7.example.com', None, 1.068, '!P')],
            [(None, '192.0.2.8', 1.08, None), (None, '192.0.2.8', 1.068, None), (None, '192.0.2.8', 1.039, None)]
        ]
        result = jc.parsers.traceroute.parse(data, quiet=True)
        self.assertEqual([[(p['name'], p['ip'], p['rtt'], p['annotation']) for p in hop['probes']] for hop in result['hops']], expected)
        self.assertEqual(result['hops'][6]['probes'][0]['asn'], 64496)

    def test_traceroute_words_are_not_names(self):
        """
        Test that an address, an RTT and other words of a hop line are not read as a host name
        """
        data = (
            'traceroute to 192.0.2.10 (192.0.2.10), 30 hops max, 60 byte packets\n'
            ' 1  192.0.2.1  0.500 ms  0.400 ms  0.300 ms\n'
            ' 2  192.0.2.2  0.500 ms F=1500  0.400 ms  0.300 ms\n'
            ' 3  host3.example.com (192.0.2.3)  0.500 ms !N  0.400 ms !N  0.300 ms !N\n'
        )
        result = jc.parsers.traceroute.parse(data, quiet=True)
        self.assertEqual([[(p['name'], p['ip']) for p in hop['probes']] for hop in result['hops']], [
            [(None, '192.0.2.1')] * 3,
            [(None, '192.0.2.2')] * 3,
            [('host3.example.com', '192.0.2.3')] * 3
        ])


if __name__ == '__main__':
    unittest.main()
