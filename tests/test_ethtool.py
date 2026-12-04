import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc.parsers.ethtool

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.

class MyTests(unittest.TestCase):

    def test_ethtool_nodata(self):
        """
        Test 'ethtool' with no data
        """
        test_utils.run_no_data(self, __file__, {})

    def test_ethtool_all_fixtures(self):
        """
        Test 'ethtool' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_ethtool_long_value_repeated_units(self):
        """
        Test that long values that repeat the first unit of a measurement
        and never have the second unit are parsed in linear time
        """
        for unit in (' mW / ', ' degrees C / '):
            value = '1' + unit * 20000 + '1'
            data = '\tIdentifier : 0x03 (SFP)\n\tLaser output power : ' + value + '\n'
            result = jc.parsers.ethtool.parse(data, quiet=True)
            self.assertEqual(result, {'identifier': '0x03 (SFP)', 'laser_output_power': value})

            data = 'Settings for eth0:\n\tPort: ' + value + '\n'
            result = jc.parsers.ethtool.parse(data, quiet=True)
            self.assertEqual(result, {'name': 'eth0', 'port': value})

    def test_ethtool_non_numeric_units(self):
        """
        Test that a value with units around text that is not a number stays a string
        """
        data = ('\tIdentifier : 0x03 (SFP)\n'
                '\tLaser output power : a mW / b dBm\n'
                '\tModule temperature : x degrees C / y degrees F\n'
                '\tReceiver power : 0.0001 mW / -inf dBm\n')
        self.assertEqual(jc.parsers.ethtool.parse(data, quiet=True),
                         {'identifier': '0x03 (SFP)',
                          'laser_output_power': 'a mW / b dBm',
                          'module_temperature': 'x degrees C / y degrees F',
                          'receiver_power_mw': 0.0001,
                          'receiver_power_dbm': float('-inf')})

    def test_ethtool_module_info_vendor_text(self):
        """
        Test 'ethtool --module-info' where the vendor text from the module
        EEPROM looks like a reading with units. The text fields stay strings
        and the readings are still converted.
        """
        data = ('\tIdentifier                                : 0x18 (QSFP-DD Double Density 8X Pluggable Transceiver (INF-8628))\n'
                '\tVendor name                               : a mW / b dBm\n'
                '\tVendor OUI                                : 00:1b:21\n'
                '\tVendor PN                                 : QDD-400G-DR4 V\n'
                '\tVendor rev                                : 1 V\n'
                '\tVendor SN                                 : 12345 mA\n'
                '\tDate code                                 : 230 5 mA\n'
                '\tCLEI code                                 : CMUIAA 1 V\n'
                '\tModule temperature                        : 34.99 degrees C / 94.99 degrees F\n'
                '\tModule voltage                            : 3.2995 V\n')
        expected = {
            'identifier': '0x18 (QSFP-DD Double Density 8X Pluggable Transceiver (INF-8628))',
            'vendor_name': 'a mW / b dBm',
            'vendor_oui': '00:1b:21',
            'vendor_pn': 'QDD-400G-DR4 V',
            'vendor_rev': '1 V',
            'vendor_sn': '12345 mA',
            'date_code': '230 5 mA',
            'clei_code': 'CMUIAA 1 V',
            'module_temperature_celsius': 34.99,
            'module_temperature_farenheit': 94.99,
            'module_voltage_v': 3.2995
        }
        self.assertEqual(jc.parsers.ethtool.parse(data, quiet=True), expected)

    def test_ethtool_module_info_single_list_values(self):
        """
        Test 'ethtool --module-info' where a key that ethtool prints once per
        value has one value. It is a list, like it is with several values
        """
        data = ('\tIdentifier                                : 0x0d (QSFP+)\n'
                '\tExtended identifier description           : 1.5W max. Power consumption\n'
                '\tTransceiver type                          : 40G Ethernet: 40G Base-SR4\n'
                '\tVendor name                               : EDGE\n'
                '\tOption                                    : RX_LOS implemented\n')
        expected = {
            'identifier': '0x0d (QSFP+)',
            'extended_identifier_description': ['1.5W max. Power consumption'],
            'transceiver_type': ['40G Ethernet: 40G Base-SR4'],
            'vendor_name': 'EDGE',
            'option': ['RX_LOS implemented']
        }
        self.assertEqual(jc.parsers.ethtool.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.ethtool.parse(data, raw=True, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
