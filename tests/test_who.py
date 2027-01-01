import os
import json
import unittest
import jc.parsers.who

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/who.out'), 'r', encoding='utf-8') as f:
        centos_7_7_who = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/who.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_who = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/who.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_who = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/who-a.out'), 'r', encoding='utf-8') as f:
        centos_7_7_who_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/who-a.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_who_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/who-a.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_who_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/who-login-screen.out'), 'r', encoding='utf-8') as f:
        generic_who_login_screen = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/who-tabs.out'), 'r', encoding='utf-8') as f:
        generic_who_tabs = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian13/who.out'), 'r', encoding='utf-8') as f:
        debian13_who = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.2.1/who-a.out'), 'r', encoding='utf-8') as f:
        osx_27_2_1_who_a = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/who.json'), 'r', encoding='utf-8') as f:
        centos_7_7_who_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/who.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_who_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/who.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_who_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/who-a.json'), 'r', encoding='utf-8') as f:
        centos_7_7_who_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/who-a.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_who_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/who-a.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_who_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/who-login-screen.json'), 'r', encoding='utf-8') as f:
        generic_who_login_screen_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/who-tabs.json'), 'r', encoding='utf-8') as f:
        generic_who_tabs_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian13/who.json'), 'r', encoding='utf-8') as f:
        debian13_who_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.2.1/who-a.json'), 'r', encoding='utf-8') as f:
        osx_27_2_1_who_a_json = json.loads(f.read())


    def test_who_nodata(self):
        """
        Test 'who' with no data
        """
        self.assertEqual(jc.parsers.who.parse('', quiet=True), [])

    def test_who_centos_7_7(self):
        """
        Test 'who' on Centos 7.7
        """
        self.assertEqual(jc.parsers.who.parse(self.centos_7_7_who, quiet=True), self.centos_7_7_who_json)

    def test_who_ubuntu_18_4(self):
        """
        Test 'who' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.who.parse(self.ubuntu_18_4_who, quiet=True), self.ubuntu_18_4_who_json)

    def test_who_osx_10_14_6(self):
        """
        Test 'who' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.who.parse(self.osx_10_14_6_who, quiet=True), self.osx_10_14_6_who_json)

    def test_who_a_centos_7_7(self):
        """
        Test 'who -a' on Centos 7.7
        """
        self.assertEqual(jc.parsers.who.parse(self.centos_7_7_who_a, quiet=True), self.centos_7_7_who_a_json)

    def test_who_a_ubuntu_18_4(self):
        """
        Test 'who -a' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.who.parse(self.ubuntu_18_4_who_a, quiet=True), self.ubuntu_18_4_who_a_json)

    def test_who_a_osx_10_14_6(self):
        """
        Test 'who -a' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.who.parse(self.osx_10_14_6_who_a, quiet=True), self.osx_10_14_6_who_a_json)

    def test_who_login_screen(self):
        """
        Test 'who' with (login screen) as remote
        """
        self.assertEqual(jc.parsers.who.parse(self.generic_who_login_screen, quiet=True), self.generic_who_login_screen_json)

    def test_who_tabs(self):
        """
        Test 'who' with tab separators and a process name
        """
        self.assertEqual(jc.parsers.who.parse(self.generic_who_tabs, quiet=True), self.generic_who_tabs_json)

    def test_who_debian13(self):
        """
        Test 'who' on Debian13
        """
        self.assertEqual(jc.parsers.who.parse(self.debian13_who, quiet=True), self.debian13_who_json)

    def test_who_a_osx_27_2_1(self):
        """
        Test 'who -a' on macOS 27.2.1, which has no idle time or pid columns
        """
        self.assertEqual(jc.parsers.who.parse(self.osx_27_2_1_who_a, quiet=True), self.osx_27_2_1_who_a_json)

    def test_who_osx_state_and_idle(self):
        """
        Test 'who -TuH' on macOS 27.2.1, which has an idle time but no pid
        """
        data = (
            'NAME             S LINE         TIME         IDLE  FROM            \n'
            'joeuser          + console      Dec 27 14:25 06:11 \n'
            'joeuser          + ttys002      Dec 28 16:06 04:23 (192.168.1.5)\n'
        )
        expected = [
            {'user': 'joeuser', 'writeable_tty': '+', 'tty': 'console', 'time': 'Dec 27 14:25', 'idle': '06:11', 'epoch': None},
            {'user': 'joeuser', 'writeable_tty': '+', 'tty': 'ttys002', 'time': 'Dec 28 16:06', 'idle': '04:23', 'from': '192.168.1.5', 'epoch': None}
        ]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

    def test_who_osx_blank_tty(self):
        """
        Test 'who am i' on macOS 27.2.1 in a terminal without a login record
        """
        data = 'joeuser                       Dec 28 16:24 \n'
        expected = [{'user': 'joeuser', 'time': 'Dec 28 16:24', 'epoch': None}]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

    def test_who_osx_day_first(self):
        """
        Test 'who -a', 'who -uTH', 'who -u' and 'who am i' on macOS 27.3 with LANG=en_IN.UTF-8,
        which prints the day before the month
        """
        data = (
            '                 system boot   1 Jan 19:04 \n'
            'joeuser          console       1 Jan 19:04 \n'
            'joeuser          ttys000       1 Jan 19:13 \n'
            '   .       run-level 3\n'
        )
        expected = [
            {'event': 'reboot', 'time': '1 Jan 19:04', 'epoch': None},
            {'user': 'joeuser', 'tty': 'console', 'time': '1 Jan 19:04', 'epoch': None},
            {'user': 'joeuser', 'tty': 'ttys000', 'time': '1 Jan 19:13', 'epoch': None}
        ]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

        data = (
            'NAME             S LINE         TIME         IDLE  FROM            \n'
            'joeuser          + console       1 Jan 19:04 00:17 \n'
            'joeuser          + ttys000       1 Jan 19:13   .   \n'
        )
        expected = [
            {'user': 'joeuser', 'writeable_tty': '+', 'tty': 'console', 'time': '1 Jan 19:04', 'idle': '00:17', 'epoch': None},
            {'user': 'joeuser', 'writeable_tty': '+', 'tty': 'ttys000', 'time': '1 Jan 19:13', 'idle': '.', 'epoch': None}
        ]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

        # the address in the last row is added
        data = (
            'joeuser          console       1 Jan 19:04 00:14      423 \n'
            'joeuser          ttys000       1 Jan 19:13   .       1214 (192.168.1.5)\n'
        )
        expected = [
            {'user': 'joeuser', 'tty': 'console', 'time': '1 Jan 19:04', 'idle': '00:14', 'pid': 423, 'epoch': None},
            {'user': 'joeuser', 'tty': 'ttys000', 'time': '1 Jan 19:13', 'idle': '.', 'pid': 1214, 'from': '192.168.1.5', 'epoch': None}
        ]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

        data = 'joeuser                        1 Jan 19:19 \n'
        expected = [{'user': 'joeuser', 'time': '1 Jan 19:19', 'epoch': None}]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

    def test_who_a_freebsd(self):
        """
        Test 'who -aH' on FreeBSD (from the EXAMPLES section of its man page)
        """
        data = (
            'NAME             S LINE         TIME         IDLE  FROM\n'
            '                 - system boot  Aug 26 16:23   .\n'
            'fernape          - ttyv0        Aug 26 16:23   .\n'
            'root             - ttyv1        Aug 26 16:23 00:01\n'
        )
        expected = [
            {'event': 'reboot', 'time': 'Aug 26 16:23', 'epoch': None},
            {'user': 'fernape', 'writeable_tty': '-', 'tty': 'ttyv0', 'time': 'Aug 26 16:23', 'idle': '.', 'epoch': None},
            {'user': 'root', 'writeable_tty': '-', 'tty': 'ttyv1', 'time': 'Aug 26 16:23', 'idle': '00:01', 'epoch': None}
        ]
        self.assertEqual(jc.parsers.who.parse(data, quiet=True), expected)

    def test_who_user_names_like_events(self):
        """
        Test users named like events are users, not events
        """
        data = (
            'run-level pts/1        2020-02-29 18:28 (203.0.113.7)\n'
            'LOGIN     pts/2        2020-02-29 18:28 (203.0.113.8)\n'
            'reboot    pts/3        2020-02-29 18:28 (203.0.113.9)\n'
        )
        result = jc.parsers.who.parse(data, quiet=True)
        self.assertEqual([x['user'] for x in result], ['run-level', 'LOGIN', 'reboot'])
        self.assertEqual([x['tty'] for x in result], ['pts/1', 'pts/2', 'pts/3'])
        self.assertEqual([x['from'] for x in result], ['203.0.113.7', '203.0.113.8', '203.0.113.9'])
        self.assertTrue(all('event' not in x for x in result))

    def test_who_c_locale_events(self):
        """
        Test events with a three field time (C locale)
        """
        data = (
            '           system boot  Nov 19 18:33\n'
            '           run-level 3  Nov 19 18:33\n'
            'LOGIN      tty1         Nov 19 18:33               1833 id=tty1\n'
            '           pts/3        Nov 19 18:33              1 id=ts/3  term=0 exit=0\n'
        )
        result = jc.parsers.who.parse(data, quiet=True)
        self.assertEqual(result[0]['event'], 'reboot')
        self.assertEqual(result[0]['time'], 'Nov 19 18:33')
        self.assertEqual(result[1]['event'], 'run-level 3')
        self.assertEqual(result[1]['time'], 'Nov 19 18:33')
        self.assertEqual(result[2]['event'], 'login')
        self.assertEqual(result[2]['time'], 'Nov 19 18:33')
        self.assertEqual(result[2]['pid'], 1833)
        self.assertEqual(result[2]['comment'], 'id=tty1')
        self.assertEqual(result[3]['tty'], 'pts/3')
        self.assertEqual(result[3]['time'], 'Nov 19 18:33')
        self.assertEqual(result[3]['pid'], 1)
        self.assertEqual(result[3]['comment'], 'id=ts/3 term=0 exit=0')

    def test_who_blank_name_not_pts(self):
        """
        Test a row with a blank NAME column and a tty that is not pts
        """
        data = '           tty1         2023-11-14 10:00              0 id=1  term=0 exit=0\n'
        result = jc.parsers.who.parse(data, quiet=True)
        self.assertNotIn('user', result[0])
        self.assertEqual(result[0]['tty'], 'tty1')
        self.assertEqual(result[0]['time'], '2023-11-14 10:00')
        self.assertEqual(result[0]['pid'], 0)
        self.assertEqual(result[0]['comment'], 'id=1 term=0 exit=0')

    def test_who_stripped_input(self):
        """
        Test 'who -a' and 'who -b' output with the leading blanks of the first
        line removed, as by .strip(): the first line is still an event
        """
        for data in (self.centos_7_7_who_a, self.ubuntu_18_4_who_a):
            with self.subTest(data=data[:30]):
                self.assertEqual(jc.parsers.who.parse(data.strip(), quiet=True),
                                 jc.parsers.who.parse(data, quiet=True))

        result = jc.parsers.who.parse('system boot  2020-02-29 12:13', quiet=True)
        self.assertEqual(result, [{'event': 'reboot', 'time': '2020-02-29 12:13', 'epoch': result[0]['epoch']}])

        result = jc.parsers.who.parse('run-level 3  2020-02-29 12:13', quiet=True)
        self.assertEqual(result[0]['event'], 'run-level 3')

    def test_who_stripped_input_user_rows(self):
        """
        Test that only the first line of stripped input can be an event, and
        a first line with a tty after the name is still a user
        """
        result = jc.parsers.who.parse('run-level pts/1        2020-02-29 18:28 (203.0.113.7)', quiet=True)
        self.assertEqual(result[0]['user'], 'run-level')
        self.assertNotIn('event', result[0])

        data = 'root     tty1         2020-02-29 12:13\nsystem boot  2020-02-29 12:13\n'
        result = jc.parsers.who.parse(data, quiet=True)
        self.assertEqual([x.get('user') for x in result], ['root', 'system'])


if __name__ == '__main__':
    unittest.main()
