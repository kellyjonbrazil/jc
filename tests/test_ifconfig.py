import os
import json
import unittest
import jc.parsers.ifconfig
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ifconfig.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ifconfig = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-16.04/ifconfig.out'), 'r', encoding='utf-8') as f:
        ubuntu_16_4_ifconfig = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ifconfig.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ifconfig = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ifconfig.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ifconfig = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ifconfig2.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ifconfig2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ifconfig.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ifconfig = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ifconfig2.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ifconfig2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields.out'), 'r', encoding='utf-8') as f:
        osx_freebsd12_ifconfig_extra_fields = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields2.out'), 'r', encoding='utf-8') as f:
        osx_freebsd12_ifconfig_extra_fields2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields3.out'), 'r', encoding='utf-8') as f:
        osx_freebsd12_ifconfig_extra_fields3 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields4.out'), 'r', encoding='utf-8') as f:
        osx_freebsd12_ifconfig_extra_fields4 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ifconfig-long-fields.out'), 'r', encoding='utf-8') as f:
        generic_ifconfig_long_fields = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ifconfig-long-fields2.out'), 'r', encoding='utf-8') as f:
        generic_ifconfig_long_fields2 = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ifconfig.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ifconfig_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-16.04/ifconfig.json'), 'r', encoding='utf-8') as f:
        ubuntu_16_4_ifconfig_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ifconfig.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ifconfig_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ifconfig.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ifconfig_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ifconfig2.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ifconfig2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ifconfig.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ifconfig_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ifconfig2.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ifconfig2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields.json'), 'r', encoding='utf-8') as f:
        freebsd12_ifconfig_extra_fields_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields2.json'), 'r', encoding='utf-8') as f:
        freebsd12_ifconfig_extra_fields2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields3.json'), 'r', encoding='utf-8') as f:
        freebsd12_ifconfig_extra_fields3_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/ifconfig-extra-fields4.json'), 'r', encoding='utf-8') as f:
        freebsd12_ifconfig_extra_fields4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ifconfig-long-fields.json'), 'r', encoding='utf-8') as f:
        generic_ifconfig_long_fields_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ifconfig-long-fields2.json'), 'r', encoding='utf-8') as f:
        generic_ifconfig_long_fields2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ifconfig-free-text.out'), 'r', encoding='utf-8') as f:
        generic_ifconfig_free_text = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ifconfig-free-text.json'), 'r', encoding='utf-8') as f:
        generic_ifconfig_free_text_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/ifconfig-a.out'), 'r', encoding='utf-8') as f:
        freebsd15_ifconfig_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/ifconfig-a.json'), 'r', encoding='utf-8') as f:
        freebsd15_ifconfig_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/ifconfig-f-cidr-a.out'), 'r', encoding='utf-8') as f:
        freebsd15_ifconfig_f_cidr_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/ifconfig-f-cidr-a.json'), 'r', encoding='utf-8') as f:
        freebsd15_ifconfig_f_cidr_a_json = json.loads(f.read())

    def test_ifconfig_nodata(self):
        """
        Test 'ifconfig' with no data
        """
        self.assertEqual(jc.parsers.ifconfig.parse('', quiet=True), [])

    def test_ifconfig_centos_7_7(self):
        """
        Test 'ifconfig' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.centos_7_7_ifconfig, quiet=True), self.centos_7_7_ifconfig_json)

    def test_ifconfig_ubuntu_16_4(self):
        """
        Test 'ifconfig' on Ubuntu 16.4
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.ubuntu_16_4_ifconfig, quiet=True), self.ubuntu_16_4_ifconfig_json)

    def test_ifconfig_ubuntu_18_4(self):
        """
        Test 'ifconfig' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.ubuntu_18_4_ifconfig, quiet=True), self.ubuntu_18_4_ifconfig_json)

    def test_ifconfig_osx_10_11_6(self):
        """
        Test 'ifconfig' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_10_11_6_ifconfig, quiet=True), self.osx_10_11_6_ifconfig_json)

    def test_ifconfig_osx_10_11_6_2(self):
        """
        Test 'ifconfig' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_10_11_6_ifconfig2, quiet=True), self.osx_10_11_6_ifconfig2_json)

    def test_ifconfig_osx_10_14_6(self):
        """
        Test 'ifconfig' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_10_14_6_ifconfig, quiet=True), self.osx_10_14_6_ifconfig_json)

    def test_ifconfig_osx_10_14_6_2(self):
        """
        Test 'ifconfig' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_10_14_6_ifconfig2, quiet=True), self.osx_10_14_6_ifconfig2_json)

    def test_ifconfig_freebsd_extra_fields(self):
        """
        Test 'ifconfig' on freebsd12
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_freebsd12_ifconfig_extra_fields, quiet=True), self.freebsd12_ifconfig_extra_fields_json)

    def test_ifconfig_freebsd_extra_fields2(self):
        """
        Test 'ifconfig' on freebsd12 with other fields
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_freebsd12_ifconfig_extra_fields2, quiet=True), self.freebsd12_ifconfig_extra_fields2_json)

    def test_ifconfig_freebsd_extra_fields3(self):
        """
        Test 'ifconfig' on freebsd12 with other extra fields
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_freebsd12_ifconfig_extra_fields3, quiet=True), self.freebsd12_ifconfig_extra_fields3_json)

    def test_ifconfig_freebsd_extra_fields4(self):
        """
        Test 'ifconfig' on freebsd12 with lane fields
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.osx_freebsd12_ifconfig_extra_fields4, quiet=True), self.freebsd12_ifconfig_extra_fields4_json)

    def test_ifconfig_long_fields(self):
        """
        Test 'ifconfig' with long descriptions, option lists, padded
        transceiver fields, and whitespace-only lines (FreeBSD and Linux)
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.generic_ifconfig_long_fields, quiet=True), self.generic_ifconfig_long_fields_json)

    def test_ifconfig_long_fields2(self):
        """
        Test 'ifconfig' with padded fields and whitespace-only lines
        (Linux tun, FreeBSD hwaddr/media, OpenBSD)
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.generic_ifconfig_long_fields2, quiet=True), self.generic_ifconfig_long_fields2_json)

    def test_ifconfig_hex_mask_all_zeros(self):
        """
        Test 'ifconfig' with 0x00000000 netmask (FreeBSD/macOS hex format).
        Regression test: lstrip('0x') incorrectly strips leading '0' chars
        from the hex digits, producing wrong mask for all-zero masks.
        """
        data = (
            'lo0: flags=8049<UP,LOOPBACK,RUNNING,MULTICAST> mtu 16384\n'
            '\toptions=1203<RXCSUM,TXCSUM,TXSTATUS,SW_TIMESTAMP>\n'
            '\tinet 192.168.1.1 netmask 0x00000000\n'
        )
        result = jc.parsers.ifconfig.parse(data, quiet=True)
        self.assertEqual(result[0]['ipv4_mask'], '0.0.0.0')
        self.assertEqual(result[0]['ipv4'][0]['mask'], '0.0.0.0')

    def test_ifconfig_utun_ipv4(self):
        """
        Test 'ifconfig' with ipv4 utun addresses (macOS)
        """
        data = r'''utun2: flags=8051<UP,POINTOPOINT,RUNNING,MULTICAST> mtu 1400
    inet 10.85.40.243 --> 10.85.40.243 netmask 0xffffffff
    inet6 fe80::3af9:d3ff:fe69:1732%utun2 prefixlen 64 scopeid 0xd
    inet6 fdae:f7e0:9f37:64::146 prefixlen 128
    nd6 options=201<PERFORMNUD,DAD>'''
        expected = [{"name":"utun2","flags":32849,"state":["UP","POINTOPOINT","RUNNING","MULTICAST"],"mtu":1400,"type":None,"mac_addr":None,"ipv4_addr":"10.85.40.243","ipv4_mask":"255.255.255.255","ipv4_bcast":None,"ipv6_addr":"fdae:f7e0:9f37:64::146","ipv6_mask":128,"ipv6_scope":None,"ipv6_type":None,"metric":None,"rx_packets":None,"rx_errors":None,"rx_dropped":None,"rx_overruns":None,"rx_frame":None,"tx_packets":None,"tx_errors":None,"tx_dropped":None,"tx_overruns":None,"tx_carrier":None,"tx_collisions":None,"rx_bytes":None,"tx_bytes":None,"ipv6_scope_id":None,"nd6_options":513,"nd6_flags":["PERFORMNUD","DAD"],"ipv4":[{"address":"10.85.40.243","mask":"255.255.255.255"}],"ipv6":[{"address":"fe80::3af9:d3ff:fe69:1732","scope_id":"utun2","mask":64,"scope":"0xd"},{"address":"fdae:f7e0:9f37:64::146","scope_id":None,"mask":128,"scope":None}]}]
        self.assertEqual(jc.parsers.ifconfig.parse(data, quiet=True), expected)

    def test_ifconfig_free_text(self):
        """
        Test 'ifconfig' with an SSID and a description that look like other lines
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.generic_ifconfig_free_text, quiet=True), self.generic_ifconfig_free_text_json)


    def test_ifconfig_openbsd_lladdr_and_media_without_flags(self):
        """
        Test 'ifconfig' on OpenBSD with lladdr and a media line without <flags>
        """
        data = (
            'em0: flags=8843<UP,BROADCAST,RUNNING,SIMPLEX,MULTICAST> mtu 1500\n'
            '\tlladdr 00:0c:29:12:34:56\n'
            '\tindex 1 priority 0 llprio 3\n'
            '\tgroups: egress\n'
            '\tmedia: Ethernet autoselect (1000baseT full-duplex)\n'
            '\tstatus: active\n'
            '\tinet 192.168.1.10 netmask 0xffffff00 broadcast 192.168.1.255\n'
            'en0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500\n'
            '\tether ac:de:48:00:13:23\n'
            '\tmedia: autoselect\n'
            '\tstatus: active\n'
            'en1: flags=8963<UP,BROADCAST,SMART,RUNNING,PROMISC,SIMPLEX,MULTICAST> mtu 1500\n'
            '\tmedia: autoselect <full-duplex>\n'
            '\tstatus: inactive\n'
        )
        result = jc.parsers.ifconfig.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['em0', 'en0', 'en1'])
        self.assertEqual(result[0]['mac_addr'], '00:0c:29:12:34:56')
        self.assertEqual(result[0]['media'], 'Ethernet autoselect (1000baseT full-duplex)')
        self.assertNotIn('media_flags', result[0])
        self.assertEqual(result[0]['status'], 'active')
        self.assertEqual(result[0]['ipv4_addr'], '192.168.1.10')
        self.assertEqual(result[1]['mac_addr'], 'ac:de:48:00:13:23')
        self.assertEqual(result[1]['media'], 'autoselect')
        self.assertEqual((result[2]['media'], result[2]['media_flags']), ('autoselect', ['full-duplex']))


    def test_ifconfig_hex_flags(self):
        """
        Test 'ifconfig' with hexadecimal BSD flags and nd6 options and decimal Linux flags
        """
        data = (
            'cxl0: flags=8c43<UP,BROADCAST,RUNNING,DRV_OACTIVE,SIMPLEX,MULTICAST> metric 0 mtu 1500\n'
            '\toptions=6ec07bb<RXCSUM,TXCSUM,VLAN_MTU,VLAN_HWTAGGING,JUMBO_MTU>\n'
            '\tnd6 options=2b<PERFORMNUD,ACCEPT_RTADV,IFDISABLED,AUTO_LINKLOCAL>\n'
            'en0: flags=8863<UP,BROADCAST,SMART,RUNNING,SIMPLEX,MULTICAST> mtu 1500\n'
            '\tnd6 options=201<PERFORMNUD,DAD>\n'
            'ens33: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500\n'
            '        inet 192.168.71.137  netmask 255.255.255.0  broadcast 192.168.71.255\n'
        )
        result = jc.parsers.ifconfig.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['cxl0', 'en0', 'ens33'])
        self.assertEqual(result[0]['flags'], 0x8c43)
        self.assertEqual(result[0]['state'], ['UP', 'BROADCAST', 'RUNNING', 'DRV_OACTIVE', 'SIMPLEX', 'MULTICAST'])
        self.assertEqual(result[0]['options'], '6ec07bb')
        self.assertEqual(result[0]['nd6_options'], 0x2b)
        self.assertEqual(result[0]['nd6_flags'], ['PERFORMNUD', 'ACCEPT_RTADV', 'IFDISABLED', 'AUTO_LINKLOCAL'])
        self.assertEqual(result[1]['flags'], 0x8863)
        self.assertEqual(result[1]['nd6_options'], 0x201)
        self.assertEqual(result[2]['flags'], 4163)
        self.assertEqual(result[2]['ipv4_addr'], '192.168.71.137')

        raw = jc.parsers.ifconfig.parse(data, raw=True, quiet=True)
        self.assertEqual([x['flags'] for x in raw], ['8c43', '8863', '4163'])
        self.assertEqual([x.get('nd6_options') for x in raw], ['2b', '201', None])

    def test_ifconfig_linux_ptp_and_scope(self):
        """
        Test net-tools point-to-point address and non-link IPv6 scopes
        """
        data = (
            'tun0      Link encap:UNSPEC  HWaddr 00-00-00-00-00-00-00-00-00-00-00-00-00-00-00-00\n'
            '          inet addr:10.8.0.1  P-t-P:10.8.0.2  Mask:255.255.255.255\n'
            '          inet6 addr: 2001:db8:71::137/64 Scope:Global\n'
            '          UP POINTOPOINT RUNNING NOARP MULTICAST  MTU:1500  Metric:1\n'
            '          RX packets:0 errors:0 dropped:0 overruns:0 frame:0\n'
            '          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0\n'
            '          collisions:0 txqueuelen:100\n'
            '          RX bytes:0 (0.0 b)  TX bytes:0 (0.0 b)\n'
        )
        result = jc.parsers.ifconfig.parse(data, quiet=True)
        self.assertEqual(result[0]['ipv4_addr'], '10.8.0.1')
        self.assertEqual(result[0]['ipv4_mask'], '255.255.255.255')
        self.assertEqual(result[0]['ipv6_addr'], '2001:db8:71::137')
        self.assertEqual(result[0]['ipv6_scope'], 'Global')

    def test_ifconfig_freebsd_empty_flags(self):
        """
        Test a FreeBSD interface with empty flags starts a new interface
        """
        data = (
            'em0: flags=8843<UP,BROADCAST,RUNNING,SIMPLEX,MULTICAST> metric 0 mtu 1500\n'
            '\tinet 10.0.0.2 netmask 0xffffff00 broadcast 10.0.0.255\n'
            '\tnd6 options=29<PERFORMNUD,IFDISABLED,AUTO_LINKLOCAL>\n'
            'enc0: flags=0<> metric 0 mtu 1536\n'
            '\tnd6 options=21<PERFORMNUD,AUTO_LINKLOCAL>\n'
        )
        result = jc.parsers.ifconfig.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['em0', 'enc0'])
        self.assertEqual([x['nd6_options'] for x in result], [41, 33])
        self.assertEqual(result[1]['mtu'], 1536)


    def test_ifconfig_a_freebsd15(self):
        """
        Test 'ifconfig -a' on FreeBSD 15.2 with an epair interface
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_a, quiet=True), self.freebsd15_ifconfig_a_json)

    def test_ifconfig_a_freebsd15_scope_id(self):
        """
        Test 'ifconfig -a' on FreeBSD 15.2: the scope id of a link-local address is split off also when the interface name ends in a letter
        """
        result = jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_a, quiet=True)
        self.assertEqual(result[2]['name'], 'epair0a')
        self.assertEqual(result[2]['ipv6'][0]['address'], 'fe80::5a9c:fcff:fe10:48c2')
        self.assertEqual(result[2]['ipv6'][0]['scope_id'], 'epair0a')
        self.assertEqual(result[0]['ipv6'][0]['scope_id'], 'vtnet0')

    def test_ifconfig_freebsd_vlan_scope_id(self):
        """
        Test a FreeBSD VLAN interface name with a dot in the scope id (hand-made from 'ifconfig -a' on FreeBSD 15.2)
        """
        data = (
            'vtnet0.100: flags=1008843<UP,BROADCAST,RUNNING,SIMPLEX,MULTICAST,LOWER_UP> metric 0 mtu 1500\n'
            '\toptions=80000<LINKSTATE>\n'
            '\tether 52:54:00:12:34:56\n'
            '\tinet6 fe80::5054:ff:fe12:3456%vtnet0.100 prefixlen 64 scopeid 0x5\n'
            '\tgroups: vlan\n'
            '\tnd6 options=21<PERFORMNUD,AUTO_LINKLOCAL>\n'
        )
        result = jc.parsers.ifconfig.parse(data, quiet=True)
        self.assertEqual(result[0]['name'], 'vtnet0.100')
        self.assertEqual(result[0]['ipv6'], [{'address': 'fe80::5054:ff:fe12:3456', 'scope_id': 'vtnet0.100', 'mask': 64, 'scope': '0x5'}])
        self.assertEqual(result[0]['ipv6_addr'], 'fe80::5054:ff:fe12:3456')
        self.assertEqual(result[0]['ipv6_scope_id'], 'vtnet0.100')


    def test_ifconfig_f_cidr_a_freebsd15(self):
        """
        Test 'ifconfig -f inet:cidr,inet6:cidr -a' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_f_cidr_a, quiet=True), self.freebsd15_ifconfig_f_cidr_a_json)

    def test_ifconfig_f_cidr_a_freebsd15_same_as_a(self):
        """
        Test 'ifconfig -f inet:cidr,inet6:cidr -a' on FreeBSD 15.2 gives the same records as 'ifconfig -a' on the same host
        """
        result = jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_f_cidr_a, quiet=True)
        self.assertEqual(result, jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_a, quiet=True))
        self.assertEqual(result[1]['ipv6'][1], {'address': 'fe80::1', 'scope_id': 'lo0', 'mask': 64, 'scope': '0x2'})
        self.assertEqual(result[0]['ipv6'][1], {'address': 'fec0::5054:ff:fe12:3456', 'scope_id': None, 'mask': 64, 'scope': None})
        raw = jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_f_cidr_a, raw=True, quiet=True)
        raw_prefixlen = jc.parsers.ifconfig.parse(self.freebsd15_ifconfig_a, raw=True, quiet=True)
        self.assertEqual([x['ipv6'] for x in raw], [x['ipv6'] for x in raw_prefixlen])


    def test_ifconfig_freebsd15_name_lists(self):
        """
        Test 'ifconfig -l' and 'ifconfig -g epair' on FreeBSD 15.2 (interface names only), which are not supported and raise an error
        """
        for data in ('vtnet0 lo0 epair0a\n', 'epair0a\n'):
            with self.assertRaises(ParseError) as context:
                jc.parsers.ifconfig.parse(data, quiet=True)

            self.assertIn('ifconfig -l', str(context.exception))
            self.assertRaises(ParseError, jc.parsers.ifconfig.parse, data, raw=True, quiet=True)

    def test_ifconfig_s(self):
        """
        Test the interface table of 'ifconfig -s' (net-tools 2.10), which raises a
        ParseError instead of giving an empty result
        """
        data = (
            'Iface      MTU    RX-OK RX-ERR RX-DRP RX-OVR    TX-OK TX-ERR TX-DRP TX-OVR Flg\n'
            'eth0             1400     8997      0      0 0          6740      0      0      0 BMRU\n'
            'lo              65536   199300      0      0 0        199300      0      0      0 LRU\n'
        )
        with self.assertRaisesRegex(ParseError, 'ifconfig -s'):
            jc.parsers.ifconfig.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
