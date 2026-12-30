import os
import unittest
import json
import jc.parsers.arp

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/arp-an.out'), 'r', encoding='utf-8') as f:
        freebsd15_arp_an = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/arp-an.json'), 'r', encoding='utf-8') as f:
        freebsd15_arp_an_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/arp.out'), 'r', encoding='utf-8') as f:
        centos_7_7_arp = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/arp.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_arp = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/arp-a.out'), 'r', encoding='utf-8') as f:
        centos_7_7_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/arp-a.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/arp-v.out'), 'r', encoding='utf-8') as f:
        centos_7_7_arp_v = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/arp-v.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_arp_v = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/arp-a.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/arp-a.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/arp-a2.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_arp_a2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/arp-a.out'), 'r', encoding='utf-8') as f:
        freebsd_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-address-hostname.out'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_address_hostname = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-8/arp-a.out'), 'r', encoding='utf-8') as f:
        centos8_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/aix-7.1/arp-a.out'), 'r', encoding='utf-8') as f:
        aix_7_1_arp_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.0.1/arp-anl.out'), 'r', encoding='utf-8') as f:
        osx_26_0_1_arp_anl = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.0.1/arp-anl.json'), 'r', encoding='utf-8') as f:
        osx_26_0_1_arp_anl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/arp.json'), 'r', encoding='utf-8') as f:
        centos_7_7_arp_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/arp.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_arp_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/arp-a.json'), 'r', encoding='utf-8') as f:
        centos_7_7_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/arp-a.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/arp-v.json'), 'r', encoding='utf-8') as f:
        centos_7_7_arp_v_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/arp-v.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_arp_v_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/arp-a.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/arp-a.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/arp-a2.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_arp_a2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/arp-a.json'), 'r', encoding='utf-8') as f:
        freebsd12_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-8/arp-a.json'), 'r', encoding='utf-8') as f:
        centos8_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/aix-7.1/arp-a.json'), 'r', encoding='utf-8') as f:
        aix_7_1_arp_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-address-hostname.json'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_address_hostname_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-n-incomplete.out'), 'r', encoding='utf-8') as f:
        generic_arp_linux_n_incomplete = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-n-incomplete.json'), 'r', encoding='utf-8') as f:
        generic_arp_linux_n_incomplete_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-iface-bracket.out'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_iface_bracket = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-keyword-hostname.out'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_keyword_hostname = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-keyword-hostname.json'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_keyword_hostname_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-aix-a-keyword-hostname.out'), 'r', encoding='utf-8') as f:
        generic_arp_aix_a_keyword_hostname = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-aix-a-keyword-hostname.json'), 'r', encoding='utf-8') as f:
        generic_arp_aix_a_keyword_hostname_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-freebsd-a-keyword-hostname.out'), 'r', encoding='utf-8') as f:
        generic_arp_freebsd_a_keyword_hostname = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-freebsd-a-keyword-hostname.json'), 'r', encoding='utf-8') as f:
        generic_arp_freebsd_a_keyword_hostname_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-perm-pub.out'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_perm_pub = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-perm-pub.json'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_perm_pub_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/arp-linux-a-iface-bracket.json'), 'r', encoding='utf-8') as f:
        generic_arp_linux_a_iface_bracket_json = json.loads(f.read())

    def test_arp_nodata(self):
        """
        Test 'arp' with no data
        """
        self.assertEqual(jc.parsers.arp.parse('', quiet=True), [])

    def test_arp_centos_7_7(self):
        """
        Test 'arp' on Centos 7.7
        """
        self.assertEqual(jc.parsers.arp.parse(self.centos_7_7_arp, quiet=True), self.centos_7_7_arp_json)

    def test_arp_ubuntu_18_4(self):
        """
        Test 'arp' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.arp.parse(self.ubuntu_18_4_arp, quiet=True), self.ubuntu_18_4_arp_json)

    def test_arp_a_centos_7_7(self):
        """
        Test 'arp -a' on Centos 7.7
        """
        self.assertEqual(jc.parsers.arp.parse(self.centos_7_7_arp_a, quiet=True), self.centos_7_7_arp_a_json)

    def test_arp_a_ubuntu_18_4(self):
        """
        Test 'arp -a' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.arp.parse(self.ubuntu_18_4_arp_a, quiet=True), self.ubuntu_18_4_arp_a_json)

    def test_arp_v_centos_7_7(self):
        """
        Test 'arp -v' on Centos 7.7
        """
        self.assertEqual(jc.parsers.arp.parse(self.centos_7_7_arp_v, quiet=True), self.centos_7_7_arp_v_json)

    def test_arp_v_ubuntu_18_4(self):
        """
        Test 'arp -v' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.arp.parse(self.ubuntu_18_4_arp_v, quiet=True), self.ubuntu_18_4_arp_v_json)

    def test_arp_a_osx_10_11_6(self):
        """
        Test 'arp -a' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.arp.parse(self.osx_10_11_6_arp_a, quiet=True), self.osx_10_11_6_arp_a_json)

    def test_arp_a_osx_10_14_6(self):
        """
        Test 'arp -a' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.arp.parse(self.osx_10_14_6_arp_a, quiet=True), self.osx_10_14_6_arp_a_json)

    def test_arp_a2_osx_10_14_6(self):
        """
        Test 'arp -a' with entries with no ifscope on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.arp.parse(self.osx_10_14_6_arp_a2, quiet=True), self.osx_10_14_6_arp_a2_json)

    def test_arp_a_freebsd12(self):
        """
        Test 'arp -a' on FreeBSD12
        """
        self.assertEqual(jc.parsers.arp.parse(self.freebsd_arp_a, quiet=True), self.freebsd12_arp_a_json)

    def test_arp_a_centos8(self):
        """
        Test 'arp -a' on CentOS 8 with incomplete hw addresses
        """
        self.assertEqual(jc.parsers.arp.parse(self.centos8_arp_a, quiet=True), self.centos8_arp_a_json)

    def test_arp_a_aix_7_1(self):
        """
        Test 'arp -a' on AIX 7.1 with incomplete hw addresses and permanent ARP
        entries
        """
        self.assertEqual(jc.parsers.arp.parse(self.aix_7_1_arp_a, quiet=True), self.aix_7_1_arp_a_json)

    def test_arp_a_address_hostname(self):
        """
        Test 'arp -a' with a first host name that starts with 'Address'
        """
        self.assertEqual(jc.parsers.arp.parse(self.generic_arp_linux_a_address_hostname, quiet=True), self.generic_arp_linux_a_address_hostname_json)

    def test_arp_n_incomplete(self):
        """
        Test 'arp -n' with incomplete entries that have blank columns
        """
        self.assertEqual(jc.parsers.arp.parse(self.generic_arp_linux_n_incomplete, quiet=True), self.generic_arp_linux_n_incomplete_json)
        self.assertEqual(self.generic_arp_linux_n_incomplete_json[1], {
            'address': '192.168.71.77', 'hwtype': None, 'hwaddress': None,
            'flags_mask': None, 'iface': 'ens33'})

    def test_arp_a_iface_bracket(self):
        """
        Test 'arp -a' on Linux with a first interface name that ends with a
        bracket. (should not be detected as FreeBSD/macOS output)
        """
        self.assertEqual(jc.parsers.arp.parse(self.generic_arp_linux_a_iface_bracket, quiet=True), self.generic_arp_linux_a_iface_bracket_json)

    def test_arp_a_iface_bracket_whitespace(self):
        """
        Test 'arp -a' on Linux with a first interface name that ends with a
        bracket and contains non-ASCII whitespace. Later entries keep their
        own interface and hardware type.
        """
        data = '? (10.9.0.5) at <incomplete> on x\u3000y]\ngateway (192.168.71.2) at 00:50:56:f7:4a:fc [ether] on ens33\n'
        expected = {'name': 'gateway', 'address': '192.168.71.2', 'hwtype': 'ether', 'hwaddress': '00:50:56:f7:4a:fc', 'iface': 'ens33'}
        self.assertEqual(jc.parsers.arp.parse(data, quiet=True)[1], expected)

    def test_arp_a_linux_keyword_hostname(self):
        """
        Test 'arp -a' on linux with host names that are words the parser
        looks for (permanent, expires, <incomplete>) and an interface name
        that contains 'in'
        """
        result = jc.parsers.arp.parse(self.generic_arp_linux_a_keyword_hostname, quiet=True)
        self.assertEqual(result, self.generic_arp_linux_a_keyword_hostname_json)
        self.assertEqual(result[1], {
            'name': 'permanent', 'address': '192.168.71.1', 'hwtype': 'ether',
            'hwaddress': '00:50:56:c0:00:08', 'iface': 'ens33'})
        self.assertEqual(result[3]['hwaddress'], '00:50:56:c0:00:0a')
        self.assertEqual(result[5]['iface'], 'internal0')

    def test_arp_a_aix_keyword_hostname(self):
        """
        Test 'arp -a' on AIX with host names that are words the parser looks
        for (permanent, (incomplete))
        """
        result = jc.parsers.arp.parse(self.generic_arp_aix_a_keyword_hostname, quiet=True)
        self.assertEqual(result, self.generic_arp_aix_a_keyword_hostname_json)
        self.assertEqual([x.get('permanent') for x in result], [True, None, True, None, None])
        self.assertEqual(result[4]['hwaddress'], 'b6:1b:da:7e:1f:2')
        self.assertTrue(all('iface' not in x for x in result))

    def test_arp_a_freebsd_keyword_hostname(self):
        """
        Test 'arp -a' on FreeBSD with host names that are words the parser
        looks for (permanent, expires)
        """
        result = jc.parsers.arp.parse(self.generic_arp_freebsd_a_keyword_hostname, quiet=True)
        self.assertEqual(result, self.generic_arp_freebsd_a_keyword_hostname_json)
        self.assertEqual([x['permanent'] for x in result], [True, False, True, False])
        self.assertEqual([x.get('expires') for x in result], [None, 942, None, 1182])

    def test_arp_a_perm_pub(self):
        """
        Test 'arp -a' on linux with static (PERM) and proxy (PERM PUB)
        entries, which have flags before the interface
        """
        self.assertEqual(jc.parsers.arp.parse(self.generic_arp_linux_a_perm_pub, quiet=True), self.generic_arp_linux_a_perm_pub_json)
        self.assertEqual(self.generic_arp_linux_a_perm_pub_json[2], {
            'name': 'vip', 'address': '10.0.0.6', 'hwtype': None,
            'hwaddress': None, 'iface': 'eth1', 'permanent': True})

    def test_arp_anl_osx_26_0_1(self):
        """
        Test 'arp -anl' on macOS
        """
        self.assertEqual(jc.parsers.arp.parse(self.osx_26_0_1_arp_anl, quiet=True), self.osx_26_0_1_arp_anl_json)

    def test_arp_al_macos_values(self):
        """
        Test 'arp -al' on macOS with an incomplete entry, long expire times
        and a probe count
        """
        data = (
            'Neighbor                Linklayer Address Expire(O) Expire(I)          Netif Refs Prbs\n'
            'router.lan              0:11:32:ab:4:c0   1h0m5s    59s            en0    2    3\n'
            '192.168.1.250           (incomplete)      expired   (none)         en0    1\n'
        )
        self.assertEqual(jc.parsers.arp.parse(data, quiet=True), [
            {'address': 'router.lan', 'hwaddress': '0:11:32:ab:4:c0', 'expires_out': 3605,
             'expires_in': 59, 'iface': 'en0', 'refs': 2, 'probes': 3},
            {'address': '192.168.1.250', 'hwaddress': None, 'expires_out': 0,
             'expires_in': None, 'iface': 'en0', 'refs': 1, 'probes': None}
        ])


    def test_arp_an_freebsd15(self):
        """
        Test 'arp -an' on FreeBSD 15.2 with incomplete entries
        """
        self.assertEqual(jc.parsers.arp.parse(self.freebsd15_arp_an, quiet=True), self.freebsd15_arp_an_json)

    def test_arp_an_freebsd15_incomplete(self):
        """
        Test 'arp -an' on FreeBSD 15.2: an incomplete entry has a null hwaddress, as on linux
        """
        for raw in (False, True):
            result = jc.parsers.arp.parse(self.freebsd15_arp_an, raw=raw, quiet=True)
            self.assertEqual([x['hwaddress'] for x in result if x['address'] in ('10.0.2.98', '10.0.2.99')], [None, None])
            self.assertEqual(result[2]['hwtype'], 'ethernet')
            self.assertEqual(result[2]['iface'], 'vtnet0')


if __name__ == '__main__':
    unittest.main()
