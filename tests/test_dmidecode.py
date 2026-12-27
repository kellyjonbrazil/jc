import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.dmidecode

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # new input/output fixtures
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-multiple-descriptions.out'), 'r', encoding='utf-8') as f:
        generic_dmidecode_multiple_descriptions = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-multiple-descriptions.json'), 'r', encoding='utf-8') as f:
        generic_dmidecode_multiple_descriptions_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-quiet.out'), 'r', encoding='utf-8') as f:
        generic_dmidecode_quiet = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-quiet.json'), 'r', encoding='utf-8') as f:
        generic_dmidecode_quiet_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-long-handle-numbers.out'), 'r', encoding='utf-8') as f:
        generic_dmidecode_long_handle_numbers = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-colon-values.out'), 'r', encoding='utf-8') as f:
        generic_dmidecode_colon_values = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-colon-values.json'), 'r', encoding='utf-8') as f:
        generic_dmidecode_colon_values_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-repeated-keys.out'), 'r', encoding='utf-8') as f:
        generic_dmidecode_repeated_keys = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/dmidecode-repeated-keys.json'), 'r', encoding='utf-8') as f:
        generic_dmidecode_repeated_keys_json = json.loads(f.read())

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/dmidecode.out'), 'r', encoding='utf-8') as f:
        centos_7_7_dmidecode = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/dmidecode.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_dmidecode = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/fedora32/dmidecode.out'), 'r', encoding='utf-8') as f:
        fedora32_dmidecode = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/dmidecode.json'), 'r', encoding='utf-8') as f:
        centos_7_7_dmidecode_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/dmidecode.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_dmidecode_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/fedora32/dmidecode.json'), 'r', encoding='utf-8') as f:
        fedora32_dmidecode_json = json.loads(f.read())


    def test_dmidecode_nodata(self):
        """
        Test 'dmidecode' with no data
        """
        self.assertEqual(jc.parsers.dmidecode.parse('', quiet=True), [])

    def test_dmidecode_centos_7_7(self):
        """
        Test 'dmidecode' on Centos 7.7
        """
        self.assertEqual(jc.parsers.dmidecode.parse(self.centos_7_7_dmidecode, quiet=True), self.centos_7_7_dmidecode_json)

    def test_dmidecode_ubuntu_18_4(self):
        """
        Test 'dmidecode' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.dmidecode.parse(self.ubuntu_18_4_dmidecode, quiet=True), self.ubuntu_18_4_dmidecode_json)

    def test_dmidecode_fedora32(self):
        """
        Test 'dmidecode' on Fedora 32
        """
        self.assertEqual(jc.parsers.dmidecode.parse(self.fedora32_dmidecode, quiet=True), self.fedora32_dmidecode_json)

    def test_dmidecode_multiple_descriptions(self):
        """
        Test 'dmidecode' with many descriptions under a single handle
        """
        self.assertEqual(jc.parsers.dmidecode.parse(self.generic_dmidecode_multiple_descriptions, quiet=True), self.generic_dmidecode_multiple_descriptions_json)

    def test_dmidecode_malformed_handle(self):
        """
        Test 'dmidecode' with malformed Handle lines (raises ParseError)
        """
        handles = [
            'Handle 0x1, DMI type 0, 24 bytes',
            'Handle 0xZZZZ, DMI type 0, 24 bytes',
            'Handle 0x0000 DMI type 0, 24 bytes',
            'Handle 0x0000, DMI type -1, 24 bytes',
            'Handle 0x0000, DMI type 0, 24 bytes bytes',
            'Handle 0x0000, DMI type 1000, 24 bytes',
            'Handle 0x0000, DMI type 0, 1000 bytes',
            'Handle 0x0000, DMI type ' + '9' * 4300 + ', 24 bytes',
            'Handle 0x0000, DMI type 0, ' + '9' * 4300 + ' bytes',
            'Handle ' + 'x' * 5000 + ' a b c d bytes'
        ]

        for handle in handles:
            with self.subTest(handle[:60]):
                data = 'Getting SMBIOS data from sysfs.\n\n' + handle + '\nBIOS Information\n\tVendor: Acme\n\nBIOS Language\n'
                with self.assertRaises(ParseError):
                    jc.parsers.dmidecode.parse(data, quiet=True)

    def test_dmidecode_long_handle_numbers(self):
        """
        Test 'dmidecode' with a type and bytes in the Handle line that are
        too long for 8-bit values (raises ParseError instead of copying the
        numbers into the entry of every description under the handle)
        """
        self.assertRaises(ParseError, jc.parsers.dmidecode.parse, self.generic_dmidecode_long_handle_numbers, quiet=True)
        self.assertRaises(ParseError, jc.parsers.dmidecode.parse, self.generic_dmidecode_long_handle_numbers, raw=True, quiet=True)

    def test_dmidecode_handle_fields(self):
        """
        Test 'dmidecode' handle, type, and bytes fields, including repeated
        descriptions under the same handle
        """
        data = 'Getting SMBIOS data from sysfs.\n\nHandle 0x00aB, DMI type 11, 5 bytes\nOEM Strings\n\tString 1: a\nSecond Description\n\tString 2: b\n\n'
        expected = [
            {'handle': '0x00aB', 'type': 11, 'bytes': 5, 'description': 'OEM Strings', 'values': {'string_1': 'a'}},
            {'handle': '0x00aB', 'type': 11, 'bytes': 5, 'description': 'Second Description', 'values': {'string_2': 'b'}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)

        # largest values of the 16-bit handle and the 8-bit type and bytes
        data = 'Getting SMBIOS data from sysfs.\n\nHandle 0xFFFF, DMI type 255, 255 bytes\nOEM-specific Type\n\n'
        expected = [
            {'handle': '0xFFFF', 'type': 255, 'bytes': 255, 'description': 'OEM-specific Type', 'values': None}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)

    def test_dmidecode_header_rows(self):
        """
        Test 'dmidecode' header rows are skipped up to the first blank line,
        and input with no blank line yields no output
        """
        data = 'line 1\nline 2\nline 3\n\nHandle 0x0000, DMI type 0, 24 bytes\nBIOS Information\n\tVendor: Acme\n\n'
        expected = [
            {'handle': '0x0000', 'type': 0, 'bytes': 24, 'description': 'BIOS Information', 'values': {'vendor': 'Acme'}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.dmidecode.parse('line 1\nline 2\nline 3', quiet=True), [])

    def test_dmidecode_data_lines(self):
        """
        Test 'dmidecode' indented data lines under a key
        """
        data = 'hdr\n\nHandle 0x0001, DMI type 1, 8 bytes\nSystem\n\tKey: v\n\t\tdata 1\n\t\tdata 2\n\tOther: x\n\n'
        expected = [
            {'handle': '0x0001', 'type': 1, 'bytes': 8, 'description': 'System',
             'values': {'key': 'v', 'key_data': ['data 1', 'data 2'], 'other': 'x'}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)

    def test_dmidecode_data_lines_at_end_of_input(self):
        """
        Test 'dmidecode' indented data lines at the very end of input
        (no trailing blank line)
        """
        data = 'hdr\n\nHandle 0x0001, DMI type 1, 8 bytes\nSystem\n\tKey: v\n\t\tdata 1\n\t\tdata 2'
        expected = [
            {'handle': '0x0001', 'type': 1, 'bytes': 8, 'description': 'System',
             'values': {'key': 'v', 'key_data': ['data 1', 'data 2']}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)

    def test_dmidecode_quiet(self):
        """
        Test 'dmidecode -q -t 0,1,2' (no header rows or Handle lines)
        """
        result = jc.parsers.dmidecode.parse(self.generic_dmidecode_quiet, quiet=True)
        self.assertEqual(result, self.generic_dmidecode_quiet_json)
        self.assertEqual([x['description'] for x in result],
                         ['BIOS Information', 'System Information', 'Base Board Information'])
        self.assertEqual(result[0]['values']['vendor'], 'Phoenix Technologies LTD')
        self.assertEqual(result[0]['values']['firmware_revision'], '0.0')

    def test_dmidecode_quiet_multiple_descriptions(self):
        """
        Test 'dmidecode -q' with an entry that has a second description
        """
        data = 'BIOS Information\n\tVendor: Acme\n\nOEM Strings\n\tString 1: a\nSecond Description\n\tString 2: b\n\n'
        expected = [
            {'description': 'BIOS Information', 'values': {'vendor': 'Acme'}},
            {'description': 'OEM Strings', 'values': {'string_1': 'a'}},
            {'description': 'Second Description', 'values': {'string_2': 'b'}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)

    def test_dmidecode_colon_values(self):
        """
        Test 'dmidecode' with values that are blank or end with a colon
        """
        result = jc.parsers.dmidecode.parse(self.generic_dmidecode_colon_values, quiet=True)
        self.assertEqual(result, self.generic_dmidecode_colon_values_json)
        self.assertEqual(result[0]['values']['characteristics'],
                         ['ISA is supported', 'PCI is supported', 'Boot from CD is supported'])
        self.assertEqual(result[1]['values']['serial_number'], 'VM-0042:')
        self.assertEqual(result[2]['values']['asset_tag'], 'rack 12: slot 3:')

    def test_dmidecode_value_ends_with_colon(self):
        """
        Test 'dmidecode' values that are blank or end with a colon are kept
        as strings and are not mistaken for the heading of a list
        """
        data = 'hdr\n\nHandle 0x0001, DMI type 1, 8 bytes\nSystem\n\tVersion: \n\tSerial Number: ABC:\n\tAsset Tag:    \n\tOption: :\n\tFeatures:\n\t\tone\n\t\ttwo:\n\n'
        expected = [
            {'handle': '0x0001', 'type': 1, 'bytes': 8, 'description': 'System',
             'values': {'version': '', 'serial_number': 'ABC:', 'asset_tag': '', 'option': ':', 'features': ['one', 'two:']}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.dmidecode.parse(data, raw=True, quiet=True)[0]['values'], expected[0]['values'])

    def test_dmidecode_repeated_keys(self):
        """
        Test 'dmidecode' with a host interface that has two protocol records
        (one `Protocol ID` line for each) and an HPE microcode patch table
        (one `CPU ID` line for each patch)
        """
        result = jc.parsers.dmidecode.parse(self.generic_dmidecode_repeated_keys, quiet=True)
        self.assertEqual(result, self.generic_dmidecode_repeated_keys_json)
        self.assertEqual(result[0]['values']['protocol_id'], '04 (Redfish over IP)')
        self.assertEqual(result[0]['values']['protocol_id_data'][7], 'IPv4 Redfish Service Address: 169.254.3.1')
        self.assertEqual(len(result[0]['values']['protocol_id_data']), 12)
        self.assertEqual(result[0]['values']['protocol_id_2'], '02 (IPMI)')
        self.assertNotIn('protocol_id_2_data', result[0]['values'])
        self.assertEqual(result[1]['values'], {
            'cpu_id': 'Type 0, Family 6, Model 85, Stepping 4',
            'cpu_id_data': ['Date: 2023-03-06', 'Patch: 0x2007006'],
            'cpu_id_2': 'Type 0, Family 6, Model 85, Stepping 6',
            'cpu_id_2_data': ['Date: 2023-03-17', 'Patch: 0x4003604'],
            'cpu_id_3': 'Type 0, Family 6, Model 85, Stepping 7',
            'cpu_id_3_data': ['Date: 2023-03-17', 'Patch: 0x5003604']
        })

    def test_dmidecode_repeated_key_numbering(self):
        """
        Test 'dmidecode' repeated keys with and without data lines, a key
        that already has the next number, and a new entry starting over
        """
        data = 'hdr\n\nHandle 0x0001, DMI type 42, 8 bytes\nHost Interface\n\tProtocol ID: 04\n\t\ta\n\tProtocol ID: 02\n\tProtocol ID 3: x\n\tProtocol ID: 03\n\t\tb\n\nHandle 0x0002, DMI type 42, 8 bytes\nHost Interface\n\tProtocol ID: 02\n\tProtocol ID: 04\nSecond Description\n\tProtocol ID: 05\n\n'
        expected = [
            {'handle': '0x0001', 'type': 42, 'bytes': 8, 'description': 'Host Interface',
             'values': {'protocol_id': '04', 'protocol_id_data': ['a'], 'protocol_id_2': '02',
                        'protocol_id_3': 'x', 'protocol_id_4': '03', 'protocol_id_4_data': ['b']}},
            {'handle': '0x0002', 'type': 42, 'bytes': 8, 'description': 'Host Interface',
             'values': {'protocol_id': '02', 'protocol_id_2': '04'}},
            {'handle': '0x0002', 'type': 42, 'bytes': 8, 'description': 'Second Description',
             'values': {'protocol_id': '05'}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)

    def test_dmidecode_repeated_multiline_key(self):
        """
        Test 'dmidecode' entry that repeats a multi-line key
        """
        data = 'hdr\n\nHandle 0x0001, DMI type 1, 8 bytes\nSystem\n\tItems:\n\t\ta\n\tItems:\n\t\tb\n\tItems: 1\n\n'
        expected = [
            {'handle': '0x0001', 'type': 1, 'bytes': 8, 'description': 'System',
             'values': {'items': ['a'], 'items_2': ['b'], 'items_3': '1'}}
        ]
        self.assertEqual(jc.parsers.dmidecode.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
