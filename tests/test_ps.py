import os
import json
import unittest
import jc.parsers.ps

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ps-ef.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ps_ef = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ps-ef.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ps_ef = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ps-ef.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ps_ef = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ps-ef.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ps_ef = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ps-axu.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ps_axu = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ps-axu.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ps_axu = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ps-axu.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ps_axu = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ps-axu.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ps_axu = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ps-axu-user-space.out'), 'r', encoding='utf-8') as f:
        generic_ps_axu_user_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ps-ef-user-space.out'), 'r', encoding='utf-8') as f:
        generic_ps_ef_user_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ps-eo-user-pid-comm.out'), 'r', encoding='utf-8') as f:
        generic_ps_eo_user_pid_comm = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.3.1/ps-M.out'), 'r', encoding='utf-8') as f:
        osx_27_3_1_ps_M = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-26.04/ps-eZ.out'), 'r', encoding='utf-8') as f:
        ubuntu_26_04_ps_eZ = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-26.04/ps-efZ.out'), 'r', encoding='utf-8') as f:
        ubuntu_26_04_ps_efZ = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.3.1/ps-M.json'), 'r', encoding='utf-8') as f:
        osx_27_3_1_ps_M_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-26.04/ps-eZ.json'), 'r', encoding='utf-8') as f:
        ubuntu_26_04_ps_eZ_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-26.04/ps-efZ.json'), 'r', encoding='utf-8') as f:
        ubuntu_26_04_ps_efZ_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ps-ef.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ps_ef_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ps-ef.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ps_ef_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ps-ef.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ps_ef_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ps-ef.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ps_ef_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ps-axu.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ps_axu_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ps-axu.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ps_axu_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ps-axu.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ps_axu_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ps-axu.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ps_axu_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ps-axu-user-space.json'), 'r', encoding='utf-8') as f:
        generic_ps_axu_user_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ps-ef-user-space.json'), 'r', encoding='utf-8') as f:
        generic_ps_ef_user_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ps-eo-user-pid-comm.json'), 'r', encoding='utf-8') as f:
        generic_ps_eo_user_pid_comm_json = json.loads(f.read())


    def test_ps_line_separators(self):
        """
        Test 'ps' with line-break characters other than LF in a command line
        """
        data = 'UID         PID   PPID  C STIME TTY          TIME CMD\nroot          1      0  0 Oct25 ?        00:00:03 echo a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\nroot          2      0  0 Oct25 ?        00:00:00 [kthreadd]\n'
        result = jc.parsers.ps.parse(data, quiet=True)
        self.assertEqual(result[0]['cmd'], 'echo a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['pid'], 2)

    def test_ps_nodata(self):
        """
        Test 'ps' with no data
        """
        self.assertEqual(jc.parsers.ps.parse('', quiet=True), [])

    def test_ps_ef_centos_7_7(self):
        """
        Test 'ps -ef' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ps.parse(self.centos_7_7_ps_ef, quiet=True), self.centos_7_7_ps_ef_json)

    def test_ps_ef_ubuntu_18_4(self):
        """
        Test 'ps -ef' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ps.parse(self.ubuntu_18_4_ps_ef, quiet=True), self.ubuntu_18_4_ps_ef_json)

    def test_ps_ef_osx_10_11_6(self):
        """
        Test 'ps -ef' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ps.parse(self.osx_10_11_6_ps_ef, quiet=True), self.osx_10_11_6_ps_ef_json)

    def test_ps_ef_osx_10_14_6(self):
        """
        Test 'ps -ef' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ps.parse(self.osx_10_14_6_ps_ef, quiet=True), self.osx_10_14_6_ps_ef_json)

    def test_ps_axu_centos_7_7(self):
        """
        Test 'ps axu' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ps.parse(self.centos_7_7_ps_axu, quiet=True), self.centos_7_7_ps_axu_json)

    def test_ps_axu_ubuntu_18_4(self):
        """
        Test 'ps axu' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ps.parse(self.ubuntu_18_4_ps_axu, quiet=True), self.ubuntu_18_4_ps_axu_json)

    def test_ps_axu_osx_10_11_6(self):
        """
        Test 'ps axu' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ps.parse(self.osx_10_11_6_ps_axu, quiet=True), self.osx_10_11_6_ps_axu_json)

    def test_ps_axu_osx_10_14_6(self):
        """
        Test 'ps axu' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ps.parse(self.osx_10_14_6_ps_axu, quiet=True), self.osx_10_14_6_ps_axu_json)

    def test_ps_axu_user_space(self):
        """
        Test 'ps axu' (procps-ng 4.0.2) with user names that contain spaces
        """
        self.assertEqual(jc.parsers.ps.parse(self.generic_ps_axu_user_space, quiet=True), self.generic_ps_axu_user_space_json)

    def test_ps_ef_user_space(self):
        """
        Test 'ps -ef' (procps-ng 4.0.2) with user names that contain spaces
        """
        self.assertEqual(jc.parsers.ps.parse(self.generic_ps_ef_user_space, quiet=True), self.generic_ps_ef_user_space_json)

    def test_ps_eo_user_pid_comm(self):
        """
        Test 'ps -eo user,pid,comm' (procps-ng 4.0.2) with user names that contain spaces
        """
        self.assertEqual(jc.parsers.ps.parse(self.generic_ps_eo_user_pid_comm, quiet=True), self.generic_ps_eo_user_pid_comm_json)

    def test_ps_eo_name_not_last(self):
        """
        Test 'ps -eo' (procps-ng 4.0.4) with process names that contain spaces in a column that is not the last one
        """
        for name in ('ps-eo-pid-comm-pcpu-pmem', 'ps-eo-comm-pid', 'ps-eo-pid-comm-ppid-user'):
            with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name + '.out'), 'r', encoding='utf-8') as f:
                data = f.read()
            with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name + '.json'), 'r', encoding='utf-8') as f:
                expected = json.loads(f.read())
            result = jc.parsers.ps.parse(data, quiet=True)
            self.assertEqual(result, expected)
            self.assertEqual([r['command'] for r in result[2:7]],
                             ['Web Content', 'Isolated Web Co', 'tmux: server', 'job 7 of 12', 'plainname'])
            self.assertEqual([r['pid'] for r in result[2:7]], [4, 5, 6, 7, 8])

    def test_ps_name_not_last_values(self):
        """
        Test that the columns after a process name with spaces keep their values
        """
        data = (
            '    PID COMMAND         %CPU %MEM\n'
            '      4 Web Content      1.5  0.1\n'
            '      7 job 7 of 12      2.5  0.3\n'
            '      8 plainname        1.0  0.2\n'
        )
        self.assertEqual(jc.parsers.ps.parse(data, quiet=True), [
            {'pid': 4, 'command': 'Web Content', 'cpu_percent': 1.5, 'mem_percent': 0.1},
            {'pid': 7, 'command': 'job 7 of 12', 'cpu_percent': 2.5, 'mem_percent': 0.3},
            {'pid': 8, 'command': 'plainname', 'cpu_percent': 1.0, 'mem_percent': 0.2}
        ])

        data = (
            'USER         PID CMD                         TT\n'
            'jane doe       6 sleep 600 --name a b        ?\n'
        )
        self.assertEqual(jc.parsers.ps.parse(data, quiet=True), [
            {'user': 'jane doe', 'pid': 6, 'cmd': 'sleep 600 --name a b', 'tt': '?'}
        ])

    def test_ps_name_not_last_kept(self):
        """
        Test that rows are split as before when a command line or a start time follows the process name
        """
        data = (
            '    PID COMMAND         %CPU COMMAND\n'
            '      4 Web Content      1.4 python3 /tmp/n.py Web Content\n'
        )
        self.assertEqual(jc.parsers.ps.parse(data, raw=True, quiet=True),
                         [{'pid': '4', 'command': '1.4 python3 /tmp/n.py Web Content', '%cpu': 'Content'}])

        data = (
            '    PID COMMAND                          STARTED\n'
            '      4 Web Content     Tue Dec 29 05:59:24 2026\n'
        )
        self.assertEqual(jc.parsers.ps.parse(data, raw=True, quiet=True),
                         [{'pid': '4', 'command': 'Web', 'started': 'Content     Tue Dec 29 05:59:24 2026'}])

    def test_ps_user_space_pid_past_header(self):
        """
        Test 'ps -ef' with a user name that contains a space and a pid wider than the PID header
        """
        data = (
            'UID          PID    PPID  C STIME TTY          TIME CMD\n'
            'jane doe  1234567       1  0 00:22 ?        00:00:00 sleep 600\n'
        )
        result = jc.parsers.ps.parse(data, quiet=True)
        self.assertEqual(result[0]['uid'], 'jane doe')
        self.assertEqual(result[0]['pid'], 1234567)
        self.assertEqual(result[0]['ppid'], 1)
        self.assertEqual(result[0]['cmd'], 'sleep 600')

    def test_ps_not_aligned(self):
        """
        Test 'ps -ef' rows and tables that are not aligned: they are split at whitespace
        """
        ef = (
            'UID          PID    PPID  C STIME TTY          TIME CMD\n'
            'averyverylongname 579     566  0 00:22 ?        00:00:00 sleep 600\n'
            'user12345678 579     566  0 00:22 ?        00:00:00 sleep 600\n'
        )
        self.assertEqual(
            [(x['uid'], x['pid'], x['ppid'], x['cmd']) for x in jc.parsers.ps.parse(ef, quiet=True)],
            [('averyverylongname', 579, 566, 'sleep 600'), ('user12345678', 579, 566, 'sleep 600')]
        )

        squeezed = (
            'UID PID PPID C STIME TTY TIME CMD\n'
            'app 7 1 0 00:22 ? 00:00:00 sleep 600\n'
            'a 12 345 0 00:22 ? 00:00:00 sleep 600\n'
        )
        self.assertEqual(
            [(x['uid'], x['pid'], x['ppid'], x['cmd']) for x in jc.parsers.ps.parse(squeezed, quiet=True)],
            [('app', 7, 1, 'sleep 600'), ('a', 12, 345, 'sleep 600')]
        )

    def test_ps_lstart(self):
        """
        Test 'ps -o lstart': the full start time contains spaces
        """
        linux = (
            '    PID                  STARTED     ELAPSED CMD\n'
            '      1 Thu Dec 24 20:36:57 2026    14:11:56 /sbin/init splash\n'
            '    402 Fri Jan  1 00:00:05 2027       00:09 [kworker/0:0H]\n'
        )
        self.assertEqual(
            jc.parsers.ps.parse(linux, quiet=True),
            [
                {'pid': 1, 'started': 'Thu Dec 24 20:36:57 2026', 'elapsed': '14:11:56', 'cmd': '/sbin/init splash'},
                {'pid': 402, 'started': 'Fri Jan  1 00:00:05 2027', 'elapsed': '00:09', 'cmd': '[kworker/0:0H]'}
            ]
        )

        darwin = (
            'STARTED                        PID USER\n'
            'Thu Dec 24 20:36:57 2026         1 root            \n'
        )
        self.assertEqual(
            jc.parsers.ps.parse(darwin, quiet=True),
            [{'started': 'Thu Dec 24 20:36:57 2026', 'pid': 1, 'user': 'root'}]
        )

        last_column = (
            '  PID STARTED\n'
            '    1 Thu Dec 24 20:36:57 2026    \n'
        )
        self.assertEqual(
            jc.parsers.ps.parse(last_column, quiet=True),
            [{'pid': 1, 'started': 'Thu Dec 24 20:36:57 2026'}]
        )

    def test_ps_lstart_user_space(self):
        """
        Test 'ps -o user,pid,lstart,cmd' with a user name that contains a space
        """
        data = (
            'USER         PID                  STARTED CMD\n'
            'root           1 Thu Dec 24 20:36:57 2026 /sbin/init splash\n'
            'jane doe     186 24 Dec 20:37:11 2026 is not a start time\n'
            'jane doe     187 Thu 24 Dec 20:37:11 2026 sleep 600\n'
        )
        result = jc.parsers.ps.parse(data, quiet=True)
        self.assertEqual(
            [(x['user'], x['pid'], x['started'], x['cmd']) for x in result],
            [
                ('root', 1, 'Thu Dec 24 20:36:57 2026', '/sbin/init splash'),
                ('jane doe', 186, '24', 'Dec 20:37:11 2026 is not a start time'),
                ('jane doe', 187, 'Thu 24 Dec 20:37:11 2026', 'sleep 600')
            ]
        )

    def test_ps_start_date(self):
        """
        Test 'ps -o start' on Linux: the start time is a date with a space for
        processes that are older than a day
        """
        data = (
            'USER         PID  STARTED CMD\n'
            'root           1   Dec 04 /usr/lib/systemd/systemd --system\n'
            'jane         402 11:01:51 sleep 600\n'
            'jane doe     403   Dec 24 12 monkeys\n'
        )
        self.assertEqual(
            jc.parsers.ps.parse(data, quiet=True),
            [
                {'user': 'root', 'pid': 1, 'started': 'Dec 04', 'cmd': '/usr/lib/systemd/systemd --system'},
                {'user': 'jane', 'pid': 402, 'started': '11:01:51', 'cmd': 'sleep 600'},
                {'user': 'jane doe', 'pid': 403, 'started': 'Dec 24', 'cmd': '12 monkeys'}
            ]
        )

    def test_ps_M_osx_27_3_1(self):
        """
        Test 'ps -M' on macOS: the USER, TT, and COMMAND columns are blank after
        the first thread of a process
        """
        self.assertEqual(jc.parsers.ps.parse(self.osx_27_3_1_ps_M, quiet=True), self.osx_27_3_1_ps_M_json)

    def test_ps_Mj_osx(self):
        """
        Test 'ps -Mj' on macOS: more columns follow the blank COMMAND column
        """
        data = (
            'USER      PID   TT   %CPU STAT PRI     STIME     UTIME COMMAND  PPID  PGID   SESS JOBC      TIME\n'
            'root        1   ??    0.0 S    31T   0:00.00   0:00.00 /sbin/l     0     1      0    0   0:18.02\n'
            '            1         0.4 S    37T   0:00.00   0:00.00             0     1      0    0   0:18.02\n'
        )
        self.assertEqual(
            jc.parsers.ps.parse(data, quiet=True)[1],
            {
                'user': None, 'pid': 1, 'tt': None, 'stat': 'S', 'pri': '37T', 'stime': '0:00.00',
                'utime': '0:00.00', 'command': None, 'ppid': 0, 'pgid': '1', 'sess': '0', 'jobc': '0',
                'time': '0:18.02', 'cpu_percent': 0.4
            }
        )

    def test_ps_apparmor_label(self):
        """
        Test 'ps -eZ' and 'ps -efZ' on Ubuntu: the AppArmor label has a space
        before the mode
        """
        self.assertEqual(jc.parsers.ps.parse(self.ubuntu_26_04_ps_eZ, quiet=True), self.ubuntu_26_04_ps_eZ_json)
        self.assertEqual(jc.parsers.ps.parse(self.ubuntu_26_04_ps_efZ, quiet=True), self.ubuntu_26_04_ps_efZ_json)

    def test_ps_label_without_mode(self):
        """
        Test 'ps -Z' rows with a label that has no mode, a profile name with a
        space, and a mode in the command
        """
        data = (
            'LABEL                               PID TTY          TIME CMD\n'
            'unconfined                            1 ?        00:00:03 grep (enforce) file\n'
            'MongoDB Compass (unconfined)       2301 ?        00:00:09 mongodb-compass\n'
            'system_u:system_r:init_t:s0           7 ?        00:00:03 systemd\n'
        )
        self.assertEqual(
            [(x['label'], x['pid'], x['cmd']) for x in jc.parsers.ps.parse(data, quiet=True)],
            [
                ('unconfined', 1, 'grep (enforce) file'),
                ('MongoDB Compass (unconfined)', 2301, 'mongodb-compass'),
                ('system_u:system_r:init_t:s0', 7, 'systemd')
            ]
        )

    def test_ps_label_after_pid(self):
        """
        Test an AppArmor label between other columns and before a start time
        """
        data = (
            '    PID LABEL                                            STARTED COMMAND         STAT\n'
            '      1 bwrap (enforce)                 Wed Dec 30 07:55:23 2026 bwrap           SNs\n'
        )
        self.assertEqual(jc.parsers.ps.parse(data, quiet=True), [
            {'pid': 1, 'label': 'bwrap (enforce)', 'started': 'Wed Dec 30 07:55:23 2026', 'command': 'bwrap', 'stat': 'SNs'}
        ])

    def test_ps_selinux_label_mode_in_command(self):
        """
        Test 'ps -eo label,pid,args' on Fedora 44: a long SELinux context is
        followed by one space, and a command can contain an AppArmor mode
        """
        data = (
            'LABEL                               PID COMMAND\n'
            'unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023 1602405 foo (enforce) bar 20\n'
        )
        self.assertEqual(jc.parsers.ps.parse(data, quiet=True), [
            {'label': 'unconfined_u:unconfined_r:unconfined_t:s0-s0:c0.c1023', 'pid': 1602405, 'command': 'foo (enforce) bar 20'}
        ])

    def test_ps_lxd_apparmor_label(self):
        """
        Test an AppArmor label of an LXD container, which contains colons
        """
        label = 'lxd-c1_</var/snap/lxd/common/lxd>//&:lxd-c1_<var-snap-lxd-common-lxd>:unconfined (enforce)'
        data = 'LABEL                               PID TTY          TIME CMD\n' + label + ' 2301 ? 00:00:00 init\n'
        self.assertEqual(jc.parsers.ps.parse(data, quiet=True), [
            {'label': label, 'pid': 2301, 'tty': None, 'time': '00:00:00', 'cmd': 'init'}
        ])


if __name__ == '__main__':
    unittest.main()
