import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.vmstat

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # new input fixtures
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-stray-line.out'), 'r', encoding='utf-8') as f:
        generic_vmstat_stray_line = f.read()

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-a.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-at-5-10.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_at_5_10 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-awt.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_awt = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-d.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_d = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-dt.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_dt = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-w.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/vmstat-1-long.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_vmstat_1_long = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-extra-wide.out'), 'r', encoding='utf-8') as f:
        generic_vmstat_extra_wide = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-a.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-at-5-10.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_at_5_10_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-awt.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_awt_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-d.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_d_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-dt.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_dt_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-w.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/vmstat-1-long.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_vmstat_1_long_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-extra-wide.json'), 'r', encoding='utf-8') as f:
        generic_vmstat_extra_wide_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-busybox-short-counters.out'), 'r', encoding='utf-8') as f:
        generic_vmstat_busybox_short_counters = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-busybox-short-counters.json'), 'r', encoding='utf-8') as f:
        generic_vmstat_busybox_short_counters_json = json.loads(f.read())

    def test_vmstat_nodata(self):
        """
        Test 'vmstat' with no data
        """
        self.assertEqual(jc.parsers.vmstat.parse('', quiet=True), [])

    def test_vmstat(self):
        """
        Test 'vmstat'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat, quiet=True), self.centos_7_7_vmstat_json)

    def test_vmstat_a(self):
        """
        Test 'vmstat -a'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat_a, quiet=True), self.centos_7_7_vmstat_a_json)

    def test_vmstat_at_5_10(self):
        """
        Test 'vmstat -at 5 10'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat_at_5_10, quiet=True), self.centos_7_7_vmstat_at_5_10_json)

    def test_vmstat_awt(self):
        """
        Test 'vmstat -awt'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat_awt, quiet=True), self.centos_7_7_vmstat_awt_json)

    def test_vmstat_d(self):
        """
        Test 'vmstat -d'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat_d, quiet=True), self.centos_7_7_vmstat_d_json)

    def test_vmstat_dt(self):
        """
        Test 'vmstat -dt'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat_dt, quiet=True), self.centos_7_7_vmstat_dt_json)

    def test_vmstat_w(self):
        """
        Test 'vmstat -w'
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.centos_7_7_vmstat_w, quiet=True), self.centos_7_7_vmstat_w_json)

    def test_vmstat_1_long(self):
        """
        Test 'vmstat -1' (on ubuntu) with long output that reprints the header rows
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.ubuntu_18_04_vmstat_1_long, quiet=True), self.ubuntu_18_04_vmstat_1_long_json)

    def test_vmstat_extra_wide(self):
        """
        Test 'vmstat -w' with wider output
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.generic_vmstat_extra_wide, quiet=True), self.generic_vmstat_extra_wide_json)

    def test_vmstat_busybox_short_counters(self):
        """
        Test 'vmstat 1 2' from BusyBox, which shortens large counters (e.g. 12k)
        """
        self.assertEqual(jc.parsers.vmstat.parse(self.generic_vmstat_busybox_short_counters, quiet=True), self.generic_vmstat_busybox_short_counters_json)

    def test_vmstat_stray_line(self):
        """
        Test 'vmstat' with a line that is not vmstat data after the header. Should raise ParseError
        """
        self.assertRaises(ParseError, jc.parsers.vmstat.parse, self.generic_vmstat_stray_line, quiet=True)

    def test_vmstat_ragged_rows(self):
        """
        Test 'vmstat' rows with fewer or more values than the header, or with values that are not integers. Each should raise ParseError
        """
        header = (
            'procs -----------memory---------- ---swap-- -----io---- -system-- ------cpu-----\n'
            ' r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st\n'
        )
        row = ' 2  0      0 2794468   2108 741208    0    0     1     3   29   57  0  0 99  0  0'
        bad_rows = (
            ' 2  0      0 2794468   2108 741208    0    0     1     3   29   57  0  0 99  0',
            ' 2  0      0 27944' + row,
            row + ' 2021-09-16 20:33:13',
            ' 2  0      0 2794468   2108 741208    0    0     1     3   29   57  0  0 99  0  x',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0     44',
            'random'
        )
        for bad in bad_rows:
            self.assertRaises(ParseError, jc.parsers.vmstat.parse, header + row + '\n' + bad + '\n', quiet=True)

        result = jc.parsers.vmstat.parse(header + row + '\r\n' + row + '\n', quiet=True)
        self.assertEqual([r['stolen_time'] for r in result], [0, 0])

    def test_vmstat_d_ragged_rows(self):
        """
        Test 'vmstat -d' rows that do not fit the disk report, like the rows of a 'vmstat' report that follows it. Each should raise ParseError
        """
        header = (
            'disk- ------------reads------------ ------------writes----------- -----IO------\n'
            '       total merged sectors      ms  total merged sectors      ms    cur    sec\n'
        )
        bad_rows = (
            ' 2  0      0 2794468   2108 741208    0    0     1     3   29   57  0  0 99  0  0',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0     44 2021-09-16 20:32:28',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0     4x',
            'random'
        )
        for bad in bad_rows:
            self.assertRaises(ParseError, jc.parsers.vmstat.parse, header + bad + '\n', quiet=True)

    def test_vmstat_wt_guest_column(self):
        """
        Test 'vmstat -wt' from a vmstat version that prints a guest time (gu) column. The row has one value per header column and the timestamp is the date and time only
        """
        header = (
            '--procs-- -----------------------memory---------------------- ---swap-- -----io---- -system-- ----------cpu---------- -----timestamp-----\n'
            '   r    b         swpd         free         buff        cache   si   so    bi    bo   in   cs  us  sy  id  wa  st  gu                 UTC\n'
        )
        row = '   1    0            0      7146672        27304       607612    0    0 24070   643 1790 2154  11  17  70   3   0   5 2026-11-19 17:45:24\n'
        result = jc.parsers.vmstat.parse(header + row, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['stolen_time'], 0)
        self.assertEqual(result[0]['guest_time'], 5)
        self.assertEqual(result[0]['timestamp'], '2026-11-19 17:45:24')
        self.assertEqual(result[0]['timezone'], 'UTC')
        self.assertEqual(result[0]['epoch_utc'], 1795110324)

        short_row = '   1    0            0      7146672        27304       607612    0    0 24070   643 1790 2154  11  17  70   3   0 2026-11-19 17:45:24\n'
        self.assertRaises(ParseError, jc.parsers.vmstat.parse, header + short_row, quiet=True)


    def test_vmstat_stats(self):
        """
        Test 'vmstat -s' and 'vmstat -D' on Ubuntu 24.04
        """
        for name in ('vmstat-s', 'vmstat-D'):
            path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04', name)
            with self.subTest(name=name):
                with open(path + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(path + '.json', 'r', encoding='utf-8') as f:
                    self.assertEqual(jc.parsers.vmstat.parse(data, quiet=True), json.loads(f.read()))

    def test_vmstat_f(self):
        """
        Test 'vmstat -f'
        """
        self.assertEqual(jc.parsers.vmstat.parse('         6048 forks\n', quiet=True), [{'forks': 6048}])
        self.assertEqual(jc.parsers.vmstat.parse('         6048 forks\n', raw=True, quiet=True), [{'forks': '6048'}])

    def test_vmstat_s_units_and_older_labels(self):
        """
        Test the unit of 'vmstat -s -S m', and the paging labels of older versions
        """
        data = ('        16868 m total memory\n          407 m used memory\n'
                '       499449 pages paged in\n      1022696 pages paged out\n')
        self.assertEqual(jc.parsers.vmstat.parse(data, quiet=True), [
            {'memory_unit': 'm', 'total_mem': 16868, 'used_mem': 407, 'paged_in': 499449, 'paged_out': 1022696}
        ])

    def test_vmstat_not_supported(self):
        """
        Test that 'vmstat -m' and 'vmstat -p' raise an error instead of giving an empty result
        """
        slabs = ('Cache                       Num  Total   Size  Pages\n'
                 'AF_VSOCK                    100    100   1280     25\n')
        partition = ('vda             reads      read sectors      writes  requested writes\n'
                     '                 7661            643954        7076           1795912\n')
        for data in (slabs, partition, '        16868 m total memory\nsomething else\n'):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.vmstat.parse(data, quiet=True)

    def test_vmstat_s_procps_4_0_6(self):
        """
        Test 'vmstat -s' (procps-ng 4.0.6, some lines left out), which also
        prints the page allocation counters
        """
        data = (
            '     16473216 K total memory\n'
            '         1200 pages swapped in\n'
            '         3400 pages swapped out\n'
            '          256 pages alloc in dma\n'
            '       678400 pages alloc in dma32\n'
            '            0 pages alloc in high\n'
            '            0 pages alloc in movable\n'
            '      1856000 pages alloc in normal\n'
            '      2601000 pages free\n'
            '   1798659667 boot time\n'
            '         6093 forks\n'
        )
        self.assertEqual(jc.parsers.vmstat.parse(data, quiet=True), [{
            'memory_unit': 'K',
            'total_mem': 16473216,
            'pages_swapped_in': 1200,
            'pages_swapped_out': 3400,
            'pages_alloc_dma': 256,
            'pages_alloc_dma32': 678400,
            'pages_alloc_high': 0,
            'pages_alloc_movable': 0,
            'pages_alloc_normal': 1856000,
            'pages_freed': 2601000,
            'boot_time': 1798659667,
            'forks': 6093
        }])


if __name__ == '__main__':
    unittest.main()
