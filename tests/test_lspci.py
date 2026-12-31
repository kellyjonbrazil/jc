import os
import unittest
import json
from typing import Dict
import jc.parsers.lspci
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'ubuntu_20_10_lspci_mmv': (
                'fixtures/ubuntu-20.10/lspci-mmv.out',
                'fixtures/ubuntu-20.10/lspci-mmv.json'),
            'ubuntu_20_10_lspci_nmmv': (
                'fixtures/ubuntu-20.10/lspci-nmmv.out',
                'fixtures/ubuntu-20.10/lspci-nmmv.json'),
            'ubuntu_20_10_lspci_nnmmv': (
                'fixtures/ubuntu-20.10/lspci-nnmmv.out',
                'fixtures/ubuntu-20.10/lspci-nnmmv.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_lspci_nodata(self):
        """
        Test 'lspci' with no data
        """
        self.assertEqual(jc.parsers.lspci.parse('', quiet=True), [])

    def test_lspci_mmv_ubuntu_20_10(self):
        """
        Test 'lspci -mmv' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.lspci.parse(self.f_in['ubuntu_20_10_lspci_mmv'], quiet=True),
                                                self.f_json['ubuntu_20_10_lspci_mmv'])

    def test_lspci_nmmv_ubuntu_20_10(self):
        """
        Test 'lspci -nmmv' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.lspci.parse(self.f_in['ubuntu_20_10_lspci_nmmv'], quiet=True),
                                                self.f_json['ubuntu_20_10_lspci_nmmv'])

    def test_lspci_nnmmv_ubuntu_20_10(self):
        """
        Test 'lspci -nnmmv' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.lspci.parse(self.f_in['ubuntu_20_10_lspci_nnmmv'], quiet=True),
                                                self.f_json['ubuntu_20_10_lspci_nnmmv'])

    def test_lspci_unsupported_options(self):
        """
        Test 'lspci', 'lspci -mm' and 'lspci -vm', which raise a ParseError instead of giving one
        object for all devices
        """
        for data in (
            '00:00.0 Host bridge: Intel Corporation Coffee Lake HOST and DRAM Controller (rev 0b)\n'
            '00:14.2 RAM memory: Intel Corporation Cannon Point-LP Shared SRAM (rev 30)\n',
            '00:14.2 "RAM memory" "Intel Corporation" "Cannon Point-LP Shared SRAM" -r30 "" ""\n',
            'Device:\t00:14.2\nClass:\tRAM memory\nVendor:\tIntel Corporation\n'
        ):
            with self.subTest(data=data):
                with self.assertRaisesRegex(ParseError, 'Not lspci -mmv data'):
                    jc.parsers.lspci.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
