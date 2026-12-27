import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_locks

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_locks': (
                'fixtures/linux-proc/locks',
                'fixtures/linux-proc/locks.json'),
            'proc_locks_blocked': (
                'fixtures/linux-proc/locks_blocked',
                'fixtures/linux-proc/locks_blocked.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_locks_nodata(self):
        """
        Test 'proc_locks' with no data
        """
        self.assertEqual(jc.parsers.proc_locks.parse('', quiet=True), [])

    def test_proc_locks(self):
        """
        Test '/proc/locks'
        """
        self.assertEqual(jc.parsers.proc_locks.parse(self.f_in['proc_locks'], quiet=True),
                                                     self.f_json['proc_locks'])

    def test_proc_locks_blocked(self):
        """
        Test '/proc/locks' with requests that wait for a lock or a lease break
        """
        self.assertEqual(jc.parsers.proc_locks.parse(self.f_in['proc_locks_blocked'], quiet=True),
                                                     self.f_json['proc_locks_blocked'])


if __name__ == '__main__':
    unittest.main()
