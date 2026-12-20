import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_pid_status

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_pid_status': (
                'fixtures/linux-proc/pid_status',
                'fixtures/linux-proc/pid_status.json'),
            'proc_pid_status_nested_ns': (
                'fixtures/linux-proc/pid_status_nested_ns',
                'fixtures/linux-proc/pid_status_nested_ns.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_pid_status_line_separators(self):
        """
        Test '/proc/<pid>/status' with line-break characters other than LF in the process name
        """
        data = 'Name:\ta\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\nUmask:\t0000\nState:\tS (sleeping)\nPid:\t1\n'
        result = jc.parsers.proc_pid_status.parse(data, quiet=True)
        self.assertEqual(result['Name'], 'a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result['Umask'], '0000')

    def test_proc_pid_status_nodata(self):
        """
        Test 'proc_pid_status' with no data
        """
        self.assertEqual(jc.parsers.proc_pid_status.parse('', quiet=True), {})

    def test_proc_pid_status(self):
        """
        Test '/proc/<pid>/status'
        """
        self.assertEqual(jc.parsers.proc_pid_status.parse(self.f_in['proc_pid_status'], quiet=True),
                                                          self.f_json['proc_pid_status'])


    def test_proc_pid_status_two_word_states(self):
        """
        Test '/proc/<pid>/status' with states that have a two word description
        """
        result = jc.parsers.proc_pid_status.parse('Name:\tgdbserver\nState:\tt (tracing stop)\nPid:\t42\n', quiet=True)
        self.assertEqual(result['State'], 't')
        self.assertEqual(result['State_pretty'], 'tracing stop')
        self.assertEqual(result['Pid'], 42)

        result = jc.parsers.proc_pid_status.parse('State:\tD (disk sleep)\n', quiet=True)
        self.assertEqual(result['State'], 'D')
        self.assertEqual(result['State_pretty'], 'disk sleep')

        result = jc.parsers.proc_pid_status.parse('State:\tS (sleeping)\n', quiet=True)
        self.assertEqual(result['State'], 'S')
        self.assertEqual(result['State_pretty'], 'sleeping')

    def test_proc_pid_status_malformed_uid_gid(self):
        """
        Test '/proc/<pid>/status' with Uid and Gid values that are not numbers
        """
        result = jc.parsers.proc_pid_status.parse('Uid:\t1000\tabc\t1000\t1000\nGid:\t0\t0\t\xff\t0\n', quiet=True)
        self.assertEqual(result['Uid'], [1000, None, 1000, 1000])
        self.assertEqual(result['Gid'], [0, 0, None, 0])

    def test_proc_pid_status_nested_pid_namespace(self):
        """
        Test '/proc/<pid>/status' of a process in a nested PID namespace
        """
        self.assertEqual(jc.parsers.proc_pid_status.parse(self.f_in['proc_pid_status_nested_ns'], quiet=True),
                                                          self.f_json['proc_pid_status_nested_ns'])

    def test_proc_pid_status_ns_ids(self):
        """
        Test '/proc/<pid>/status' NStgid, NSpid, NSpgid and NSsid values with one ID for each PID namespace
        """
        result = jc.parsers.proc_pid_status.parse('Pid:\t147\nNStgid:\t147\t1\nNSpid:\t147\t1\nNSpgid:\t146\t0\nNSsid:\t145\t0\n', quiet=True)
        self.assertEqual(result['Pid'], 147)
        self.assertEqual(result['NStgid'], 147)
        self.assertEqual(result['NStgid_list'], [147, 1])
        self.assertEqual(result['NSpid'], 147)
        self.assertEqual(result['NSpid_list'], [147, 1])
        self.assertEqual(result['NSpgid'], 146)
        self.assertEqual(result['NSpgid_list'], [146, 0])
        self.assertEqual(result['NSsid'], 145)
        self.assertEqual(result['NSsid_list'], [145, 0])

        result = jc.parsers.proc_pid_status.parse('NSpid:\t164\t2\t1\n', quiet=True)
        self.assertEqual(result['NSpid'], 164)
        self.assertEqual(result['NSpid_list'], [164, 2, 1])

        result = jc.parsers.proc_pid_status.parse('NSpid:\t12\t34\n', quiet=True)
        self.assertEqual(result['NSpid_list'], [12, 34])
        result = jc.parsers.proc_pid_status.parse('NSpid:\t123\t4\n', quiet=True)
        self.assertEqual(result['NSpid_list'], [123, 4])

        result = jc.parsers.proc_pid_status.parse('NSpid:\t7\n', quiet=True)
        self.assertEqual(result['NSpid'], 7)
        self.assertEqual(result['NSpid_list'], [7])

        result = jc.parsers.proc_pid_status.parse('NSpid:\t147\tabc\nNSsid:\n', quiet=True)
        self.assertEqual(result['NSpid'], 147)
        self.assertEqual(result['NSpid_list'], [147, None])
        self.assertIsNone(result['NSsid'])
        self.assertEqual(result['NSsid_list'], [])

        result = jc.parsers.proc_pid_status.parse('NSpid:\t147\t1\n', raw=True, quiet=True)
        self.assertEqual(result, {'NSpid': '147\t1'})


if __name__ == '__main__':
    unittest.main()
