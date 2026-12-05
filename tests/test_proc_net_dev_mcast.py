import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_net_dev_mcast

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_net_dev_mcast': (
                'fixtures/linux-proc/net_dev_mcast',
                'fixtures/linux-proc/net_dev_mcast.json'),
            'proc_net_dev_mcast_numeric_interface': (
                'fixtures/linux-proc/net_dev_mcast_numeric_interface',
                'fixtures/linux-proc/net_dev_mcast_numeric_interface.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_net_dev_mcast_nodata(self):
        """
        Test 'proc_net_dev_mcast' with no data
        """
        self.assertEqual(jc.parsers.proc_net_dev_mcast.parse('', quiet=True), [])

    def test_proc_net_dev_mcast(self):
        """
        Test '/proc/net/dev_mcast'
        """
        self.assertEqual(jc.parsers.proc_net_dev_mcast.parse(self.f_in['proc_net_dev_mcast'], quiet=True),
                                                       self.f_json['proc_net_dev_mcast'])

    def test_proc_net_dev_mcast_interface_that_looks_like_a_number(self):
        """
        Test '/proc/net/dev_mcast' with interface names that look like numbers
        """
        self.assertEqual(jc.parsers.proc_net_dev_mcast.parse(self.f_in['proc_net_dev_mcast_numeric_interface'], quiet=True),
                                                       self.f_json['proc_net_dev_mcast_numeric_interface'])


if __name__ == '__main__':
    unittest.main()
