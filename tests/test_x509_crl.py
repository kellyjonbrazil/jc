import os
import time
import unittest
import json
import jc.parsers.x509_crl
from jc.exceptions import ParseError
from jc.parsers.asn1crypto import pem

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


def _parse_in_tz(parser, data, tz):
    """Parse data with the TZ environment variable set to tz"""
    old_tz = os.environ.get('TZ')
    os.environ['TZ'] = tz
    time.tzset()
    try:
        return parser.parse(data, quiet=True)
    finally:
        if old_tz is None:
            del os.environ['TZ']
        else:
            os.environ['TZ'] = old_tz
        time.tzset()


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl.der'), 'rb') as f:
        x509_crl_der = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl.pem'), 'r', encoding='utf-8') as f:
        x509_crl_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-no-zone.pem'), 'r', encoding='utf-8') as f:
        x509_crl_no_zone_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-multi.pem'), 'r', encoding='utf-8') as f:
        x509_crl_multi_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-general-names.pem'), 'r', encoding='utf-8') as f:
        x509_crl_general_names_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-pem-in-der.der'), 'rb') as f:
        x509_crl_pem_in_der = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-year-zero.pem'), 'r', encoding='utf-8') as f:
        x509_crl_year_zero_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-large-serial.pem'), 'r', encoding='utf-8') as f:
        x509_crl_large_serial_pem = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-der.json'), 'r', encoding='utf-8') as f:
        x509_crl_der_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl.json'), 'r', encoding='utf-8') as f:
        x509_crl_pem_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-no-zone.json'), 'r', encoding='utf-8') as f:
        x509_crl_no_zone_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-multi.json'), 'r', encoding='utf-8') as f:
        x509_crl_multi_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-general-names.json'), 'r', encoding='utf-8') as f:
        x509_crl_general_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-pem-in-der.json'), 'r', encoding='utf-8') as f:
        x509_crl_pem_in_der_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-year-zero.json'), 'r', encoding='utf-8') as f:
        x509_crl_year_zero_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-large-serial.json'), 'r', encoding='utf-8') as f:
        x509_crl_large_serial_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-repeated-names.pem'), 'r', encoding='utf-8') as f:
        x509_crl_repeated_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-crl-repeated-names.json'), 'r', encoding='utf-8') as f:
        x509_crl_repeated_names_json = json.loads(f.read())

    def test_x509_crl_nodata(self):
        """
        Test 'x509_crl' with no data
        """
        self.assertEqual(jc.parsers.x509_crl.parse('', quiet=True), [])

    def test_x509_crl_der(self):
        """
        Test crl file in DER format
        """
        self.assertEqual(jc.parsers.x509_crl.parse(self.x509_crl_der, quiet=True), self.x509_crl_der_json)

    def test_x509_crl_pem(self):
        """
        Test crl file in PEM format
        """
        self.assertEqual(jc.parsers.x509_crl.parse(self.x509_crl_pem, quiet=True), self.x509_crl_pem_json)

    def test_x509_crl_der_single(self):
        """
        Test crl file in DER format returns a list with one crl
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_der, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['tbs_cert_list']['issuer']['common_name'], 'EID-SK 2011')

    def test_x509_crl_multi(self):
        """
        Test 'cat x509-crl-multi.pem' (PEM file with two crls)
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_multi_pem, quiet=True)
        self.assertEqual(result, self.x509_crl_multi_json)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['tbs_cert_list']['issuer']['common_name'], 'Partner CA')
        self.assertIsNone(result[0]['tbs_cert_list']['revoked_certificates'])
        self.assertEqual(result[1]['tbs_cert_list']['issuer']['common_name'], 'Staff CA')
        self.assertEqual(result[1]['tbs_cert_list']['revoked_certificates'][0]['user_certificate_hex'], '1a:2b')

    def test_x509_crl_pem_other_blocks(self):
        """
        Test crl file in PEM format with a block of another type before the crl
        """
        data = '-----BEGIN CERTIFICATE-----\nAAAA\n-----END CERTIFICATE-----\n' + self.x509_crl_pem
        self.assertEqual(jc.parsers.x509_crl.parse(data, quiet=True), self.x509_crl_pem_json)

    def test_x509_crl_pem_no_crl(self):
        """
        Test PEM file without a crl block
        """
        data = '-----BEGIN CERTIFICATE-----\nAAAA\n-----END CERTIFICATE-----\n'
        with self.assertRaises(ParseError):
            jc.parsers.x509_crl.parse(data, quiet=True)

    def test_x509_crl_no_zone(self):
        """
        Test 'cat x509-crl-no-zone.pem' (GeneralizedTime without a time zone)
        """
        self.assertEqual(jc.parsers.x509_crl.parse(self.x509_crl_no_zone_pem, quiet=True), self.x509_crl_no_zone_json)

    @unittest.skipUnless(hasattr(time, 'tzset'), 'time.tzset() is not available')
    def test_x509_crl_no_zone_tz(self):
        """
        Test 'cat x509-crl-no-zone.pem' (GeneralizedTime without a time zone) is read as UTC in any time zone
        """
        for tz in ('UTC', 'Asia/Tokyo'):
            result = _parse_in_tz(jc.parsers.x509_crl, self.x509_crl_no_zone_pem, tz)
            tbs = result[0]['tbs_cert_list']
            self.assertEqual(tbs['this_update'], 2208988800)
            self.assertEqual(tbs['this_update_iso'], '2040-01-01T00:00:00+00:00')
            self.assertEqual(tbs['next_update'], 2209075200)
            self.assertEqual(tbs['next_update_iso'], '2040-01-02T00:00:00+00:00')
            self.assertEqual(tbs['revoked_certificates'][0]['revocation_date'], 1361182932)
            self.assertEqual(result, self.x509_crl_no_zone_json)

    def test_x509_crl_year_zero(self):
        """
        Test 'cat x509-crl-year-zero.pem' (GeneralizedTime in year 0)
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_year_zero_pem, quiet=True)
        tbs = result[0]['tbs_cert_list']
        self.assertEqual(tbs['this_update'], -62167219200)
        self.assertEqual(tbs['this_update_iso'], '0000-01-01T00:00:00+00:00')
        self.assertEqual(tbs['next_update'], -62167132800)
        self.assertEqual(tbs['next_update_iso'], '0000-01-02T00:00:00+00:00')
        invalidity_date = tbs['revoked_certificates'][0]['crl_entry_extensions'][1]
        self.assertEqual(invalidity_date['extn_value'], -62167219200)
        self.assertEqual(invalidity_date['extn_value_iso'], '0000-01-01T00:00:00+00:00')
        self.assertEqual(result, self.x509_crl_year_zero_json)

    def test_x509_crl_general_names(self):
        """
        Test 'cat x509-crl-general-names.pem' (GeneralNames in CRL and CRL entry extensions)
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_general_names_pem, quiet=True)
        self.assertEqual(result, self.x509_crl_general_names_json)
        tbs = result[0]['tbs_cert_list']
        ext = {e['extn_id']: e for e in tbs['crl_extensions']}
        self.assertEqual(ext['issuer_alt_name']['extn_value'], ['ca.example.net', 'http://example.net/'])
        self.assertEqual(ext['issuer_alt_name']['extn_value_general_names'], [
            {'type': 'dns_name', 'value': 'ca.example.net'},
            {'type': 'uniform_resource_identifier', 'value': 'http://example.net/'}
        ])
        idp = ext['issuing_distribution_point']['extn_value']
        self.assertEqual(idp['distribution_point'], ['http://example.com/ca.crl', 'crl.example.com'])
        self.assertEqual(idp['distribution_point_general_names'], [
            {'type': 'uniform_resource_identifier', 'value': 'http://example.com/ca.crl'},
            {'type': 'dns_name', 'value': 'crl.example.com'}
        ])
        self.assertEqual(list(idp)[:2], ['distribution_point', 'distribution_point_general_names'])
        self.assertTrue(idp['indirect_crl'])
        entry = {e['extn_id']: e for e in tbs['revoked_certificates'][0]['crl_entry_extensions']}
        other_ca = {'country_name': 'US', 'organization_name': 'Example Org', 'common_name': 'Other Example CA'}
        self.assertEqual(entry['certificate_issuer'], {
            'extn_id': 'certificate_issuer',
            'critical': True,
            'extn_value': [other_ca, 'other-ca.example.net'],
            'extn_value_general_names': [
                {'type': 'directory_name', 'value': other_ca},
                {'type': 'dns_name', 'value': 'other-ca.example.net'}
            ]
        })
        self.assertEqual(entry['crl_reason']['extn_value'], 'key_compromise')

    def test_x509_crl_der_issuing_distribution_point(self):
        """
        Test 'cat x509-crl.der' issuing_distribution_point gets the GeneralName types
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_der, quiet=True)
        ext = {e['extn_id']: e for e in result[0]['tbs_cert_list']['crl_extensions']}
        idp = ext['issuing_distribution_point']['extn_value']
        self.assertEqual(idp['distribution_point'], ['http://www.sk.ee/repository/crls/eid2011.crl'])
        self.assertEqual(idp['distribution_point_general_names'], [
            {'type': 'uniform_resource_identifier', 'value': 'http://www.sk.ee/repository/crls/eid2011.crl'}
        ])

    def test_x509_crl_pem_in_der(self):
        """
        Test 'cat x509-crl-pem-in-der.der' (DER file with the PEM text of another, empty crl in an extension)
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_pem_in_der, quiet=True)
        self.assertEqual(result, self.x509_crl_pem_in_der_json)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['tbs_cert_list']['issuer'], {'common_name': 'Real CA'})
        self.assertEqual(result[0]['tbs_cert_list']['revoked_certificates'][0]['user_certificate_hex'], '12:34')

    def test_x509_crl_pem_in_der_same_as_pem(self):
        """
        Test 'cat x509-crl-pem-in-der.der' gives the same output in PEM armor
        """
        armored = pem.armor('X509 CRL', self.x509_crl_pem_in_der)
        self.assertEqual(jc.parsers.x509_crl.parse(armored, quiet=True), self.x509_crl_pem_in_der_json)


    def test_x509_crl_large_serial(self):
        """
        Test 'cat x509-crl-large-serial.pem' (20 octet revoked and authority key identifier serial numbers)
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_large_serial_pem, quiet=True)
        self.assertEqual(result, self.x509_crl_large_serial_json)
        tbs = result[0]['tbs_cert_list']
        revoked = tbs['revoked_certificates'][0]
        self.assertEqual(revoked['user_certificate'],
                         725647801816968334007829562168122648959637472615)
        self.assertEqual(revoked['user_certificate_hex'],
                         '7f:1b:2c:3d:4e:5f:60:71:82:93:a4:b5:c6:d7:e8:f9:01:23:45:67')
        self.assertEqual(revoked['user_certificate_str'],
                         '725647801816968334007829562168122648959637472615')
        self.assertEqual(tbs['revoked_certificates'][1]['user_certificate_hex'], '01')
        self.assertEqual(tbs['revoked_certificates'][1]['user_certificate_str'], '1')
        aki = tbs['crl_extensions'][0]['extn_value']
        self.assertEqual(aki['authority_cert_serial_number'],
                         '5d:cf:4b:7a:2e:1f:90:c3:a8:b7:6e:5d:4c:3b:2a:19:08:f7:e6:d5')
        self.assertEqual(aki['authority_cert_serial_number_str'],
                         '535558970939914946294381875830290441154076337877')

    def test_x509_crl_serial_number_strings(self):
        """
        Test that every serial number is also written as a string, since many
        JSON readers round large numbers
        """
        for crl_data in (self.x509_crl_large_serial_pem, self.x509_crl_pem, self.x509_crl_multi_pem):
            for record in jc.parsers.x509_crl.parse(crl_data, quiet=True):
                for revoked in record['tbs_cert_list']['revoked_certificates'] or []:
                    self.assertEqual(revoked['user_certificate_str'], str(revoked['user_certificate']))
                    self.assertEqual(int(revoked['user_certificate_hex'].replace(':', ''), 16), revoked['user_certificate'])
                for extension in record['tbs_cert_list']['crl_extensions'] or []:
                    if extension['extn_id'] == 'authority_key_identifier':
                        serial = extension['extn_value']['authority_cert_serial_number']
                        self.assertTrue(serial is None or isinstance(serial, str))

    def test_x509_crl_repeated_names(self):
        """
        Test 'cat x509-crl-repeated-names.pem' (name that repeats CN, serialNumber and O)
        """
        result = jc.parsers.x509_crl.parse(self.x509_crl_repeated_names, quiet=True)
        self.assertEqual(result, self.x509_crl_repeated_names_json)
        tbs = result[0]['tbs_cert_list']
        self.assertEqual(tbs['issuer'], {
            'common_name': ['ca1.example.com', 'ca2.example.org'],
            'serial_number': ['41:31:30:30:31', '42:32:30:30:32'],
            'serial_number_str': ['A1001', 'B2002'],
            'organization_name': ['Example Org One', 'Example Org Two'],
            'country_name': 'US'
        })

if __name__ == '__main__':
    unittest.main()
