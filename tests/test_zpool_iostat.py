import os
import unittest
import json
from typing import Dict
from jc.parsers.zpool_iostat import parse

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'zpool_iostat': (
                'fixtures/generic/zpool-iostat.out',
                'fixtures/generic/zpool-iostat.json'),
            'zpool_iostat_v': (
                'fixtures/generic/zpool-iostat-v.out',
                'fixtures/generic/zpool-iostat-v.json'),
            'zpool_iostat_ops': (
                'fixtures/generic/zpool-iostat-ops.out',
                'fixtures/generic/zpool-iostat-ops.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_zpool_iostat_nodata(self):
        """
        Test 'zpool iostat' with no data
        """
        self.assertEqual(parse('', quiet=True), [])


    def test_zpool_iostat(self):
        """
        Test 'zpool iostat'
        """
        self.assertEqual(
            parse(self.f_in['zpool_iostat'], quiet=True),
            self.f_json['zpool_iostat']
        )

    def test_zpool_iostat_v(self):
        """
        Test 'zpool iostat -v'
        """
        self.assertEqual(
            parse(self.f_in['zpool_iostat_v'], quiet=True),
            self.f_json['zpool_iostat_v']
        )

    def test_zpool_iostat_ops(self):
        """
        Test 'zpool iostat' with shortened operation counts (1.21K, 3M)
        """
        self.assertEqual(
            parse(self.f_in['zpool_iostat_ops'], quiet=True),
            self.f_json['zpool_iostat_ops']
        )

    def test_zpool_iostat_sizes_without_unit(self):
        """
        Test 'zpool iostat' with sizes below 1024, which have no unit
        """
        data = (
            '              capacity     operations     bandwidth\n'
            'pool        alloc   free   read  write   read  write\n'
            '----------  -----  -----  -----  -----  -----  -----\n'
            'tank        1.21G  8.73G      0     12      0    512\n'
        )
        expected = [{
            'pool': 'tank',
            'cap_alloc': 1.21,
            'cap_alloc_unit': 'G',
            'cap_free': 8.73,
            'cap_free_unit': 'G',
            'ops_read': 0,
            'ops_write': 12,
            'bw_read': 0.0,
            'bw_read_unit': 'B',
            'bw_write': 512.0,
            'bw_write_unit': 'B'
        }]
        self.assertEqual(parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
