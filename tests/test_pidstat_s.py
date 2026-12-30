import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.pidstat_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# To create streaming output use:
# $ cat pidstat.out | jc --pidstat-s | jello -c > pidstat-streaming.json


class MyTests(unittest.TestCase):

    # new input/output fixtures
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-linux-stray-line.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_stray_line = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hw-newline-name.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_hw_newline_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hw-newline-name-streaming-ignore-exceptions.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_hw_newline_name_streaming_ignore_exceptions_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-many-processes.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_many_processes = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-many-processes-streaming.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_many_processes_streaming_json = json.loads(f.read())


    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat.out'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hl.out'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hdlrsuw.out'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hdlrsuw = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hdlrsuw-2-5.out'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hdlrsuw_2_5 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-ht.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_ht = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hl-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hl_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hdlrsuw-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hdlrsuw_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hdlrsuw-2-5-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hdlrsuw_2_5_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-ht-streaming.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_ht_streaming_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hl-hash-line.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_hl_hash_line = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hl-hash-line-streaming.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_hl_hash_line_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hrdsu-human.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_hrdsu_human = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hrdsu-human-streaming.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_hrdsu_human_streaming_json = json.loads(f.read())

    def test_pidstat_s_nodata(self):
        """
        Test 'pidstat' with no data
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse([], quiet=True)), [])

    def test_pidstat_s_centos_7_7(self):
        """
        Test 'pidstat' on Centos 7.7. Should be no output since only -h is supported
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.centos_7_7_pidstat.splitlines(), quiet=True)), [])

    def test_pidstat_s_hl_centos_7_7(self):
        """
        Test 'pidstat -hl' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.centos_7_7_pidstat_hl.splitlines(), quiet=True)), self.centos_7_7_pidstat_hl_streaming_json)

    def test_pidstat_s_hdlrsuw_centos_7_7(self):
        """
        Test 'pidstat -hdlrsuw' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.centos_7_7_pidstat_hdlrsuw.splitlines(), quiet=True)), self.centos_7_7_pidstat_hdlrsuw_streaming_json)

    def test_pidstat_s_hdlrsuw_2_5_centos_7_7(self):
        """
        Test 'pidstat -hdlrsuw 2 5' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.centos_7_7_pidstat_hdlrsuw_2_5.splitlines(), quiet=True)), self.centos_7_7_pidstat_hdlrsuw_2_5_streaming_json)

    def test_pidstat_s_ht(self):
        """
        Test 'pidstat -hT'
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.generic_pidstat_ht.splitlines(), quiet=True)), self.generic_pidstat_ht_streaming_json)


    def test_pidstat_s_hrdsu_human(self):
        """
        Test 'pidstat -hH --human -rdsu' (sysstat 12.7.9) with sizes printed with units
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.generic_pidstat_hrdsu_human.splitlines(), quiet=True)), self.generic_pidstat_hrdsu_human_streaming_json)

    def test_pidstat_s_many_processes(self):
        """
        Test 'pidstat -h' with many processes and repeated samples
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.generic_pidstat_many_processes.splitlines(), quiet=True)), self.generic_pidstat_many_processes_streaming_json)

    def test_pidstat_s_stray_line(self):
        """
        Test 'pidstat -hl' with a line that is not pidstat data after the header. Should raise ParseError
        """
        self.assertRaises(ParseError, list, jc.parsers.pidstat_s.parse(self.generic_pidstat_stray_line.splitlines(), quiet=True))

    def test_pidstat_s_stray_line_ignore_exceptions(self):
        """
        Test 'pidstat -hl' with a line that is not pidstat data after the header. Should yield an error record for that line and continue
        """
        result = list(jc.parsers.pidstat_s.parse(self.generic_pidstat_stray_line.splitlines(), quiet=True, ignore_exceptions=True))
        self.assertEqual([r.get('pid') for r in result], [1, None, 6])
        self.assertEqual(result[1], {"_jc_meta": {"success": False, "error": "ParseError: Not pidstat data", "line": "cp: cannot stat 'backup.tar': No such file or directory"}})

    def test_pidstat_s_short_row_after_empty_command(self):
        """
        Test 'pidstat -h' with a row that has no command followed by a short line. The row is kept and the short line should raise ParseError
        """
        data = [
            '# Time        UID       PID    %usr %system  %guest   %wait    %CPU   CPU  Command',
            '1692579199   1000      1852    0.01    0.00    0.00    0.00    0.01     0  ',
            '1 0 1 99 99 99'
        ]
        result = list(jc.parsers.pidstat_s.parse(data, quiet=True, ignore_exceptions=True))
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['pid'], 1852)
        self.assertNotIn('command', result[0])
        self.assertEqual(result[1], {"_jc_meta": {"success": False, "error": "ParseError: Not pidstat data", "line": "1 0 1 99 99 99"}})
        self.assertRaises(ParseError, list, jc.parsers.pidstat_s.parse(data, quiet=True))

    def test_pidstat_s_ragged_rows(self):
        """
        Test 'pidstat' rows with fewer or more fields than the header. Fewer should raise ParseError, more go into the last column
        """
        header = '# Time UID PID Command'
        for bad in ('1646857494   0', 'random'):
            with self.assertRaises(ParseError):
                list(jc.parsers.pidstat_s.parse([header, bad], quiet=True))

        data = [header, '  1646857494   0   2 kthreadd', '  1646857494   0   3', '  1646857494   0   4 a command with spaces\r']
        expected = [
            {"time": 1646857494, "uid": 0, "pid": 2, "command": "kthreadd"},
            {"time": 1646857494, "uid": 0, "pid": 3},
            {"time": 1646857494, "uid": 0, "pid": 4, "command": "a command with spaces"}
        ]
        self.assertEqual(list(jc.parsers.pidstat_s.parse(data, quiet=True)), expected)

    def test_pidstat_s_hw_newline_name(self):
        """
        Test 'pidstat -hHw' with a process name that has a line break in it. The rest of the name has enough fields for the header but a shorter Time than the rows. Should raise ParseError
        """
        self.assertRaises(ParseError, list, jc.parsers.pidstat_s.parse(self.generic_pidstat_hw_newline_name.splitlines(), quiet=True))

    def test_pidstat_s_hw_newline_name_ignore_exceptions(self):
        """
        Test 'pidstat -hHw' with a process name that has a line break in it. Should yield an error record for the rest of the name and continue
        """
        self.assertEqual(list(jc.parsers.pidstat_s.parse(self.generic_pidstat_hw_newline_name.splitlines(), quiet=True, ignore_exceptions=True)), self.generic_pidstat_hw_newline_name_streaming_ignore_exceptions_json)

    def test_pidstat_s_short_time(self):
        """
        Test 'pidstat -h' rows with a Time that is shorter or longer than in the first row under the header. Shorter should raise ParseError, longer is a row
        """
        header = '# Time UID PID usr-ms system-ms guest-ms Command'
        first = '999999999 1000 1852 10 20 0 sleep'
        with self.assertRaises(ParseError):
            list(jc.parsers.pidstat_s.parse([header, first, '1 0 1 99 99 99'], quiet=True))

        data = [header, first, '1000000000 1000 1852 11 20 0 sleep', header, '5 0 1 99 99 99']
        expected = [
            {"time": 999999999, "uid": 1000, "pid": 1852, "usr_ms": 10, "system_ms": 20, "guest_ms": 0, "command": "sleep"},
            {"time": 1000000000, "uid": 1000, "pid": 1852, "usr_ms": 11, "system_ms": 20, "guest_ms": 0, "command": "sleep"},
            {"time": 5, "uid": 0, "pid": 1, "usr_ms": 99, "system_ms": 99, "guest_ms": 99}
        ]
        self.assertEqual(list(jc.parsers.pidstat_s.parse(data, quiet=True)), expected)

    def test_pidstat_s_number_columns(self):
        """
        Test that the number columns of 'pidstat -h -H' with -t, -v, -R and -d are converted to numbers
        """
        cases = [
            (
                [
                    '# Time        UID      TGID       TID    %usr %system  %guest   %wait    %CPU   CPU  Command',
                    '1798582712      0     22388         -    0.00    0.00    0.00    0.00    0.00     1  python3',
                    '1798582712      0         -     22390    0.00    0.00    0.00    0.00    0.00     0  |__python3',
                ],
                [
                    {'time': 1798582712, 'uid': 0, 'tgid': 22388, 'tid': None, 'percent_usr': 0.0, 'percent_system': 0.0, 'percent_guest': 0.0, 'percent_wait': 0.0, 'percent_cpu': 0.0, 'cpu': 1, 'command': 'python3'},
                    {'time': 1798582712, 'uid': 0, 'tgid': None, 'tid': 22390, 'percent_usr': 0.0, 'percent_system': 0.0, 'percent_guest': 0.0, 'percent_wait': 0.0, 'percent_cpu': 0.0, 'cpu': 0, 'command': '|__python3'},
                ]
            ),
            (
                [
                    '# Time        UID       PID threads   fd-nr  Command',
                    '1798582712      0     22388       3       3  python3',
                ],
                [
                    {'time': 1798582712, 'uid': 0, 'pid': 22388, 'threads': 3, 'fd_nr': 3, 'command': 'python3'},
                ]
            ),
            (
                [
                    '# Time        UID       PID prio policy  Command',
                    '1798582712      0     22388    0 NORMAL  python3',
                ],
                [
                    {'time': 1798582712, 'uid': 0, 'pid': 22388, 'prio': 0, 'policy': 'NORMAL', 'command': 'python3'},
                ]
            ),
            (
                [
                    '# Time        UID       PID   kB_rd/s   kB_wr/s kB_ccwr/s iodelay  Command',
                    '1798582712      0     22388      0.00      0.00      0.00       0  python3',
                ],
                [
                    {'time': 1798582712, 'uid': 0, 'pid': 22388, 'kb_rd_s': 0.0, 'kb_wr_s': 0.0, 'kb_ccwr_s': 0.0, 'iodelay': 0, 'command': 'python3'},
                ]
            ),
        ]

        for lines, expected in cases:
            self.assertEqual(list(jc.parsers.pidstat_s.parse(lines, quiet=True)), expected)


if __name__ == '__main__':
    unittest.main()
