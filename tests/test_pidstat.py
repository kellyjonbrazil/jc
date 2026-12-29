import os
import unittest
import json
import jc.parsers.pidstat
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # new input fixtures
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-linux-stray-line.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_stray_line = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hw-newline-name.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_hw_newline_name = f.read()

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
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hl.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hdlrsuw.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hdlrsuw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/pidstat-hdlrsuw-2-5.json'), 'r', encoding='utf-8') as f:
        centos_7_7_pidstat_hdlrsuw_2_5_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-ht.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_ht_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hl-hash-line.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_hl_hash_line = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hl-hash-line.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_hl_hash_line_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hrdsu-human.out'), 'r', encoding='utf-8') as f:
        generic_pidstat_hrdsu_human = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/pidstat-hrdsu-human.json'), 'r', encoding='utf-8') as f:
        generic_pidstat_hrdsu_human_json = json.loads(f.read())

    def test_pidstat_nodata(self):
        """
        Test 'pidstat' with no data
        """
        self.assertEqual(jc.parsers.pidstat.parse('', quiet=True), [])

    def test_pidstat(self):
        """
        Test 'pidstat' without -h... should raise ParseError
        """
        self.assertRaises(ParseError, jc.parsers.pidstat.parse, self.centos_7_7_pidstat, quiet=True)

    def test_pidstat_hl_centos_7_7(self):
        """
        Test 'pidstat -hl' on Centos 7.7
        """
        self.assertEqual(jc.parsers.pidstat.parse(self.centos_7_7_pidstat_hl, quiet=True), self.centos_7_7_pidstat_hl_json)

    def test_pidstat_hdlrsuw_centos_7_7(self):
        """
        Test 'pidstat -hdlrsuw' on Centos 7.7
        """
        self.assertEqual(jc.parsers.pidstat.parse(self.centos_7_7_pidstat_hdlrsuw, quiet=True), self.centos_7_7_pidstat_hdlrsuw_json)

    def test_pidstat_hdlrsuw_2_5_centos_7_7(self):
        """
        Test 'pidstat -hdlrsuw 2 5' on Centos 7.7
        """
        self.assertEqual(jc.parsers.pidstat.parse(self.centos_7_7_pidstat_hdlrsuw_2_5, quiet=True), self.centos_7_7_pidstat_hdlrsuw_2_5_json)

    def test_pidstat_ht(self):
        """
        Test 'pidstat -hT'
        """
        self.assertEqual(jc.parsers.pidstat.parse(self.generic_pidstat_ht, quiet=True), self.generic_pidstat_ht_json)

    def test_pidstat_hrdsu_human(self):
        """
        Test 'pidstat -hH --human -rdsu' (sysstat 12.7.9) with sizes printed with units
        """
        self.assertEqual(jc.parsers.pidstat.parse(self.generic_pidstat_hrdsu_human, quiet=True), self.generic_pidstat_hrdsu_human_json)

    def test_pidstat_hl_hash_line(self):
        """
        Test 'pidstat -hl' with a '#' line that is not the pidstat header
        """
        self.assertEqual(jc.parsers.pidstat.parse(self.generic_pidstat_hl_hash_line, quiet=True), self.generic_pidstat_hl_hash_line_json)


    def test_pidstat_stray_line(self):
        """
        Test 'pidstat -hl' with a line that is not pidstat data after the header. Should raise ParseError
        """
        self.assertRaises(ParseError, jc.parsers.pidstat.parse, self.generic_pidstat_stray_line, quiet=True)

    def test_pidstat_ragged_rows(self):
        """
        Test 'pidstat' rows with fewer or more fields than the header. Fewer should raise ParseError, more go into the last column
        """
        header = '# Time UID PID Command\n'
        for bad in ('1646857494   0', 'random'):
            self.assertRaises(ParseError, jc.parsers.pidstat.parse, header + bad, quiet=True)

        data = header + '  1646857494   0   2 kthreadd\n  1646857494   0   3\n   \n  1646857494   0   4 a command with spaces\n'
        expected = [
            {"time": 1646857494, "uid": 0, "pid": 2, "command": "kthreadd"},
            {"time": 1646857494, "uid": 0, "pid": 3},
            {"time": 1646857494, "uid": 0, "pid": 4, "command": "a command with spaces"}
        ]
        self.assertEqual(jc.parsers.pidstat.parse(data, quiet=True), expected)

    def test_pidstat_line_break_chars_in_command(self):
        """
        Test 'pidstat -hl' with CR and other line-break characters inside the command. Should stay in one row
        """
        header = '#      Time   UID       PID    %usr %system  %guest    %CPU   CPU  Command\n'
        for sep in ('\r', '\x0b', '\x0c', '\x1c', '\x85', ' '):
            data = header + ' 1646859134     0         6    0.00    0.00    0.00    0.03     0  foo' + sep + 'bar baz\n'
            result = jc.parsers.pidstat.parse(data, quiet=True)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]['command'], 'foo' + sep + 'bar baz')
            self.assertEqual(result[0]['percent_cpu'], 0.03)

    def test_pidstat_hw_newline_name(self):
        """
        Test 'pidstat -hHw' with a process name that has a line break in it. The rest of the name has enough fields for the header but a shorter Time than the rows. Should raise ParseError
        """
        self.assertRaises(ParseError, jc.parsers.pidstat.parse, self.generic_pidstat_hw_newline_name, quiet=True)

    def test_pidstat_short_time(self):
        """
        Test 'pidstat -h' rows with a Time that is shorter or longer than in the first row under the header. Shorter should raise ParseError, longer is a row
        """
        header = '# Time UID PID usr-ms system-ms guest-ms Command\n'
        first = '999999999 1000 1852 10 20 0 sleep\n'
        self.assertRaises(ParseError, jc.parsers.pidstat.parse, header + first + '1 0 1 99 99 99\n', quiet=True)

        data = header + first + '1000000000 1000 1852 11 20 0 sleep\n' + header + '5 0 1 99 99 99\n'
        expected = [
            {"time": 999999999, "uid": 1000, "pid": 1852, "usr_ms": 10, "system_ms": 20, "guest_ms": 0, "command": "sleep"},
            {"time": 1000000000, "uid": 1000, "pid": 1852, "usr_ms": 11, "system_ms": 20, "guest_ms": 0, "command": "sleep"},
            {"time": 5, "uid": 0, "pid": 1, "usr_ms": 99, "system_ms": 99, "guest_ms": 99}
        ]
        self.assertEqual(jc.parsers.pidstat.parse(data, quiet=True), expected)

    def test_pidstat_number_columns(self):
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
            self.assertEqual(jc.parsers.pidstat.parse('\n'.join(lines), quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
