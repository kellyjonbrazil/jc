import contextlib
import io
import os
import unittest
from unittest import mock
import json
from typing import Dict
from jc.parsers.host import parse

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'google': (
                'fixtures/generic/host-google.out',
                'fixtures/generic/host-google.json'),
            'sunet': (
                'fixtures/generic/host-sunet.out',
                'fixtures/generic/host-sunet.json'),
            'soa': (
                'fixtures/generic/host-soa.out',
                'fixtures/generic/host-soa.json'),
            'txt': (
                'fixtures/generic/host-txt.out',
                'fixtures/generic/host-txt.json'),
            'c_refused': (
                'fixtures/generic/host-C-refused.out',
                'fixtures/generic/host-C-refused.json'),
            'concatenated': (
                'fixtures/generic/host-concatenated.out',
                'fixtures/generic/host-concatenated.json'),
            'txt_strings': (
                'fixtures/generic/host-txt-strings.out',
                'fixtures/generic/host-txt-strings.json'),
            'ptr': (
                'fixtures/generic/host-ptr.out',
                'fixtures/generic/host-ptr.json'),
            'ptr_ipv6': (
                'fixtures/generic/host-ptr-ipv6.out',
                'fixtures/generic/host-ptr-ipv6.json'),
            'ns': (
                'fixtures/generic/host-ns.out',
                'fixtures/generic/host-ns.json'),
            'srv': (
                'fixtures/generic/host-srv.out',
                'fixtures/generic/host-srv.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())

    # host cannot run without input (will only display help)
    def test_host_nodata(self):
       """
       Test 'host' with no data
       """
       self.assertEqual(parse('', quiet=True), [])


    def test_host_google(self):
        """
        Test 'host google'
        """
        self.assertEqual(
            parse(self.f_in['google'], quiet=True),
            self.f_json['google']
        )

    def test_host_sunet(self):
        """
        Test 'host sunet'
        """
        self.assertEqual(
            parse(self.f_in['sunet'], quiet=True),
            self.f_json['sunet']
        )

    def test_host_soa(self):
        """
        Test 'host -t soa' (a single SOA line is a single record)
        """
        self.assertEqual(
            parse(self.f_in['soa'], quiet=True),
            self.f_json['soa']
        )

    def test_host_txt_record_words(self):
        """
        Test 'host' with TXT text that contains other record type words
        """
        self.assertEqual(
            parse(self.f_in['txt'], quiet=True),
            self.f_json['txt']
        )

    def test_host_soa_c_mode(self):
        """
        Test 'host -C' with multiple nameservers (one record per SOA line)
        """
        data = (
            'Nameserver 192.0.2.1:\n'
            'example.com has SOA record ns1.example.com. admin.example.com. 1 7200 3600 1209600 3600\n'
            'Nameserver 192.0.2.2:\n'
            'example.com has SOA record ns1.example.com. admin.example.com. 2 7200 3600 1209600 3600\n'
        )
        result = parse(data, quiet=True)
        self.assertEqual([x['nameserver'] for x in result], ['192.0.2.1', '192.0.2.2'])
        self.assertEqual([x['serial'] for x in result], [1, 2])

    def test_host_soa_two_lines(self):
        """
        Test 'host -t soa' with two SOA lines (one record per SOA line)
        """
        data = (
            'example.com has SOA record ns1.example.com. admin.example.com. 1 7200 3600 1209600 3600\n'
            'example.com has SOA record ns2.example.com. admin.example.com. 2 7200 3600 1209600 3600\n'
        )
        result = parse(data, quiet=True)
        self.assertEqual([x['mname'] for x in result], ['ns1.example.com.', 'ns2.example.com.'])
        self.assertEqual([x['serial'] for x in result], [1, 2])

    def test_host_C_ipv6_trailing_colons(self):
        """
        Test 'host -C' with nameserver IPv6 addresses that end with '::'
        """
        data = (
            'Nameserver 2001:db8:53::1:\n'
            '\texample.net has SOA record ns1.example.net. hostmaster.example.net. 2024010101 7200 3600 1209600 300\n'
            'Nameserver 2001:db8:53:::\n'
            '\texample.net has SOA record ns1.example.net. hostmaster.example.net. 2024010101 7200 3600 1209600 300\n'
            'Nameserver :::\n'
            '\texample.net has SOA record ns1.example.net. hostmaster.example.net. 2024010101 7200 3600 1209600 300\n'
        )
        result = parse(data, quiet=True)
        self.assertEqual([x['nameserver'] for x in result], ['2001:db8:53::1', '2001:db8:53::', '::'])
        self.assertEqual(result[1]['zone'], 'example.net')
        self.assertEqual(result[1]['serial'], 2024010101)

    def test_host_C_nameserver_without_soa(self):
        """
        Test 'host -C' with a nameserver that does not answer with an SOA
        record (one record per Nameserver line)
        """
        self.assertEqual(
            parse(self.f_in['c_refused'], quiet=True),
            self.f_json['c_refused']
        )

    def test_host_C_nameserver_without_soa_first_last(self):
        """
        Test 'host -C' where the first and last nameservers, or all of them,
        do not answer with an SOA record
        """
        soa = '\texample.net has SOA record ns1.example.net. hostmaster.example.net. 2024010101 7200 3600 1209600 300\n'
        refused = '\texample.net not found: 5(REFUSED)\n'

        data = (
            'Nameserver 192.0.2.1:\n' + refused
            + 'Nameserver 192.0.2.2:\n' + soa
            + 'Nameserver 192.0.2.3:\n' + refused
        )
        result = parse(data, quiet=True)
        self.assertEqual([x['nameserver'] for x in result], ['192.0.2.1', '192.0.2.2', '192.0.2.3'])
        self.assertEqual(result[0], {'nameserver': '192.0.2.1'})
        self.assertEqual(result[1]['serial'], 2024010101)
        self.assertEqual(result[2], {'nameserver': '192.0.2.3'})

        data = (
            'Nameserver 192.0.2.1:\n' + refused
            + 'Nameserver 192.0.2.2:\n' + refused
        )
        self.assertEqual(
            parse(data, quiet=True),
            [{'nameserver': '192.0.2.1'}, {'nameserver': '192.0.2.2'}]
        )


    def test_host_truncated_soa(self):
        """
        Test a `has SOA record` line that was cut off before its fields (e.g.
        truncated `host -t soa` output). The parser used to raise IndexError
        while indexing the SOA fields; it should skip the incomplete record
        instead of crashing.
        """
        data = 'example.com has SOA record ns1.example.com\n'
        self.assertEqual(parse(data, quiet=True), [{}])

    def test_host_records_do_not_share_lists(self):
        """
        Test 'host' with SOA lines and address lines: each record has its own lists
        """
        data = (
            'example.com has SOA record ns1.example.com. admin.example.com. 1 7200 3600 1209600 3600\n'
            'example.com has address 192.0.2.1\n'
            'example.com has SOA record ns2.example.com. admin.example.com. 2 7200 3600 1209600 3600\n'
            'example.com has address 192.0.2.2\n'
            'example.com has IPv6 address 2001:db8::2\n'
        )
        result = parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['address'], ['192.0.2.1'])
        self.assertEqual(result[1]['address'], ['192.0.2.2'])
        self.assertNotIn('v6-address', result[0])
        self.assertEqual(result[1]['v6-address'], ['2001:db8::2'])
        self.assertIsNot(result[0]['address'], result[1]['address'])

    def test_host_concatenated(self):
        """
        Test the output of two 'host' runs (one record per owner name)
        """
        self.assertEqual(
            parse(self.f_in['concatenated'], quiet=True),
            self.f_json['concatenated']
        )

    def test_host_owner_names(self):
        """
        Test 'host' output with more than one owner name (one record per
        owner name, with only the lines of that name)
        """
        data = (
            'cdn.example.org has address 198.51.100.66\n'
            'cdn.example.org is an alias for www.example.com.\n'
            'www.example.com has IPv6 address 2001:db8::10\n'
            'cdn.example.org mail is handled by 5 mx.example.org.\n'
            'WWW.example.com descriptive text "v=spf1 -all"\n'
            'www.example.com has SOA record ns1.example.com. admin.example.com. 1 7200 3600 1209600 3600\n'
            'example.com has SOA record ns1.example.com. admin.example.com. 2 7200 3600 1209600 3600\n'
        )
        expected = [
            {
                'hostname': 'cdn.example.org',
                'address': ['198.51.100.66'],
                'mail': ['mx.example.org.']
            },
            {
                'hostname': 'www.example.com',
                'v6-address': ['2001:db8::10'],
                'text': ['v=spf1 -all'],
                'zone': 'www.example.com',
                'mname': 'ns1.example.com.',
                'rname': 'admin.example.com.',
                'serial': 1,
                'refresh': 7200,
                'retry': 3600,
                'expire': 1209600,
                'minimum': 3600
            },
            {
                'zone': 'example.com',
                'mname': 'ns1.example.com.',
                'rname': 'admin.example.com.',
                'serial': 2,
                'refresh': 7200,
                'retry': 3600,
                'expire': 1209600,
                'minimum': 3600
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_host_two_soa_owners_then_addresses(self):
        """
        Test two SOA lines of different owner names followed by address
        lines (each address goes to the record of its owner name)
        """
        data = (
            'example.com has SOA record ns1.example.com. admin.example.com. 1 7200 3600 1209600 3600\n'
            'example.org has SOA record ns1.example.org. admin.example.org. 2 7200 3600 1209600 3600\n'
            'example.com has address 192.0.2.1\n'
            'example.org has address 192.0.2.2\n'
        )
        result = parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['zone'], 'example.com')
        self.assertEqual(result[0]['serial'], 1)
        self.assertEqual(result[0]['hostname'], 'example.com')
        self.assertEqual(result[0]['address'], ['192.0.2.1'])
        self.assertEqual(result[1]['zone'], 'example.org')
        self.assertEqual(result[1]['serial'], 2)
        self.assertEqual(result[1]['hostname'], 'example.org')
        self.assertEqual(result[1]['address'], ['192.0.2.2'])

    def test_host_zone_list(self):
        """
        Test 'host -l' (the zone has its name servers, and each host has its
        own addresses)
        """
        data = (
            'example.com name server ns1.example.com.\n'
            'a.example.com has address 192.0.2.1\n'
            'b.example.com has address 192.0.2.2\n'
            'b.example.com has IPv6 address 2001:db8::2\n'
        )
        expected = [
            {'hostname': 'example.com', 'ns': ['ns1.example.com.']},
            {'hostname': 'a.example.com', 'address': ['192.0.2.1']},
            {'hostname': 'b.example.com', 'address': ['192.0.2.2'], 'v6-address': ['2001:db8::2']}
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_host_txt_strings(self):
        """
        Test 'host' with TXT records of several strings, empty strings and
        escaped quotes (only the outer quotes are removed)
        """
        self.assertEqual(
            parse(self.f_in['txt_strings'], quiet=True),
            self.f_json['txt_strings']
        )

    def test_host_txt_quotes(self):
        """
        Test 'host' TXT values that start or end with quotes or escapes
        """
        data = (
            'example.net descriptive text "v=spf1 +a" "ll"\n'
            'example.net descriptive text "" "v=spf1 -all"\n'
            'example.net descriptive text "say \\"hi\\""\n'
        )
        self.assertEqual(
            parse(data, quiet=True)[0]['text'],
            ['v=spf1 +a" "ll', '" "v=spf1 -all', 'say \\"hi\\"']
        )

    def test_host_ptr(self):
        """
        Test the reverse lookup of 'host 8.8.8.8'
        """
        self.assertEqual(
            parse(self.f_in['ptr'], quiet=True),
            self.f_json['ptr']
        )

    def test_host_ptr_ipv6(self):
        """
        Test the reverse lookups of 'host 2606:4700:4700::1111' and 'host 2001:4860:4860::8888'
        """
        self.assertEqual(
            parse(self.f_in['ptr_ipv6'], quiet=True),
            self.f_json['ptr_ipv6']
        )

    def test_host_ptr_ipv6_several(self):
        """
        Test 'host' with an IPv6 address that has more than one name, and with the lookup of a name
        in the same input
        """
        owner = '1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.8.b.d.0.1.0.0.2.ip6.arpa'
        data = (
            'a.example.com has IPv6 address 2001:db8::1\n'
            f'{owner} domain name pointer a.example.com.\n'
            f'{owner} domain name pointer b.example.com.\n'
        )
        self.assertEqual(
            parse(data, quiet=True),
            [
                {
                    'hostname': 'a.example.com',
                    'v6-address': ['2001:db8::1']
                },
                {
                    'hostname': owner,
                    'pointer': ['a.example.com.', 'b.example.com.']
                }
            ]
        )

    def test_host_ptr_several(self):
        """
        Test 'host' with an address that has more than one name
        """
        data = (
            '1.0.0.10.in-addr.arpa domain name pointer a.example.com.\n'
            '1.0.0.10.in-addr.arpa domain name pointer b.example.com.\n'
        )
        self.assertEqual(
            parse(data, quiet=True),
            [
                {
                    'hostname': '1.0.0.10.in-addr.arpa',
                    'pointer': ['a.example.com.', 'b.example.com.']
                }
            ]
        )

    def test_host_ns(self):
        """
        Test 'host -t ns example.com'
        """
        self.assertEqual(
            parse(self.f_in['ns'], quiet=True),
            self.f_json['ns']
        )

    def test_host_srv(self):
        """
        Test 'host -t srv' for two services
        """
        self.assertEqual(
            parse(self.f_in['srv'], quiet=True),
            self.f_json['srv']
        )

    def test_host_srv_raw(self):
        """
        Test 'host -t srv' with raw=True (the numbers stay strings)
        """
        self.assertEqual(
            parse(self.f_in['srv'], raw=True, quiet=True)[0]['srv'],
            [{'priority': '5', 'weight': '0', 'port': '993', 'target': 'imap.gmail.com.'}]
        )

    def test_host_srv_several(self):
        """
        Test 'host -t srv' with several servers for one service, and with a
        line that was cut off
        """
        data = (
            '_sip._tcp.example.com has SRV record 10 60 5060 a.example.com.\n'
            '_sip._tcp.example.com has SRV record 20 0 5060 b.example.com.\n'
            '_sip._tcp.example.com has SRV record 30 0\n'
        )
        self.assertEqual(
            parse(data, quiet=True),
            [
                {
                    'hostname': '_sip._tcp.example.com',
                    'srv': [
                        {'priority': 10, 'weight': 60, 'port': 5060, 'target': 'a.example.com.'},
                        {'priority': 20, 'weight': 0, 'port': 5060, 'target': 'b.example.com.'}
                    ]
                }
            ]
        )

    def test_host_unknown_format_quiet(self):
        """
        Test the 'Unknown format detected.' warning is only printed without quiet
        """
        data = 'example.com has SOA record ns1.example.com.\n'
        for quiet, expected in ((True, ''), (False, 'Unknown format detected.')):
            with self.subTest(quiet=quiet):
                stderr = io.StringIO()
                with mock.patch('sys.platform', 'linux'), contextlib.redirect_stderr(stderr):
                    parse(data, quiet=quiet)
                if expected:
                    self.assertIn(expected, stderr.getvalue())
                else:
                    self.assertEqual(stderr.getvalue(), '')


if __name__ == '__main__':
    unittest.main()
