import os
import unittest
import json
import jc.parsers.x509_csr
from jc.parsers.asn1crypto import pem

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr.der'), 'rb') as f:
        x509_csr_der = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr.pem'), 'r', encoding='utf-8') as f:
        x509_csr_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-windows.pem'), 'r', encoding='utf-8') as f:
        x509_csr_windows_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-general-names.pem'), 'r', encoding='utf-8') as f:
        x509_csr_general_names_pem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-pem-in-der.der'), 'rb') as f:
        x509_csr_pem_in_der = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-der.json'), 'r', encoding='utf-8') as f:
        x509_csr_der_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr.json'), 'r', encoding='utf-8') as f:
        x509_csr_pem_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-windows.json'), 'r', encoding='utf-8') as f:
        x509_csr_windows_pem_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-general-names.json'), 'r', encoding='utf-8') as f:
        x509_csr_general_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-pem-in-der.json'), 'r', encoding='utf-8') as f:
        x509_csr_pem_in_der_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-repeated-names.pem'), 'r', encoding='utf-8') as f:
        x509_csr_repeated_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/x509-csr-repeated-names.json'), 'r', encoding='utf-8') as f:
        x509_csr_repeated_names_json = json.loads(f.read())

    def test_x509_csr_nodata(self):
        """
        Test 'x509_csr' with no data
        """
        self.assertEqual(jc.parsers.x509_csr.parse('', quiet=True), [])

    def test_x509_csr_der(self):
        """
        Test csr file in DER format
        """
        self.assertEqual(jc.parsers.x509_csr.parse(self.x509_csr_der, quiet=True), self.x509_csr_der_json)

    def test_x509_csr_pem(self):
        """
        Test csr file in PEM format
        """
        self.assertEqual(jc.parsers.x509_csr.parse(self.x509_csr_pem, quiet=True), self.x509_csr_pem_json)

    def test_x509_csr_windows(self):
        """
        Test Windows csr file in PEM format
        """
        self.maxDiff = None
        self.assertEqual(jc.parsers.x509_csr.parse(self.x509_csr_windows_pem, quiet=True), self.x509_csr_windows_pem_json)

    def test_x509_csr_general_names(self):
        """
        Test 'cat x509-csr-general-names.pem' (requested subject_alt_name of several GeneralName types)
        """
        result = jc.parsers.x509_csr.parse(self.x509_csr_general_names_pem, quiet=True)
        self.assertEqual(result, self.x509_csr_general_names_json)
        san = result[0]['certification_request_info']['attributes'][0]['values'][0][0]
        self.assertEqual(san['extn_id'], 'subject_alt_name')
        self.assertEqual(san['extn_value'], [
            'www.example.com',
            'admin@example.com',
            'https://example.com/',
            '192.0.2.20',
            '2001:db8::20',
            '1.2.3.4'
        ])
        self.assertEqual(san['extn_value_general_names'], [
            {'type': 'dns_name', 'value': 'www.example.com'},
            {'type': 'rfc822_name', 'value': 'admin@example.com'},
            {'type': 'uniform_resource_identifier', 'value': 'https://example.com/'},
            {'type': 'ip_address', 'value': '192.0.2.20'},
            {'type': 'ip_address', 'value': '2001:db8::20'},
            {'type': 'registered_id', 'value': '1.2.3.4'}
        ])

    def test_x509_csr_pem_in_der(self):
        """
        Test 'cat x509-csr-pem-in-der.der' (DER file with the PEM text of another csr in a requested extension)
        """
        result = jc.parsers.x509_csr.parse(self.x509_csr_pem_in_der, quiet=True)
        self.assertEqual(result, self.x509_csr_pem_in_der_json)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['certification_request_info']['subject'], {'common_name': 'real.example.com'})

    def test_x509_csr_pem_in_der_same_as_pem(self):
        """
        Test 'cat x509-csr-pem-in-der.der' gives the same output in PEM armor
        """
        armored = pem.armor('CERTIFICATE REQUEST', self.x509_csr_pem_in_der)
        self.assertEqual(jc.parsers.x509_csr.parse(armored, quiet=True), self.x509_csr_pem_in_der_json)


    def test_x509_csr_repeated_names(self):
        """
        Test 'cat x509-csr-repeated-names.pem' (name that repeats CN, serialNumber and O)
        """
        result = jc.parsers.x509_csr.parse(self.x509_csr_repeated_names, quiet=True)
        self.assertEqual(result, self.x509_csr_repeated_names_json)
        tbs = result[0]['certification_request_info']
        self.assertEqual(tbs['subject'], {
            'common_name': ['a.example.com', 'b.example.org'],
            'serial_number': ['41:31:30:30:31', '42:32:30:30:32'],
            'serial_number_str': ['A1001', 'B2002'],
            'organization_name': ['Example Org One', 'Example Org Two'],
            'country_name': 'US'
        })

if __name__ == '__main__':
    unittest.main()
