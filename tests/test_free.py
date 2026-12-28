import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.free

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/free.out'), 'r', encoding='utf-8') as f:
        centos_7_7_free = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/free.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_free = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/free-h.out'), 'r', encoding='utf-8') as f:
        centos_7_7_free_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/free-h.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_free_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/free-w.out'), 'r', encoding='utf-8') as f:
        centos_7_7_free_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/free-w.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_free_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/free--repeated-samples.out'), 'r', encoding='utf-8') as f:
        generic_free_repeated_samples = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/free.json'), 'r', encoding='utf-8') as f:
        centos_7_7_free_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/free.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_free_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/free-h.json'), 'r', encoding='utf-8') as f:
        centos_7_7_free_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/free-h.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_free_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/free-w.json'), 'r', encoding='utf-8') as f:
        centos_7_7_free_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/free-w.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_free_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/free--repeated-samples.json'), 'r', encoding='utf-8') as f:
        generic_free_repeated_samples_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/free--h-procps-4.out'), 'r', encoding='utf-8') as f:
        generic_free_h_procps_4 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/free--hw-procps-4.out'), 'r', encoding='utf-8') as f:
        generic_free_hw_procps_4 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/free--h-procps-4.json'), 'r', encoding='utf-8') as f:
        generic_free_h_procps_4_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/free--hw-procps-4.json'), 'r', encoding='utf-8') as f:
        generic_free_hw_procps_4_json = json.loads(f.read())

    def test_free_h_procps_4(self):
        """
        Test 'free -h' and 'free -h -w' from procps-ng 4, which writes binary units as 'Gi'
        """
        self.assertEqual(jc.parsers.free.parse(self.generic_free_h_procps_4, quiet=True), self.generic_free_h_procps_4_json)
        self.assertEqual(jc.parsers.free.parse(self.generic_free_hw_procps_4, quiet=True), self.generic_free_hw_procps_4_json)

    def test_free_h_units(self):
        """
        Test that 'free -h' sizes are in KiB like plain 'free', with the size in bytes in '_bytes' fields
        """
        data = ('               total        used        free\n'
                'Mem:           7.7Gi       1.5Mi         0B\n')
        result = jc.parsers.free.parse(data, quiet=True)
        self.assertEqual([{
            'type': 'Mem',
            'total': 8074035, 'used': 1536, 'free': 0,
            'total_bytes': 8267812044, 'used_bytes': 1572864, 'free_bytes': 0
        }], result)

        # older procps-ng writes binary units without the 'i'
        old = data.replace('Gi', 'G').replace('Mi', 'M')
        self.assertEqual(result, jc.parsers.free.parse(old, quiet=True))

        # raw output keeps the sizes as written, without '_bytes' fields
        self.assertEqual([{'type': 'Mem', 'total': '7.7Gi', 'used': '1.5Mi', 'free': '0B'}],
                         jc.parsers.free.parse(data, raw=True, quiet=True))

    def test_free_no_bytes_fields_without_units(self):
        """
        Test that plain 'free' output (no units) has no '_bytes' fields
        """
        for entry in jc.parsers.free.parse(self.centos_7_7_free, quiet=True):
            self.assertFalse([key for key in entry if key.endswith('_bytes')])

    def test_free_nodata(self):
        """
        Test 'free' with no data
        """
        self.assertEqual(jc.parsers.free.parse('', quiet=True), [])

    def test_free_centos_7_7(self):
        """
        Test 'free' on Centos 7.7
        """
        self.assertEqual(jc.parsers.free.parse(self.centos_7_7_free, quiet=True), self.centos_7_7_free_json)

    def test_free_ubuntu_18_4(self):
        """
        Test 'free' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.free.parse(self.ubuntu_18_4_free, quiet=True), self.ubuntu_18_4_free_json)

    def test_free_h_centos_7_7(self):
        """
        Test 'free -h' on Centos 7.7
        """
        self.assertEqual(jc.parsers.free.parse(self.centos_7_7_free_h, quiet=True), self.centos_7_7_free_h_json)

    def test_free_h_ubuntu_18_4(self):
        """
        Test 'free -h' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.free.parse(self.ubuntu_18_4_free_h, quiet=True), self.ubuntu_18_4_free_h_json)

    def test_free_w_centos_7_7(self):
        """
        Test 'free -w' on Centos 7.7
        """
        self.assertEqual(jc.parsers.free.parse(self.centos_7_7_free_w, quiet=True), self.centos_7_7_free_w_json)

    def test_free_w_ubuntu_18_4(self):
        """
        Test 'free -w' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.free.parse(self.ubuntu_18_4_free_w, quiet=True), self.ubuntu_18_4_free_w_json)

    def test_free_repeated_samples(self):
        """
        Test 'free -s' output: blank lines between samples and repeated headers
        """
        self.assertEqual(jc.parsers.free.parse(self.generic_free_repeated_samples, quiet=True), self.generic_free_repeated_samples_json)

    def test_free_trailing_blank_lines(self):
        """
        Test 'free' output followed by blank lines
        """
        self.assertEqual(jc.parsers.free.parse(self.centos_7_7_free + '\n\n', quiet=True), self.centos_7_7_free_json)

    def test_free_leading_blank_line(self):
        """
        Test 'free' output preceded by a blank line
        """
        self.assertEqual(jc.parsers.free.parse('\n' + self.centos_7_7_free, quiet=True), self.centos_7_7_free_json)

    def test_free_buffers_cache_row(self):
        """
        Test 'free' of older procps versions (e.g. on Ubuntu 14.04), which has a '-/+ buffers/cache' row. The sizes have no unit
        """
        data = (
            '             total       used       free     shared    buffers     cached\n'
            'Mem:       8031176    7457164     574012     453352         20    3731968\n'
            '-/+ buffers/cache:    3725176    4306000\n'
            'Swap:      8030204    1452668    6577536\n'
        )
        result = jc.parsers.free.parse(data, quiet=True)
        self.assertEqual([(x['type'], x['total'], x['used'], x['free']) for x in result], [
            ('Mem', 8031176, 7457164, 574012),
            ('-/+', None, 3725176, 4306000),
            ('Swap', 8030204, 1452668, 6577536)
        ])
        self.assertNotIn('total_bytes', result[0])

    def test_free_line_option(self):
        """
        Test 'free -L' output, which is not supported. Should raise ParseError
        """
        data = 'SwapUse     1732436 CachUse     4136732  MemUse     3771872 MemFree      893496 \n'
        self.assertRaises(ParseError, jc.parsers.free.parse, data, quiet=True)


if __name__ == '__main__':
    unittest.main()
