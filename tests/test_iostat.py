import os
import unittest
import json
import jc.parsers.iostat
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # new input fixtures
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iostat-linux-stray-line.out'), 'r', encoding='utf-8') as f:
        generic_iostat_stray_line = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iostat-t.out'), 'r', encoding='utf-8') as f:
        generic_iostat_t = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iostat-t.json'), 'r', encoding='utf-8') as f:
        generic_iostat_t_json = json.loads(f.read())

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-m.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_m = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-x.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_x = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-mx.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_mx = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-1.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_1 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-m.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_m = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-x.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_x = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-mx.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_mx = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-1.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_1 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat-m.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_m = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat-x.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_x = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat-mx.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_mx = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-m.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_m_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-x.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_x_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-mx.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_mx_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iostat-1.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iostat_1_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-m.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_m_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-x.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_x_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-mx.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_mx_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/iostat-1.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_iostat_1_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat-m.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_m_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat-x.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_x_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/iostat-mx.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_iostat_mx_json = json.loads(f.read())


    def test_iostat_nodata(self):
        """
        Test 'iostat' with no data
        """
        self.assertEqual(jc.parsers.iostat.parse('', quiet=True), [])

    def test_iostat_centos_7_7(self):
        """
        Test 'iostat' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iostat.parse(self.centos_7_7_iostat, quiet=True), self.centos_7_7_iostat_json)

    def test_iostat_m_centos_7_7(self):
        """
        Test 'iostat -m' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iostat.parse(self.centos_7_7_iostat_m, quiet=True), self.centos_7_7_iostat_m_json)

    def test_iostat_x_centos_7_7(self):
        """
        Test 'iostat -x' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iostat.parse(self.centos_7_7_iostat_x, quiet=True), self.centos_7_7_iostat_x_json)

    def test_iostat_mx_centos_7_7(self):
        """
        Test 'iostat -mx' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iostat.parse(self.centos_7_7_iostat_mx, quiet=True), self.centos_7_7_iostat_mx_json)

    def test_iostat_1_centos_7_7(self):
        """
        Test 'iostat 1 3' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iostat.parse(self.centos_7_7_iostat_1, quiet=True), self.centos_7_7_iostat_1_json)

    def test_iostat_ubuntu_18_4(self):
        """
        Test 'iostat' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_18_4_iostat, quiet=True), self.ubuntu_18_4_iostat_json)

    def test_iostat_m_ubuntu_18_4(self):
        """
        Test 'iostat -m' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_18_4_iostat_m, quiet=True), self.ubuntu_18_4_iostat_m_json)

    def test_iostat_x_ubuntu_18_4(self):
        """
        Test 'iostat -x' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_18_4_iostat_x, quiet=True), self.ubuntu_18_4_iostat_x_json)

    def test_iostat_mx_ubuntu_18_4(self):
        """
        Test 'iostat -mx' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_18_4_iostat_mx, quiet=True), self.ubuntu_18_4_iostat_mx_json)

    def test_iostat_1_ubuntu_18_4(self):
        """
        Test 'iostat 1 3' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_18_4_iostat_1, quiet=True), self.ubuntu_18_4_iostat_1_json)

    def test_iostat_ubuntu_20_10(self):
        """
        Test 'iostat' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_20_10_iostat, quiet=True), self.ubuntu_20_10_iostat_json)

    def test_iostat_m_ubuntu_20_10(self):
        """
        Test 'iostat -m' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_20_10_iostat_m, quiet=True), self.ubuntu_20_10_iostat_m_json)

    def test_iostat_x_ubuntu_20_10(self):
        """
        Test 'iostat -x' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_20_10_iostat_x, quiet=True), self.ubuntu_20_10_iostat_x_json)

    def test_iostat_mx_ubuntu_20_10(self):
        """
        Test 'iostat -mx' on Ubuntu 20.10
        """
        self.assertEqual(jc.parsers.iostat.parse(self.ubuntu_20_10_iostat_mx, quiet=True), self.ubuntu_20_10_iostat_mx_json)


    def test_iostat_stray_line(self):
        """
        Test 'iostat' with a line that is not iostat data inside a table. Should raise ParseError
        """
        self.assertRaises(ParseError, jc.parsers.iostat.parse, self.generic_iostat_stray_line, quiet=True)

    def test_iostat_ragged_rows(self):
        """
        Test 'iostat' rows with fewer or more fields than the header. Each should raise ParseError
        """
        for bad in ('sda 1.5', 'sdb 2.5 3.5 4.5', 'random'):
            self.assertRaises(ParseError, jc.parsers.iostat.parse, 'Device: r/s w/s\n' + bad, quiet=True)

    def test_iostat_whitespace_only_line(self):
        """
        Test 'iostat' with whitespace-only lines inside a table. They are skipped like blank lines
        """
        data = 'Device: r/s w/s\nsda 1.5 2.5\n   \n\t\nsdb 3.5 4.5\n'
        self.assertEqual([d['device'] for d in jc.parsers.iostat.parse(data, quiet=True)], ['sda', 'sdb'])

    def test_iostat_t(self):
        """
        Test 'iostat -t 1 2'
        """
        self.assertEqual(jc.parsers.iostat.parse(self.generic_iostat_t, quiet=True), self.generic_iostat_t_json)

    def test_iostat_t_formats(self):
        """
        Test the 'iostat -t' timestamps of the en_US locale and of S_TIME_FORMAT=ISO, with and without the CPU report
        """
        for first, second in (
            ('12/25/2026 01:38:56 PM', '12/25/2026 01:38:57 PM'),
            ('2026-12-25T13:38:56+0000', '2026-12-25T13:38:57+0000')
        ):
            for cpu in ('', 'avg-cpu:  %user   %idle\n           1.00   99.00\n\n'):
                report = cpu + 'Device             tps\nsda               1.50\n\n\n'
                data = first + '\n' + report + second + '\n' + report
                result = jc.parsers.iostat.parse(data, quiet=True)
                rows = len(result) // 2
                self.assertEqual([r['timestamp'] for r in result], [first] * rows + [second] * rows)
                self.assertEqual([r['device'] for r in result if r['type'] == 'device'], ['sda', 'sda'])

    def test_iostat_h(self):
        """
        Test 'iostat -h' of several sysstat versions, and 'iostat -hx', which has several tables per report
        """
        for name in ('iostat-h', 'iostat-hx', 'iostat-h-sysstat-11.6', 'iostat-h-sysstat-12.0'):
            path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name)
            with open(path + '.out', 'r', encoding='utf-8') as f:
                data = f.read()
            with open(path + '.json', 'r', encoding='utf-8') as f:
                expected = json.loads(f.read())

            with self.subTest(name):
                self.assertEqual(jc.parsers.iostat.parse(data, quiet=True), expected)

    def test_iostat_h_without_cpu(self):
        """
        Test 'iostat -hd', which has no CPU report. This previously gave an empty result
        """
        data = '      tps    kB_read/s    kB_read Device\n     1.72        14.3k      28.4G sda\n'
        self.assertEqual(jc.parsers.iostat.parse(data, quiet=True), [{
            'device': 'sda', 'tps': 1.72, 'kb_read_s': 14.3, 'kb_read': 29779558, 'type': 'device',
            'kb_read_s_bytes': 14643, 'kb_read_bytes': 30494267801
        }])

    def test_iostat_h_megabytes(self):
        """
        Test 'iostat -hm' and 'iostat --human -m'. The mb fields are in MiB
        """
        for data in (
            '      tps    MB_read/s    MB_read Device\n     1.72       512.0k       1.5G sda\n',
            'Device             tps    MB_read/s    MB_read\nsda               1.72       512.0k       1.5G\n'
        ):
            self.assertEqual(jc.parsers.iostat.parse(data, quiet=True), [{
                'device': 'sda', 'tps': 1.72, 'mb_read_s': 0.5, 'mb_read': 1536, 'type': 'device',
                'mb_read_s_bytes': 524288, 'mb_read_bytes': 1610612736
            }])

    def test_iostat_h_raw(self):
        """
        Test that raw output has the sizes as printed and no bytes fields
        """
        data = '      tps    kB_read/s Device\n     1.72        14.3k sda\n'
        self.assertEqual(jc.parsers.iostat.parse(data, raw=True, quiet=True), [
            {'device': 'sda', 'tps': '1.72', 'kb_read_s': '14.3k', 'type': 'device'}
        ])

    def test_iostat_hx_repeated_reports(self):
        """
        Test 'iostat -hxd 1 2' where the first report was cut short: its columns stay out of the second report
        """
        data = (
            '     r/s Device\n    1.00 sda\n\n     w/s Device\n    2.00 sda\n\n'
            '     r/s Device\n    3.00 sda\n\n     w/s Device\n    4.00 sda\n\n  aqu-sz  %util Device\n    0.32   4.6% sda\n'
        )
        self.assertEqual(jc.parsers.iostat.parse(data, quiet=True), [
            {'device': 'sda', 'r_s': 1.0, 'w_s': 2.0, 'type': 'device'},
            {'device': 'sda', 'r_s': 3.0, 'w_s': 4.0, 'aqu_sz': 0.32, 'percent_util': 4.6, 'type': 'device'}
        ])


if __name__ == '__main__':
    unittest.main()
