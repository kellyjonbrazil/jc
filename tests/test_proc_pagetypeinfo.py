import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_pagetypeinfo

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_pagetypeinfo': (
                'fixtures/linux-proc/pagetypeinfo',
                'fixtures/linux-proc/pagetypeinfo.json'),
            'proc_pagetypeinfo_no_isolate': (
                'fixtures/linux-proc/pagetypeinfo-no-isolate',
                'fixtures/linux-proc/pagetypeinfo-no-isolate.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_pagetypeinfo_nodata(self):
        """
        Test 'proc_pagetypeinfo' with no data
        """
        self.assertEqual(jc.parsers.proc_pagetypeinfo.parse('', quiet=True), {})

    def test_proc_pagetypeinfo(self):
        """
        Test '/proc/pagetypeinfo'
        """
        self.assertEqual(jc.parsers.proc_pagetypeinfo.parse(self.f_in['proc_pagetypeinfo'], quiet=True),
                                                            self.f_json['proc_pagetypeinfo'])

    def test_proc_pagetypeinfo_no_isolate(self):
        """
        Test '/proc/pagetypeinfo' of a kernel without the Isolate type
        """
        self.assertEqual(jc.parsers.proc_pagetypeinfo.parse(self.f_in['proc_pagetypeinfo_no_isolate'], quiet=True),
                                                            self.f_json['proc_pagetypeinfo_no_isolate'])

    def test_proc_pagetypeinfo_cma(self):
        """
        Test '/proc/pagetypeinfo' of a kernel with the CMA type, which comes
        before Isolate
        """
        data = (
            'Number of blocks type     Unmovable      Movable  Reclaimable   HighAtomic          CMA      Isolate \n'
            'Node 0, zone   Normal          120          345           47            0           16            2 \n'
        )
        self.assertEqual(
            jc.parsers.proc_pagetypeinfo.parse(data, quiet=True),
            {
                'num_blocks_type': [
                    {
                        'node': 0,
                        'zone': 'Normal',
                        'unmovable': 120,
                        'movable': 345,
                        'reclaimable': 47,
                        'high_atomic': 0,
                        'cma': 16,
                        'isolate': 2
                    }
                ]
            }
        )


if __name__ == '__main__':
    unittest.main()
