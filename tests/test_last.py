import os
import json
import unittest
import jc.parsers.last
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last.out'), 'r', encoding='utf-8') as f:
        centos_7_7_last = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/last.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_last = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/last.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_last = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lastb.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lastb = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lastb.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lastb = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-w.out'), 'r', encoding='utf-8') as f:
        centos_7_7_last_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/last-w.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_last_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/fedora32/last.out'), 'r', encoding='utf-8') as f:
        fedora32_last = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/last.out'), 'r', encoding='utf-8') as f:
        freebsd12_last = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/last-F.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_last_F = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-crash.out'), 'r', encoding='utf-8') as f:
        centos_7_7_last_crash = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-wF.out'), 'r', encoding='utf-8') as f:
        centos_7_7_last_wF = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-wixF.out'), 'r', encoding='utf-8') as f:
        centos_7_7_last_wixF = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.2.1/last--y.out'), 'r', encoding='utf-8') as f:
        osx_27_2_1_last_y = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last.json'), 'r', encoding='utf-8') as f:
        centos_7_7_last_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/last.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_last_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/last.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_last_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lastb.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lastb_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lastb.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lastb_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-w.json'), 'r', encoding='utf-8') as f:
        centos_7_7_last_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/last-w.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_last_w_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/fedora32/last.json'), 'r', encoding='utf-8') as f:
        fedora32_last_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/last.json'), 'r', encoding='utf-8') as f:
        freebsd12_last_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/last-F.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_4_last_F_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-crash.json'), 'r', encoding='utf-8') as f:
        centos_7_7_last_crash_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-wF.json'), 'r', encoding='utf-8') as f:
        centos_7_7_last_wF_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/last-wixF.json'), 'r', encoding='utf-8') as f:
        centos_7_7_last_wixF_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-ipv6-hostname.out'), 'r', encoding='utf-8') as f:
        generic_last_linux_ipv6_hostname = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-ipv6-hostname.json'), 'r', encoding='utf-8') as f:
        generic_last_linux_ipv6_hostname_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-boot-time-user.out'), 'r', encoding='utf-8') as f:
        generic_last_linux_boot_time_user = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-boot-time-user.json'), 'r', encoding='utf-8') as f:
        generic_last_linux_boot_time_user_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.2.1/last--y.json'), 'r', encoding='utf-8') as f:
        osx_27_2_1_last_y_json = json.loads(f.read())

    def test_last_nodata(self):
        """
        Test plain 'last' with no data
        """
        self.assertEqual(jc.parsers.last.parse('', quiet=True), [])

    def test_last_centos_7_7(self):
        """
        Test plain 'last' on Centos 7.7
        """
        self.assertEqual(jc.parsers.last.parse(self.centos_7_7_last, quiet=True), self.centos_7_7_last_json)

    def test_last_ubuntu_18_4(self):
        """
        Test plain 'last' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.last.parse(self.ubuntu_18_4_last, quiet=True), self.ubuntu_18_4_last_json)

    def test_last_osx_10_14_6(self):
        """
        Test plain 'last' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.last.parse(self.osx_10_14_6_last, quiet=True), self.osx_10_14_6_last_json)

    def test_last_y_osx_27_2_1(self):
        """
        Test 'last -y' on OSX 27.2.1
        """
        self.assertEqual(jc.parsers.last.parse(self.osx_27_2_1_last_y, quiet=True), self.osx_27_2_1_last_y_json)

    def test_lastb_centos_7_7(self):
        """
        Test plain 'lastb' on Centos 7.7
        """
        self.assertEqual(jc.parsers.last.parse(self.centos_7_7_lastb, quiet=True), self.centos_7_7_lastb_json)

    def test_lastb_ubuntu_18_4(self):
        """
        Test plain 'lastb' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.last.parse(self.ubuntu_18_4_lastb, quiet=True), self.ubuntu_18_4_lastb_json)

    def test_last_w_centos_7_7(self):
        """
        Test 'last -w' on Centos 7.7
        """
        self.assertEqual(jc.parsers.last.parse(self.centos_7_7_last_w, quiet=True), self.centos_7_7_last_w_json)

    def test_last_w_ubuntu_18_4(self):
        """
        Test 'last -w' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.last.parse(self.ubuntu_18_4_last_w, quiet=True), self.ubuntu_18_4_last_w_json)

    def test_last_F_ubuntu_20_4(self):
        """
        Test 'last -F' on Ubuntu 20.4
        """
        self.assertEqual(jc.parsers.last.parse(self.ubuntu_20_4_last_F, quiet=True), self.ubuntu_20_4_last_F_json)

    def test_last_fedora32(self):
        """
        Test plain 'last' on Fedora32
        """
        self.assertEqual(jc.parsers.last.parse(self.fedora32_last, quiet=True), self.fedora32_last_json)

    def test_last_freebsd12(self):
        """
        Test plain 'last' on FreeBSD12
        """
        self.assertEqual(jc.parsers.last.parse(self.freebsd12_last, quiet=True), self.freebsd12_last_json)

    def test_last_crash_centos_7_7(self):
        """
        Test plain 'last' on Centos 7.7 with crash entries
        """
        self.assertEqual(jc.parsers.last.parse(self.centos_7_7_last_crash, quiet=True), self.centos_7_7_last_crash_json)

    def test_last_wF_centos_7_7(self):
        """
        Test 'last -wF' on Centos 7.7
        """
        self.assertEqual(jc.parsers.last.parse(self.centos_7_7_last_wF, quiet=True), self.centos_7_7_last_wF_json)

    def test_last_wixF_centos_7_7(self):
        """
        Test 'last -wixF' on Centos 7.7
        """
        self.assertEqual(jc.parsers.last.parse(self.centos_7_7_last_wixF, quiet=True), self.centos_7_7_last_wixF_json)


    def test_last_blank_in_user(self):
        """
        Test 'lastb -w' with spaces in, and an empty, user name
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-blank-in-user.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-blank-in-user.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_w_blank_in_hostname(self):
        """
        Test 'last -w' with spaces in the hostname column
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-blank-in-hostname.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-blank-in-hostname.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_hostname_leading_blank(self):
        """
        Test 'last' with hostnames that start with a space
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-hostname-leading-blank.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-hostname-leading-blank.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_w_hostname_leading_blank(self):
        """
        Test 'last -w' with hostnames that start with a space
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-hostname-leading-blank.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-hostname-leading-blank.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_wF_hostname_leading_blank(self):
        """
        Test 'last -w -F' row where the hostname starts with a space and
        contains a login and logout time
        """
        data = 'kbrazil  pts/1         10.0.0.5 Mon Nov  2 09:00:00 2026 - Mon Nov  2 09:05:00 2026  (00:05) Mon Nov  2 08:39:00 2026   gone - no logout\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(result[0]['user'], 'kbrazil')
        self.assertEqual(result[0]['tty'], 'pts/1')
        self.assertEqual(result[0]['hostname'], ' 10.0.0.5 Mon Nov  2 09:00:00 2026 - Mon Nov  2 09:05:00 2026  (00:05)')
        self.assertEqual(result[0]['login'], 'Mon Nov 2 08:39:00 2026')
        self.assertEqual(result[0]['logout'], 'gone - no logout')
        self.assertNotIn('duration', result[0])

    def test_last_w_blank_tty(self):
        """
        Test 'lastb -w' with a blank tty column
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-blank-tty.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-blank-tty.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_F_blank_tty(self):
        """
        Test 'lastb -F' row with a blank tty and hostname
        """
        data = 'root                                   Tue Nov 14 22:14:01 2023 - Tue Nov 14 22:14:05 2023  (00:00)\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(result[0]['user'], 'root')
        self.assertEqual(result[0]['tty'], None)
        self.assertEqual(result[0]['hostname'], None)
        self.assertEqual(result[0]['login'], 'Tue Nov 14 22:14:01 2023')
        self.assertEqual(result[0]['logout'], 'Tue Nov 14 22:14:05 2023')
        self.assertEqual(result[0]['duration_seconds'], 4)

    def test_last_user_with_blanks_and_address(self):
        """
        Test 'lastb -w' row where the user name contains a tty and an address
        """
        data = 'root pts/0 198.51.100.7 ssh:notty    203.0.113.5      Tue Nov 14 22:14 - 22:14  (00:00)\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(result[0]['user'], 'root pts/0 198.51.100.7')
        self.assertEqual(result[0]['tty'], 'ssh:notty')
        self.assertEqual(result[0]['hostname'], '203.0.113.5')
        self.assertEqual(result[0]['login'], 'Tue Nov 14 22:14')

    def test_last_F_blank_in_user(self):
        """
        Test 'lastb -w -F' row with spaces in the user name
        """
        data = 'a b host ssh:notty    203.0.113.5      Tue Nov 14 22:14:01 2023 - Tue Nov 14 22:14:05 2023  (00:00)\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(result[0]['user'], 'a b host')
        self.assertEqual(result[0]['hostname'], '203.0.113.5')
        self.assertEqual(result[0]['duration_seconds'], 4)

    def test_last_line_feed_in_user(self):
        """
        Test 'lastb -w' with line feeds in user names. Such a row is spread
        over several lines and is still one record.
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-line-feed-in-user.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-line-feed-in-user.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

        # the same output with CRLF line endings
        for entry in expected:
            entry['user'] = entry['user'].replace('\n', '\r\n')
        self.assertEqual(jc.parsers.last.parse(data.replace('\n', '\r\n'), quiet=True), expected)

    def test_last_F_line_feed_in_user(self):
        """
        Test 'lastb -F' row with a line feed in the user name
        """
        data = 'x\ny      ssh:notty    203.0.113.5      Tue Nov 14 22:14:01 2023 - Tue Nov 14 22:14:05 2023  (00:00)\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['user'], 'x\ny')
        self.assertEqual(result[0]['tty'], 'ssh:notty')
        self.assertEqual(result[0]['hostname'], '203.0.113.5')
        self.assertEqual(result[0]['duration_seconds'], 4)

    def test_last_blank_line_before_row(self):
        """
        Test 'lastb -f btmp -f btmp': the blank line and the closing line of
        the first file are not part of the user name in the row after them
        """
        data = '''
root     ssh:notty    203.0.113.5      Tue Nov 14 22:13 - 22:13  (00:00)

btmp begins Tue Nov 14 22:13:20 2023
guest    ssh:notty    203.0.113.7      Tue Nov 14 22:11 - 22:11  (00:00)

btmp begins Tue Nov 14 22:11:20 2023
'''
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual([entry['user'] for entry in result], ['root', 'guest'])
        self.assertEqual([entry['hostname'] for entry in result], ['203.0.113.5', '203.0.113.7'])

    def test_last_short_line_skipped(self):
        """
        Test 'last' with a line of fewer than three words that is not part
        of a row: it is skipped
        """
        data = 'root     ssh:notty    203.0.113.5      Tue Nov 14 22:14 - 22:14  (00:00)\nx\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['user'], 'root')
        self.assertEqual(result[0]['tty'], 'ssh:notty')
        self.assertEqual(result[0]['hostname'], '203.0.113.5')

    def test_last_ipv6_hostname(self):
        """
        Test 'last' with IPv6 addresses and X displays as the hostname
        """
        self.assertEqual(jc.parsers.last.parse(self.generic_last_linux_ipv6_hostname, quiet=True), self.generic_last_linux_ipv6_hostname_json)

    def test_last_linux_boot_time_user(self):
        """
        Test 'last' on Linux with a user named boot_time keeps the user
        name unchanged (only the FreeBSD/macOS boot time row is renamed)
        """
        self.assertEqual(jc.parsers.last.parse(self.generic_last_linux_boot_time_user, quiet=True), self.generic_last_linux_boot_time_user_json)
        self.assertEqual(jc.parsers.last.parse(self.generic_last_linux_boot_time_user, raw=True, quiet=True)[0]['user'], 'boot_time')

    def test_last_w_blank_in_hostname_tty_width(self):
        """
        Test 'last -w' with spaces in a long hostname, where the words in
        front of the last 16 characters are as wide as the tty column
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-mosh.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/last-linux-w-mosh.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_wF_blank_in_hostname_tty_width(self):
        """
        Test 'last -w -F' row with a mosh hostname whose address is as wide
        as the tty column
        """
        data = 'kbrazil  pts/0        192.168.1.20 via mosh [12345] Tue Nov 14 22:13:20 2023 - Tue Nov 14 22:18:20 2023  (00:05)\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(result[0]['user'], 'kbrazil')
        self.assertEqual(result[0]['tty'], 'pts/0')
        self.assertEqual(result[0]['hostname'], '192.168.1.20 via mosh [12345]')
        self.assertEqual(result[0]['duration_seconds'], 300)

    def test_last_user_with_blanks_and_tty(self):
        """
        Test 'lastb -w' row where the user name is padded like the user and
        tty columns
        """
        data = 'root     pts/0        ssh:notty    203.0.113.5      Tue Nov 14 22:14 - 22:14  (00:00)\n'
        result = jc.parsers.last.parse(data, quiet=True)
        self.assertEqual(result[0]['user'], 'root     pts/0')
        self.assertEqual(result[0]['tty'], 'ssh:notty')
        self.assertEqual(result[0]['hostname'], '203.0.113.5')

    def test_last_darwin_reboot_and_shutdown_time(self):
        """
        Test the 'reboot time' and 'shutdown time' lines of 'last' on macOS
        """
        data = (
            'reboot time                                Sat Dec 19 21:59\n'
            'shutdown time                              Sat Dec 19 21:15\n'
            '\n'
            'wtmp begins Sun Jan 18 16:57:12 IST 2026\n'
        )
        self.assertEqual(
            jc.parsers.last.parse(data, quiet=True),
            [
                {'user': 'reboot time', 'tty': None, 'hostname': None, 'login': 'Sat Dec 19 21:59'},
                {'user': 'shutdown time', 'tty': None, 'hostname': None, 'login': 'Sat Dec 19 21:15'}
            ]
        )

    def test_last_day_first(self):
        """
        Test 'last', 'last -y', and 'last -s' on macOS 27.2.1 in the en_IN locale, which print the day before the month (also en_GB and en_AU)
        """
        data = (
            'user       ttys000                         Thu 31 Dec 15:29   still logged in\n'
            'user       ttys001                         Wed 30 Dec 15:08 - 15:08  (00:00)\n'
            'reboot time                                Tue  8 Dec 07:09\n'
            'user       ttys001                         Tue  8 Dec 06:03 - crash  (01:05)\n'
            'user       console                         Sat  5 Dec 11:35 - crash (2+19:34)\n'
        )
        expected = [
            {"user":"user","tty":"ttys000","hostname":None,"login":"Thu 31 Dec 15:29","logout":"still logged in"},
            {"user":"user","tty":"ttys001","hostname":None,"login":"Wed 30 Dec 15:08","logout":"15:08","duration":"00:00"},
            {"user":"reboot time","tty":None,"hostname":None,"login":"Tue 8 Dec 07:09"},
            {"user":"user","tty":"ttys001","hostname":None,"login":"Tue 8 Dec 06:03","logout":"crash","duration":"01:05"},
            {"user":"user","tty":"console","hostname":None,"login":"Sat 5 Dec 11:35","logout":"crash","duration":"67:34"}
        ]
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

        # the same rows with a hostname
        data = data.replace('ttys001                 ', 'ttys001  192.168.1.20   ')
        for entry in expected:
            if entry['tty'] == 'ttys001':
                entry['hostname'] = '192.168.1.20'
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

        # last -y
        data = (
            'user       ttys000                         Thu 31 Dec 2026 15:29   still logged in\n'
            'user       ttys001                         Wed 30 Dec 2026 15:08 - 15:08  (00:00)\n'
        )
        expected = [
            {"user":"user","tty":"ttys000","hostname":None,"login":"Thu 31 Dec 2026 15:29","logout":"still logged in"},
            {"user":"user","tty":"ttys001","hostname":None,"login":"Wed 30 Dec 2026 15:08","logout":"15:08","duration":"00:00"}
        ]
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

        # last -s
        data = 'user       ttys000                         Wed 30 Dec 14:18 - 14:18  (       0)\n'
        expected = [
            {"user":"user","tty":"ttys000","hostname":None,"login":"Wed 30 Dec 14:18","logout":"14:18","duration":"0","duration_seconds":0}
        ]
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)

    def test_last_s(self):
        """
        Test 'last -s' and 'last -s -y' on macOS 26.5.2, which print the
        duration as a number of seconds padded with spaces
        """
        data = (
            'kbrazil    console                         Sun Jan  4 10:12   still logged in\n'
            'reboot time                                Sun Jan  4 10:11\n'
            'kbrazil    ttys001                         Sat Jan  3 09:00 - crash  (    7200)\n'
            'kbrazil    console                         Thu Jan  1 08:00 - 09:30  (   91800)\n'
            'kbrazil    ttys002                         Fri Jan  2 10:00 - 10:00  (       0)\n'
            '\n'
            'wtmp begins Thu Jan  1 07:59:30 UTC 2026\n'
        )
        expected = [
            {'user': 'kbrazil', 'tty': 'console', 'hostname': None, 'login': 'Sun Jan 4 10:12', 'logout': 'still logged in'},
            {'user': 'reboot time', 'tty': None, 'hostname': None, 'login': 'Sun Jan 4 10:11'},
            {'user': 'kbrazil', 'tty': 'ttys001', 'hostname': None, 'login': 'Sat Jan 3 09:00', 'logout': 'crash', 'duration': '7200', 'duration_seconds': 7200},
            {'user': 'kbrazil', 'tty': 'console', 'hostname': None, 'login': 'Thu Jan 1 08:00', 'logout': '09:30', 'duration': '91800', 'duration_seconds': 91800},
            {'user': 'kbrazil', 'tty': 'ttys002', 'hostname': None, 'login': 'Fri Jan 2 10:00', 'logout': '10:00', 'duration': '0', 'duration_seconds': 0}
        ]
        self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.last.parse(data.replace('\n', '\r\n'), quiet=True), expected)

        data = 'kbrazil    console                         Thu Jan  1 2026 10:00 - crash  (  172800)\n'
        self.assertEqual(
            jc.parsers.last.parse(data, quiet=True),
            [{'user': 'kbrazil', 'tty': 'console', 'hostname': None, 'login': 'Thu Jan 1 2026 10:00', 'logout': 'crash', 'duration': '172800', 'duration_seconds': 172800}]
        )

    def test_last_a(self):
        """
        Test 'last -a', 'last -aF' and 'lastb -a' (not supported), which print the hostname at the
        end of the row
        """
        rows = (
            'joeuser  pts/3        Mon Dec 28 19:22    gone - no logout  tmux(8801).%0\n',
            'joeuser  pts/5        Mon Dec 28 16:57   still logged in    192.0.2.45\n',
            'joeuser  pts/0        Wed Dec 23 19:27 - 21:27  (02:00)     192.0.2.44\n',
            'tester   pts/2        Mon Nov 23 19:27 - down  (1+00:00)    a-very-long-hostname.subdomain.example.com\n',
            'reboot   system boot  Fri Dec 25 19:27   still running      6.8.0-51-generic\n',
            'joeuser  ssh:notty    Tue Dec 22 21:13 - 21:13  (00:00)     192.0.2.3\n',
            'joeuser  pts/3        Mon Dec 28 19:22:47 2026   gone - no logout                      192.0.2.44\n',
            'joeuser  pts/0        Wed Dec 23 19:27:47 2026 - Wed Dec 23 21:27:47 2026  (02:00)     192.0.2.44\n',
            'joeuser  pts/0        Wed Nov 25 19:27:47 2026 - crash                    (3+00:00)    198.51.100.23\n',
            '\u65e5\u672c\u8a9e pts/2        Tue Dec 22 20:59    gone - no logout  192.0.2.2\n',
        )
        no_host = 'root     tty2         Sun Dec 27 17:27   still logged in\n'

        for row in rows:
            for data in (row, no_host + row + '\nwtmp begins Sun Nov 23 19:27:47 2025\n'):
                with self.subTest(data=data):
                    with self.assertRaisesRegex(ParseError, 'option of last is not supported'):
                        jc.parsers.last.parse(data, quiet=True)

        # rows without a hostname are the same as without -a
        self.assertEqual(jc.parsers.last.parse(no_host, quiet=True), [{
            'user': 'root', 'tty': 'tty2', 'hostname': None,
            'login': 'Sun Dec 27 17:27', 'logout': 'still logged in'
        }])

    def test_last_time_format(self):
        """
        Test 'last --time-format=iso' and 'last --time-format=notime' (not supported) of util-linux
        and wtmpdb
        """
        rows = {
            'iso': (
                'joeuser  pts/5        192.0.2.45       2026-12-28T16:57:47-08:00 - 2026-12-28T17:27:47-08:00  (00:30)\n',
                'tester   pts/2        host.example.com 2026-12-28T16:27:47-0800   gone - no logout\n',
                'root     tty2                          2026-12-27T17:27:47-08:00   still logged in\n',
                'john     pts/3        192.0.2.11       2026-12-26T05:01:40-0800  - still logged in           \n',
            ),
            'notime': (
                'joeuser  pts/5        192.0.2.45          (00:30)\n',
                'tester   pts/2        host.example.com   no logout\n',
                'root     tty2                            logged in\n',
                'reboot   system boot  6.8.0-51-generic   running\n',
                'john     pts/3        192.0.2.11        -  \n',
                'jane     pts/0        2001:db8::1       -  (1+23:13)\n',
            )
        }
        for name, lines in rows.items():
            for data in lines:
                with self.subTest(data=data):
                    with self.assertRaisesRegex(ParseError, f'time-format={name} option of last is not supported'):
                        jc.parsers.last.parse(data, quiet=True)

    def test_last_wtmpdb(self):
        """
        Test the output of wtmpdb's 'last', captured on Debian 13
        """
        data = (
            'alice    pts/0                         Sat Dec 26 22:20 - still logged in\n'
            'alice    pts/0                         Sat Dec 26 22:19 - 22:20  (00:01)\n'
            's-reboot system boot  6.18.60-railway  Sat Dec 26 22:19 - still running\n'
            '\n'
            'wtmpdb begins Sat Dec 26 22:19:47 2026\n'
        )
        self.assertEqual(
            jc.parsers.last.parse(data, quiet=True),
            [
                {'user': 'alice', 'tty': 'pts/0', 'hostname': None, 'login': 'Sat Dec 26 22:20', 'logout': 'still logged in'},
                {'user': 'alice', 'tty': 'pts/0', 'hostname': None, 'login': 'Sat Dec 26 22:19', 'logout': '22:20', 'duration': '00:01'},
                {'user': 's-reboot', 'tty': 'system boot', 'hostname': '6.18.60-railway', 'login': 'Sat Dec 26 22:19', 'logout': 'running'}
            ]
        )

    def test_last_wtmpdb_fixtures(self):
        """
        Test 'last -x' and 'last -w -F' of wtmpdb 0.73.0 on Debian 13
        """
        for name in ('last-linux-wtmpdb-x', 'last-linux-wtmpdb-wF'):
            with self.subTest(name=name):
                path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name)
                with open(f'{path}.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(f'{path}.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())
                self.assertEqual(jc.parsers.last.parse(data, quiet=True), expected)



if __name__ == '__main__':
    unittest.main()
