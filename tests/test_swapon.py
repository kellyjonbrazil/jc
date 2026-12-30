import os
import unittest
import json
from typing import Dict
from jc.parsers.swapon import parse
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class Swapon(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            "swapon_all": ("fixtures/generic/swapon-all-v1.out", "fixtures/generic/swapon-all-v1.json"),
            "swapon_all_v2": ("fixtures/generic/swapon-all-v2.out", "fixtures/generic/swapon-all-v2.json"),
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), "r", encoding="utf-8") as a, open(
                os.path.join(THIS_DIR, filepaths[1]), "r", encoding="utf-8"
            ) as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())

    def test_swapon_nodata(self):
        """
        Test 'swapon' with no data
        """
        self.assertEqual(parse('', quiet=True), [])

    def test_swapon_decimal_size(self):
        """
        Test 'swapon' with a human-readable size that is not a whole number
        """
        data = 'NAME      TYPE SIZE USED PRIO\n/swap.img file   4G 2.2G   -1\n'
        self.assertEqual(parse(data, quiet=True), [{
            'name': '/swap.img', 'type': 'file', 'size': 4294967296, 'used': 2362232012, 'priority': -1
        }])

    def test_swapon_bytes(self):
        """
        Test 'swapon --show --bytes', where sizes are plain byte counts
        """
        data = 'NAME      TYPE       SIZE      USED PRIO\n/swap.img file 8222928896 524288000   -2\n'
        self.assertEqual(parse(data, quiet=True), [{
            'name': '/swap.img', 'type': 'file', 'size': 8222928896, 'used': 524288000, 'priority': -2
        }])

    def test_swapon_header_only(self):
        """
        Test 'swapon -s' (or /proc/swaps) without swap areas: only the header line
        """
        data = 'Filename\t\t\t\tType\t\tSize\t\tUsed\t\tPriority\n'
        self.assertEqual(parse(data, quiet=True), [])

    def test_swapon_noheadings(self):
        """
        Test 'swapon --show --noheadings' and 'swapon --show=SIZE,NAME --noheadings'
        (util-linux 2.41.6 and 2.42.4), which are not supported and raise an error
        """
        for data in ('/dev/zram0 partition 7.7G 2.9G 100\n', '7.7G /dev/zram0\n'):
            with self.assertRaisesRegex(ParseError, 'swapon --noheadings'):
                parse(data, quiet=True)

            with self.assertRaisesRegex(ParseError, 'swapon --noheadings'):
                parse(data, raw=True, quiet=True)

    def test_swapon_all(self):
        """
        Test 'swapon --output-all'
        """
        self.assertEqual(parse(self.f_in["swapon_all"], quiet=True), self.f_json["swapon_all"])

    def test_swapon_all_v2(self):
        """
        Test 'swapon --output-all'
        """
        self.assertEqual(parse(self.f_in["swapon_all_v2"], quiet=True), self.f_json["swapon_all_v2"])


if __name__ == "__main__":
    unittest.main()
