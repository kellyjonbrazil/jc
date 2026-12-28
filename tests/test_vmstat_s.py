import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.vmstat_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


# To create streaming output use:
# $ cat vmstat.out | jc --vmstat-s | jello -c > vmstat-streaming.json


class MyTests(unittest.TestCase):

    # new input fixtures
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-stray-line.out'), 'r', encoding='utf-8') as f:
        generic_vmstat_stray_line = f.read()

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-a.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-w.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-at-5-10.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_at_5_10 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-awt.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_awt = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-d.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_d = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-dt.out'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_dt = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/vmstat-1-long.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_vmstat_1_long = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-extra-wide.out'), 'r', encoding='utf-8') as f:
        generic_vmstat_extra_wide = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-a-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_a_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-w-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_w_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-at-5-10-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_at_5_10_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-awt-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_awt_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-d-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_d_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/vmstat-dt-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_vmstat_dt_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/vmstat-1-long-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_vmstat_1_long_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-extra-wide-streaming.json'), 'r', encoding='utf-8') as f:
        generic_vmstat_extra_wide_streaming_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-busybox-short-counters.out'), 'r', encoding='utf-8') as f:
        generic_vmstat_busybox_short_counters = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/vmstat-busybox-short-counters-streaming.json'), 'r', encoding='utf-8') as f:
        generic_vmstat_busybox_short_counters_streaming_json = json.loads(f.read())

    def test_vmstat_s_nodata(self):
        """
        Test 'vmstat' with no data
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse([], quiet=True)), [])

    def test_vmstat_s_unparsable(self):
        data = 'unparsable data'
        g = jc.parsers.vmstat_s.parse(data.splitlines(), quiet=True)
        with self.assertRaises(ParseError):
            list(g)

    def test_vmstat_s_centos_7_7(self):
        """
        Test 'vmstat' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat.splitlines(), quiet=True)), self.centos_7_7_vmstat_streaming_json)

    def test_vmstat_s_a_centos_7_7(self):
        """
        Test 'vmstat -a' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat_a.splitlines(), quiet=True)), self.centos_7_7_vmstat_a_streaming_json)

    def test_vmstat_s_w_centos_7_7(self):
        """
        Test 'vmstat -w' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat_w.splitlines(), quiet=True)), self.centos_7_7_vmstat_w_streaming_json)

    def test_vmstat_s_at_5_10_centos_7_7(self):
        """
        Test 'vmstat -at 5 10' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat_at_5_10.splitlines(), quiet=True)), self.centos_7_7_vmstat_at_5_10_streaming_json)

    def test_vmstat_s_awt_centos_7_7(self):
        """
        Test 'vmstat -awt' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat_awt.splitlines(), quiet=True)), self.centos_7_7_vmstat_awt_streaming_json)

    def test_vmstat_s_d_centos_7_7(self):
        """
        Test 'vmstat -d' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat_d.splitlines(), quiet=True)), self.centos_7_7_vmstat_d_streaming_json)

    def test_vmstat_s_dt_centos_7_7(self):
        """
        Test 'vmstat -dt' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.centos_7_7_vmstat_dt.splitlines(), quiet=True)), self.centos_7_7_vmstat_dt_streaming_json)

    def test_vmstat_s_1_long_ubuntu_18_04(self):
        """
        Test 'vmstat -1' (on ubuntu) with long output that reprints the header rows
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.ubuntu_18_04_vmstat_1_long.splitlines(), quiet=True)), self.ubuntu_18_04_vmstat_1_long_streaming_json)

    def test_vmstat_extra_wide(self):
        """
        Test 'vmstat -w' with extra wide output
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.generic_vmstat_extra_wide.splitlines(), quiet=True)), self.generic_vmstat_extra_wide_streaming_json)

    def test_vmstat_s_busybox_short_counters(self):
        """
        Test 'vmstat 1 2' from BusyBox, which shortens large counters (e.g. 12k)
        """
        self.assertEqual(list(jc.parsers.vmstat_s.parse(self.generic_vmstat_busybox_short_counters.splitlines(), quiet=True)), self.generic_vmstat_busybox_short_counters_streaming_json)

    def test_vmstat_s_stray_line(self):
        """
        Test 'vmstat' with a line that is not vmstat data after the header. Should raise ParseError
        """
        self.assertRaises(ParseError, list, jc.parsers.vmstat_s.parse(self.generic_vmstat_stray_line.splitlines(), quiet=True))

    def test_vmstat_s_stray_line_ignore_exceptions(self):
        """
        Test 'vmstat' with a line that is not vmstat data after the header. Should yield an error record for that line and continue
        """
        lines = self.generic_vmstat_stray_line.splitlines()
        result = list(jc.parsers.vmstat_s.parse(lines, quiet=True, ignore_exceptions=True))
        self.assertEqual([r.get('free_mem') for r in result], [2794468, None, 2794344])
        self.assertEqual(result[1], {"_jc_meta": {"success": False, "error": "ParseError: Not vmstat data", "line": lines[3]}})

    def test_vmstat_s_ragged_rows(self):
        """
        Test 'vmstat' rows with fewer or more values than the header, or with values that are not integers. Each should raise ParseError and a good row after it still parses
        """
        header = [
            'procs -----------memory---------- ---swap-- -----io---- -system-- ------cpu-----',
            ' r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st'
        ]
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
            with self.assertRaises(ParseError):
                list(jc.parsers.vmstat_s.parse(header + [bad], quiet=True))

        result = list(jc.parsers.vmstat_s.parse(header + list(bad_rows) + [row + '\r'], quiet=True, ignore_exceptions=True))
        self.assertEqual([r['_jc_meta']['success'] for r in result], [False] * len(bad_rows) + [True])
        self.assertEqual(result[-1]['stolen_time'], 0)

    def test_vmstat_s_d_ragged_rows(self):
        """
        Test 'vmstat -d' rows that do not fit the disk report, like the rows of a 'vmstat' report that follows it. Each should raise ParseError
        """
        header = [
            'disk- ------------reads------------ ------------writes----------- -----IO------',
            '       total merged sectors      ms  total merged sectors      ms    cur    sec'
        ]
        bad_rows = (
            ' 2  0      0 2794468   2108 741208    0    0     1     3   29   57  0  0 99  0  0',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0     44 2021-09-16 20:32:28',
            'sda    15257    100  841035    8395  50851   5502 1648657  146540      0     4x',
            'random'
        )
        for bad in bad_rows:
            with self.assertRaises(ParseError):
                list(jc.parsers.vmstat_s.parse(header + [bad], quiet=True))

        result = list(jc.parsers.vmstat_s.parse(header + ['sda    15257    100  841035    8395  50851   5502 1648657  146540      0     44'], quiet=True))
        self.assertEqual(result[0]['disk'], 'sda')
        self.assertEqual(result[0]['io_seconds'], 44)

    def test_vmstat_s_wt_guest_column(self):
        """
        Test 'vmstat -wt' from a vmstat version that prints a guest time (gu) column. The row has one value per header column and the timestamp is the date and time only
        """
        data = [
            '--procs-- -----------------------memory---------------------- ---swap-- -----io---- -system-- ----------cpu---------- -----timestamp-----',
            '   r    b         swpd         free         buff        cache   si   so    bi    bo   in   cs  us  sy  id  wa  st  gu                 UTC',
            '   1    0            0      7146672        27304       607612    0    0 24070   643 1790 2154  11  17  70   3   0   0 2026-11-19 17:45:24',
            '   1    0            0      7146672        27304       607612    0    0 24070   643 1790 2154  11  17  70   3   0 2026-11-19 17:45:24'
        ]
        result = list(jc.parsers.vmstat_s.parse(data, quiet=True, ignore_exceptions=True))
        self.assertEqual([r['_jc_meta']['success'] for r in result], [True, False])
        self.assertEqual(result[0]['stolen_time'], 0)
        self.assertEqual(result[0]['timestamp'], '2026-11-19 17:45:24')
        self.assertEqual(result[0]['timezone'], 'UTC')
        self.assertEqual(result[0]['epoch_utc'], 1795110324)


if __name__ == '__main__':
    unittest.main()
