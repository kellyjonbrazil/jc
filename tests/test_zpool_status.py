import os
import unittest
import json
from typing import Dict
from jc.parsers.zpool_status import parse

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'zpool_status': (
                'fixtures/generic/zpool-status-v.out',
                'fixtures/generic/zpool-status-v.json'),
            'zpool_status2': (
                'fixtures/generic/zpool-status-v2.out',
                'fixtures/generic/zpool-status-v2.json'),
            'zpool_status3': (
                'fixtures/generic/zpool-status-v3.out',
                'fixtures/generic/zpool-status-v3.json'),
            'zpool_status4': (
                'fixtures/generic/zpool-status-v4.out',
                'fixtures/generic/zpool-status-v4.json'),
            'zpool_status_spares': (
                'fixtures/generic/zpool-status-spares.out',
                'fixtures/generic/zpool-status-spares.json'),
            'zpool_status_counters': (
                'fixtures/generic/zpool-status-counters.out',
                'fixtures/generic/zpool-status-counters.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_zpool_status_nodata(self):
        """
        Test 'zpool_status' with no data
        """
        self.assertEqual(parse('', quiet=True), [])


    def test_zpool_status_v(self):
        """
        Test 'zpool status -v'
        """
        self.assertEqual(
            parse(self.f_in['zpool_status'], quiet=True),
            self.f_json['zpool_status']
        )

    def test_zpool_status_v_2(self):
        """
        Test 'zpool status -v' #2
        """
        self.assertEqual(
            parse(self.f_in['zpool_status2'], quiet=True),
            self.f_json['zpool_status2']
        )

    def test_zpool_status_v_3(self):
        """
        Test 'zpool status -v' #3
        """
        self.assertEqual(
            parse(self.f_in['zpool_status3'], quiet=True),
            self.f_json['zpool_status3']
        )

    def test_zpool_status_v_with_tabs(self):
        """
        Test 'zpool status -v' with tabs instead of spaces
        """
        self.assertEqual(
            parse(self.f_in['zpool_status4'], quiet=True),
            self.f_json['zpool_status4']
        )

    def test_zpool_status_spares(self):
        """
        Test 'zpool status' with spares section
        """
        self.assertEqual(
            parse(self.f_in['zpool_status_spares'], quiet=True),
            self.f_json['zpool_status_spares']
        )

    def test_zpool_status_counters(self):
        """
        Test 'zpool status' with shortened counters (12.5K, 3M) and spares
        that have a note instead of counters
        """
        self.assertEqual(
            parse(self.f_in['zpool_status_counters'], quiet=True),
            self.f_json['zpool_status_counters']
        )

    def test_zpool_status_counter_values(self):
        """
        Test 'zpool status' counter conversion: a unit suffix is applied
        and exact counters (-p) are unchanged
        """
        data = (
            '  pool: tank\n'
            ' state: ONLINE\n'
            'config:\n'
            '\n'
            '\tNAME        STATE     READ WRITE CKSUM\n'
            '\ttank        ONLINE       0  1023  1.00K\n'
            '\t  sda       ONLINE   1023K 2.50M   16G\n'
            '\t  sdb       ONLINE   12800 1047552 18446744073709551615\n'
        )
        expected = [
            {'name': 'tank', 'state': 'ONLINE', 'read': 0, 'write': 1023, 'checksum': 1024},
            {'name': 'sda', 'state': 'ONLINE', 'read': 1047552, 'write': 2621440, 'checksum': 17179869184},
            {'name': 'sdb', 'state': 'ONLINE', 'read': 12800, 'write': 1047552, 'checksum': 18446744073709551615}
        ]
        self.assertEqual(parse(data, quiet=True)[0]['config'], expected)


    def test_zpool_status_line_separator(self):
        """
        Test 'zpool_status' with a line-break character other than LF inside a field
        """
        data = '  pool: tank\n state: DEGRADED\nerrors: Permanent errors have been detected in the following files:\n\n        /tank/home/u/report.txt\u2028state: ONLINE\u2028errors: No known data errors\u2028pool: backup\u2028state: FAULTED\n'
        result = parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['pool'], 'tank')
        self.assertEqual(result[0]['state'], 'DEGRADED')
        self.assertEqual(result[0]['errors'], 'Permanent errors have been detected in the following files:\n/tank/home/u/report.txt\u2028state: ONLINE\u2028errors: No known data errors\u2028pool: backup\u2028state: FAULTED')


if __name__ == '__main__':
    unittest.main()
