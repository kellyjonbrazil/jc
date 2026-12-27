import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_net_igmp

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_net_igmp': (
                'fixtures/linux-proc/net_igmp',
                'fixtures/linux-proc/net_igmp.json'),
            'proc_net_igmp_more': (
                'fixtures/linux-proc/net_igmp_more',
                'fixtures/linux-proc/net_igmp_more.json'),
            'proc_net_igmp_long_name': (
                'fixtures/linux-proc/net_igmp_long_name',
                'fixtures/linux-proc/net_igmp_long_name.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_net_igmp_nodata(self):
        """
        Test 'proc_net_igmp' with no data
        """
        self.assertEqual(jc.parsers.proc_net_igmp.parse('', quiet=True), [])

    def test_proc_net_igmp(self):
        """
        Test '/proc/net/igmp'
        """
        self.assertEqual(jc.parsers.proc_net_igmp.parse(self.f_in['proc_net_igmp'], quiet=True),
                                                        self.f_json['proc_net_igmp'])

    def test_proc_net_igmp_more(self):
        """
        Test '/proc/net/igmp' additional file
        """
        self.assertEqual(jc.parsers.proc_net_igmp.parse(self.f_in['proc_net_igmp_more'], quiet=True),
                                                        self.f_json['proc_net_igmp_more'])

    def test_proc_net_igmp_long_name(self):
        """
        Test '/proc/net/igmp' with a device name of 10 characters
        """
        self.assertEqual(jc.parsers.proc_net_igmp.parse(self.f_in['proc_net_igmp_long_name'], quiet=True),
                                                        self.f_json['proc_net_igmp_long_name'])


if __name__ == '__main__':
    unittest.main()
