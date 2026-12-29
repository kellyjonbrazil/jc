import os
import unittest
import json
import jc.parsers.traceroute_s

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
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-no-header-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_no_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/traceroute-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_traceroute_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-asn-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_asn_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-mult-addresses-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_mult_addresses_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-q-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_q_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute6-mult-addresses-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute6_mult_addresses_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/traceroute6-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_traceroute6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute-streaming.json'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute6-streaming.json'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute1-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute1_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute2-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute3-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute3_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute4-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute5-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute5_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute6-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute7-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute7_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute8-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute8_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv4-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-q1-ipv4-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_q1_ipv4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-ipv6-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_ipv6_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-hops.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_hops = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-hops-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_hops_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-header.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_header = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-long-header-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_long_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute-numeric-name.out'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute_numeric_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/traceroute-numeric-name-streaming.json'), 'r', encoding='utf-8') as f:
        freebsd12_traceroute_numeric_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-ipv6-trailing-colons.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_ipv6_trailing_colons = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-ipv6-trailing-colons-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_ipv6_trailing_colons_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6-trailing-colons.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6_trailing_colons = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-n-ipv6-trailing-colons-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_n_ipv6_trailing_colons_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-multiple-traces.out'), 'r', encoding='utf-8') as f:
        generic_traceroute_multiple_traces = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/traceroute-multiple-traces-streaming.json'), 'r', encoding='utf-8') as f:
        generic_traceroute_multiple_traces_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/traceroute6.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_traceroute6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/traceroute6-streaming.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_traceroute6_json = json.loads(f.read())

    def test_traceroute_s_nodata(self):
        """
        Test 'traceroute' with no data
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse([], quiet=True)), [])

    def test_traceroute_s_noheader(self):
        """
        Test 'traceroute' with missing header row
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute_noheader.splitlines(), quiet=True)), self.osx_10_14_6_traceroute_no_header_json)

    def test_traceroute_s_centos_7_7(self):
        """
        Test 'traceroute' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.centos_7_7_traceroute.splitlines(), quiet=True)), self.centos_7_7_traceroute_json)

    def test_traceroute_s_a_osx_10_14_6(self):
        """
        Test 'traceroute -a' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute_asn.splitlines(), quiet=True)), self.osx_10_14_6_traceroute_asn_json)

    def test_traceroute_s_mult_addresses_osx_10_14_6(self):
        """
        Test 'traceroute' with multiple addresses returned via dns on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute_mult_addresses.splitlines(), quiet=True)), self.osx_10_14_6_traceroute_mult_addresses_json)

    def test_traceroute_s_q_osx_10_14_6(self):
        """
        Test 'traceroute -q' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute_q.splitlines(), quiet=True)), self.osx_10_14_6_traceroute_q_json)

    def test_traceroute_s_osx_10_14_6(self):
        """
        Test 'traceroute' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute.splitlines(), quiet=True)), self.osx_10_14_6_traceroute_json)

    def test_traceroute_s6_mult_addresses_osx_10_14_6(self):
        """
        Test 'traceroute6' with multiple addresses returned via dns on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute6_mult_addresses.splitlines(), quiet=True)), self.osx_10_14_6_traceroute6_mult_addresses_json)

    def test_traceroute_s6_osx_10_14_6(self):
        """
        Test 'traceroute6' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_10_14_6_traceroute6.splitlines(), quiet=True)), self.osx_10_14_6_traceroute6_json)

    def test_traceroute_s_freebsd12(self):
        """
        Test 'traceroute' on freebsd12
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.freebsd12_traceroute.splitlines(), quiet=True)), self.freebsd12_traceroute_json)

    def test_traceroute_s6_freebsd12(self):
        """
        Test 'traceroute6' on freebsd12
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.freebsd12_traceroute6.splitlines(), quiet=True)), self.freebsd12_traceroute6_json)

    def test_traceroute_s1_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute1.splitlines(), quiet=True)), self.generic_traceroute1_json)

    def test_traceroute_s2_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute2.splitlines(), quiet=True)), self.generic_traceroute2_json)

    def test_traceroute_s3_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute3.splitlines(), quiet=True)), self.generic_traceroute3_json)

    def test_traceroute_s4_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute4.splitlines(), quiet=True)), self.generic_traceroute4_json)

    def test_traceroute_s5_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute5.splitlines(), quiet=True)), self.generic_traceroute5_json)

    def test_traceroute_s6_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute6.splitlines(), quiet=True)), self.generic_traceroute6_json)

    def test_traceroute_s7_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute7.splitlines(), quiet=True)), self.generic_traceroute7_json)

    def test_traceroute_s8_generic(self):
        """
        Test 'traceroute'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute8.splitlines(), quiet=True)), self.generic_traceroute8_json)

    def test_traceroute_s_n_ipv4(self):
        """
        Test 'traceroute -n x.x.x.x'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_n_ipv4.splitlines(), quiet=True)), self.generic_traceroute_n_ipv4_json)

    def test_traceroute_s_n_q1_ipv4(self):
        """
        Test 'traceroute -q1 -n x.x.x.x'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_n_q1_ipv4.splitlines(), quiet=True)), self.generic_traceroute_n_q1_ipv4_json)

    def test_traceroute_s_n_ipv6(self):
        """
        Test 'traceroute6 -n x::x'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_n_ipv6.splitlines(), quiet=True)), self.generic_traceroute_n_ipv6_json)

    def test_traceroute_s_long_ipv6(self):
        """
        Test 'traceroute6' with a long ipv6 response
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_long_ipv6.splitlines(), quiet=True)), self.generic_traceroute_long_ipv6_json)

    def test_traceroute_s_long_hops(self):
        """
        Test 'traceroute' with a long run of digits, a long word and a long run of colons in hop lines
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_long_hops.splitlines(), quiet=True)), self.generic_traceroute_long_hops_json)

    def test_traceroute_s_long_header(self):
        """
        Test 'traceroute' with a long run of digits in the header line
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_long_header.splitlines(), quiet=True)), self.generic_traceroute_long_header_json)

    def test_traceroute_s_numeric_name(self):
        """
        Test 'traceroute' with an all-digit host name at the start of a continuation line
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.freebsd12_traceroute_numeric_name.splitlines(), quiet=True)), self.freebsd12_traceroute_numeric_name_json)

    def test_traceroute_s_ipv6_trailing_colons(self):
        """
        Test 'traceroute6' with hop addresses that end in '::'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_ipv6_trailing_colons.splitlines(), quiet=True)), self.generic_traceroute_ipv6_trailing_colons_json)

    def test_traceroute_s_n_ipv6_trailing_colons(self):
        """
        Test 'traceroute6 -n' with hop addresses that end in '::'
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_n_ipv6_trailing_colons.splitlines(), quiet=True)), self.generic_traceroute_n_ipv6_trailing_colons_json)

    def test_traceroute_s_name_ends_in_address(self):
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
        probes = [h['probes'] for h in [h for h in jc.parsers.traceroute_s.parse(data.splitlines(), quiet=True) if h['type'] == 'hop']]
        self.assertEqual([[p['ip'] for p in ps] for ps in probes], [[None], [None], ['2001:DB8::1'], ['10.0.0.1', '10.0.0.1']])

    def test_traceroute_s_multiple_traces(self):
        """
        Test several 'traceroute' outputs in one stream: the last hop of a trace is emitted before the header of the next trace
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.generic_traceroute_multiple_traces.splitlines(), quiet=True)), self.generic_traceroute_multiple_traces_json)

    def test_traceroute_s_continuation_lines_with_long_hop_index(self):
        """
        Test 'traceroute' continuation lines after a hop with a very long index
        """
        data = [
            'traceroute to 192.0.2.10 (192.0.2.10), 30 hops max, 60 byte packets',
            ('9' * 4200) + '  a (10.0.0.1)  1.0 ms',
        ] + ['    b (10.0.0.2)  2.0 ms'] * 10000
        result = list(jc.parsers.traceroute_s.parse(data, quiet=True))
        self.assertEqual(len(result), 2)
        self.assertEqual(len(result[1]['probes']), 10001)
        self.assertEqual(result[1]['probes'][-1]['ip'], '10.0.0.2')
        self.assertEqual(result[1]['probes'][-1]['name'], 'b')
        self.assertEqual(result[1]['probes'][-1]['rtt'], 2.0)

    def test_traceroute6_s_osx_26_7_3(self):
        """
        Test 'traceroute6' on macOS 26.7.3, where a hop has a host name and no address
        """
        self.assertEqual(list(jc.parsers.traceroute_s.parse(self.osx_26_7_3_traceroute6.splitlines(), quiet=True)), self.osx_26_7_3_traceroute6_json)

    def test_traceroute6_s_name_only_forms(self):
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
        result = list(jc.parsers.traceroute_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([[(p['name'], p['ip'], p['rtt'], p['annotation']) for p in hop['probes']] for hop in result[1:]], expected)
        self.assertEqual(result[7]['probes'][0]['asn'], 64496)


if __name__ == '__main__':
    unittest.main()
