import os
import json
import unittest
import jc.parsers.w
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/w.out'), 'r', encoding='utf-8') as f:
        centos_7_7_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/w.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/w.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/w.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/nixos/w.out'), 'r', encoding='utf-8') as f:
        nixos_w = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/w.json'), 'r', encoding='utf-8') as f:
        centos_7_7_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/w.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/w.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/w.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/nixos/w.json'), 'r', encoding='utf-8') as f:
        nixos_w_json = json.loads(f.read())


    def test_w_nodata(self):
        """
        Test 'w' with no data
        """
        self.assertEqual(jc.parsers.w.parse('', quiet=True), [])

    def test_w_centos_7_7(self):
        """
        Test 'w' on Centos 7.7
        """
        self.assertEqual(jc.parsers.w.parse(self.centos_7_7_w, quiet=True), self.centos_7_7_w_json)

    def test_w_ubuntu_18_4(self):
        """
        Test 'w' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.w.parse(self.ubuntu_18_4_w, quiet=True), self.ubuntu_18_4_w_json)

    def test_w_osx_10_11_6(self):
        """
        Test 'w' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.w.parse(self.osx_10_11_6_w, quiet=True), self.osx_10_11_6_w_json)

    def test_w_osx_10_14_6(self):
        """
        Test 'w' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.w.parse(self.osx_10_14_6_w, quiet=True), self.osx_10_14_6_w_json)

    def test_w_nixos(self):
        """
        Test 'w' on nixos
        """
        self.assertEqual(jc.parsers.w.parse(self.nixos_w, quiet=True), self.nixos_w_json)

    def test_w_uptime_line_only(self):
        """
        Test 'w' with only the uptime line (e.g. `w | head -1`) raises
        ParseError instead of leaking an IndexError
        """
        uptime_line = '10:15  up 20 days, 19:44, 8 users, load averages: 0.86 0.45 0.37\n'
        with self.assertRaises(ParseError):
            jc.parsers.w.parse(uptime_line, quiet=True)

    def test_w_uptime_line_with_blank_line(self):
        """
        Test 'w' with the uptime line followed by an empty line raises the same
        ParseError as the uptime line on its own
        """
        data = '10:15  up 20 days, 19:44, 8 users, load averages: 0.86 0.45 0.37\n\n'
        with self.assertRaises(ParseError):
            jc.parsers.w.parse(data, quiet=True)

    def test_w_row_cut_before_from_column(self):
        """
        Test 'w' with output cut off after the header, inside a row that has
        not reached the FROM column (e.g. `w | head -c 120`), returns the
        columns that are present instead of raising IndexError
        """
        data = (
            '10:15  up 20 days, 19:44, 8 users, load averages: 0.86 0.45 0.37\n'
            'USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU WHAT\n'
            'kbrazil  pts/0\n'
        )
        self.assertEqual(jc.parsers.w.parse(data, quiet=True), [{'user': 'kbrazil', 'tty': 'pts/0'}])

    def test_w_blank_rows_are_skipped(self):
        """
        Test 'w' skips blank and whitespace-only rows instead of raising
        IndexError
        """
        data = (
            '10:15  up 20 days, 19:44, 8 users, load averages: 0.86 0.45 0.37\n'
            'USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU WHAT\n'
            '\n'
            '   \n'
            'kbrazil  pts/0    192.168.1.5      09:12    1.00s  0.05s  0.01s w\n'
        )
        self.assertEqual(jc.parsers.w.parse(data, quiet=True), [{
            'user': 'kbrazil',
            'tty': 'pts/0',
            'from': '192.168.1.5',
            'login_at': '09:12',
            'idle': '1.00s',
            'jcpu': '0.05s',
            'pcpu': '0.01s',
            'what': 'w'
        }])

    def test_w_blank_tty(self):
        """
        Test 'w' with a session without a terminal, which has a blank TTY
        """
        data = (
            ' 15:04:42 up 19 days, 17:29,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU  WHAT\n'
            'kbrazil           192.168.1.5      14:48    1:18m  0.00s   ?    sshd: kbrazil [priv]\n'
        )
        self.assertEqual(jc.parsers.w.parse(data, quiet=True), [{
            'user': 'kbrazil',
            'tty': None,
            'from': '192.168.1.5',
            'login_at': '14:48',
            'idle': '1:18m',
            'jcpu': '0.00s',
            'pcpu': '?',
            'what': 'sshd: kbrazil [priv]'
        }])

    def test_w_blank_tty_without_from_column(self):
        """
        Test 'w -f' with a blank TTY
        """
        data = (
            ' 15:04:42 up 19 days, 17:29,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'USER     TTY        LOGIN@   IDLE   JCPU   PCPU  WHAT\n'
            'kbrazil            14:48    1:18m  0.00s  0.00s sshd: kbrazil [priv]\n'
        )
        result = jc.parsers.w.parse(data, quiet=True)[0]
        self.assertEqual(result['tty'], None)
        self.assertEqual(result['login_at'], '14:48')
        self.assertEqual(result['what'], 'sshd: kbrazil [priv]')

    def test_w_blank_tty_with_aligned_login_header(self):
        """
        Test 'w -f' with a blank TTY when LOGIN@ values start under the header
        """
        data = (
            ' 15:46:00 up 19 days, 18:10,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'USER     TTY       LOGIN@   IDLE   JCPU   PCPU  WHAT\n'
            'kbrazil  pts/8     15:44   12.00s  0.08s   ?    tmux new-session\n'
            'kbrazil            15:44    1:59m  0.00s   ?    sshd: kbrazil [priv]\n'
        )
        result = jc.parsers.w.parse(data, quiet=True)
        self.assertEqual([r['tty'] for r in result], ['pts/8', None])
        self.assertEqual([r['login_at'] for r in result], ['15:44', '15:44'])
        self.assertEqual(result[1]['what'], 'sshd: kbrazil [priv]')

    def test_w_blank_from_keeps_whole_command(self):
        """
        Test 'w' with a blank FROM and a command with arguments
        """
        data = (
            ' 10:25:20 up 16:03,  2 users,  load average: 0.00, 0.01, 0.05\n'
            'USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU WHAT\n'
            'kbrazil  ttyS0                     Fri18   32:16   2.66s  2.66s vim notes about w.txt\n'
        )
        result = jc.parsers.w.parse(data, quiet=True)[0]
        self.assertEqual(result['from'], None)
        self.assertEqual(result['what'], 'vim notes about w.txt')

    def test_w_no_header(self):
        """
        Test 'w -h', which prints no uptime or header line, raises ParseError
        instead of using the first entry as the header
        """
        data = (
            'alice    console  -                Sun18   1day -\n'
            'alice    s000     -                Mon14      3 -zsh\n'
        )
        self.assertRaises(ParseError, jc.parsers.w.parse, data, quiet=True)

    def test_w_d_process_list(self):
        """
        Test 'w -d' on FreeBSD 15.2, which prints the processes of each session
        on tab-indented lines, raises ParseError instead of making them user rows
        """
        data = (
            ' 2:12PM  up 3 mins, 6 users, load averages: 0.80, 0.42, 0.17\n'
            'USER       TTY      FROM                                      LOGIN@  IDLE WHAT\n'
            '\t\t2206      sle (sleep)\n'
            'joeuser    pts/3    localhost                                 2:11PM     - sle \n'
            '\t\t2210      vi\n'
            'joeuser    pts/5    2001:db8:ffff::10                         2:11PM     - vi\n'
        )
        with self.assertRaisesRegex(ParseError, 'w -d'):
            jc.parsers.w.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
