import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_slabinfo

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_slabinfo': (
                'fixtures/linux-proc/slabinfo',
                'fixtures/linux-proc/slabinfo.json'),
            'proc_slabinfo_colon_in_name': (
                'fixtures/linux-proc/slabinfo_colon_in_name',
                'fixtures/linux-proc/slabinfo_colon_in_name.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_slabinfo_nodata(self):
        """
        Test 'proc_slabinfo' with no data
        """
        self.assertEqual(jc.parsers.proc_slabinfo.parse('', quiet=True), [])

    def test_proc_slabinfo(self):
        """
        Test '/proc/slabinfo'
        """
        self.assertEqual(jc.parsers.proc_slabinfo.parse(self.f_in['proc_slabinfo'], quiet=True),
                                                        self.f_json['proc_slabinfo'])

    def test_proc_slabinfo_colon_in_name(self):
        """
        Test '/proc/slabinfo' with names that contain a colon
        """
        self.assertEqual(jc.parsers.proc_slabinfo.parse(self.f_in['proc_slabinfo_colon_in_name'], quiet=True),
                                                        self.f_json['proc_slabinfo_colon_in_name'])


if __name__ == '__main__':
    unittest.main()
