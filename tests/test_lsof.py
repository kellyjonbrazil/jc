import os
import json
import unittest
import jc.parsers.lsof
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsof.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsof = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsof.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsof = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsof-sudo.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsof_sudo = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsof-sudo.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsof_sudo = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--long-name.out'), 'r', encoding='utf-8') as f:
        generic_lsof_long_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-blank.out'), 'r', encoding='utf-8') as f:
        generic_lsof_user_blank = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-blank-R-g.out'), 'r', encoding='utf-8') as f:
        generic_lsof_user_blank_r_g = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-blank-K.out'), 'r', encoding='utf-8') as f:
        generic_lsof_user_blank_k = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-names.out'), 'r', encoding='utf-8') as f:
        generic_lsof_user_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-names-R-g.out'), 'r', encoding='utf-8') as f:
        generic_lsof_user_names_r_g = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-names-K.out'), 'r', encoding='utf-8') as f:
        generic_lsof_user_names_k = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsof.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsof_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsof.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsof_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsof-sudo.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsof_sudo_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsof-sudo.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsof_sudo_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--long-name.json'), 'r', encoding='utf-8') as f:
        generic_lsof_long_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-blank.json'), 'r', encoding='utf-8') as f:
        generic_lsof_user_blank_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-blank-R-g.json'), 'r', encoding='utf-8') as f:
        generic_lsof_user_blank_r_g_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-blank-K.json'), 'r', encoding='utf-8') as f:
        generic_lsof_user_blank_k_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-names.json'), 'r', encoding='utf-8') as f:
        generic_lsof_user_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-names-R-g.json'), 'r', encoding='utf-8') as f:
        generic_lsof_user_names_r_g_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsof--user-names-K.json'), 'r', encoding='utf-8') as f:
        generic_lsof_user_names_k_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/lsof-nP-i.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_lsof_np_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/lsof-nP-i.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_lsof_np_i_json = json.loads(f.read())

    def test_lsof_line_separators(self):
        """
        Test 'lsof' with line-break characters other than LF in a file name
        """
        data = 'COMMAND    PID  TID    USER   FD      TYPE DEVICE  SIZE/OFF     NODE NAME\nsystemd      1         root  cwd       DIR  253,0       224       64 /tmp/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\nsystemd      1         root  rtd       DIR  253,0       224       64 /\n'
        result = jc.parsers.lsof.parse(data, quiet=True)
        self.assertEqual(result[0]['name'], '/tmp/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['fd'], 'rtd')

    def test_lsof_nodata(self):
        """
        Test 'lsof' with no data
        """
        self.assertEqual(jc.parsers.lsof.parse('', quiet=True), [])

    def test_lsof_centos_7_7(self):
        """
        Test 'lsof' on Centos 7.7
        """
        self.assertEqual(jc.parsers.lsof.parse(self.centos_7_7_lsof, quiet=True), self.centos_7_7_lsof_json)

    def test_lsof_ubuntu_18_4(self):
        """
        Test 'lsof' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.lsof.parse(self.ubuntu_18_4_lsof, quiet=True), self.ubuntu_18_4_lsof_json)

    def test_lsof_sudo_centos_7_7(self):
        """
        Test 'sudo lsof' on Centos 7.7
        """
        self.assertEqual(jc.parsers.lsof.parse(self.centos_7_7_lsof_sudo, quiet=True), self.centos_7_7_lsof_sudo_json)

    def test_lsof_sudo_ubuntu_18_4(self):
        """
        Test 'sudo lsof' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.lsof.parse(self.ubuntu_18_4_lsof_sudo, quiet=True), self.ubuntu_18_4_lsof_sudo_json)

    def test_lsof_long_name(self):
        """
        Test 'lsof' with one very long NAME value and many ordinary rows
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_long_name, quiet=True), self.generic_lsof_long_name_json)

    def test_lsof_user_blank(self):
        """
        Test 'lsof -nP -i' with a user name that has a blank on Debian 12 (lsof 4.95.0)
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_user_blank, quiet=True), self.generic_lsof_user_blank_json)

    def test_lsof_user_blank_r_g(self):
        """
        Test 'lsof -nP -i -R -g' with a user name that has a blank on Debian 12 (lsof 4.95.0)
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_user_blank_r_g, quiet=True), self.generic_lsof_user_blank_r_g_json)

    def test_lsof_user_blank_k(self):
        """
        Test 'lsof -nP -i -K' with a user name that has a blank and a task on Debian 12 (lsof 4.95.0)
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_user_blank_k, quiet=True), self.generic_lsof_user_blank_k_json)

    def test_lsof_user_names(self):
        """
        Test 'lsof -nP -i' with non-ASCII user names on Debian 12 (lsof 4.95.0)
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_user_names, quiet=True), self.generic_lsof_user_names_json)

    def test_lsof_user_names_r_g(self):
        """
        Test 'lsof -nP -i -R -g' with non-ASCII user names on Debian 12 (lsof 4.95.0)
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_user_names_r_g, quiet=True), self.generic_lsof_user_names_r_g_json)

    def test_lsof_user_names_k(self):
        """
        Test 'lsof -nP -i -K' with non-ASCII user names and tasks on Debian 12 (lsof 4.95.0)
        """
        self.assertEqual(jc.parsers.lsof.parse(self.generic_lsof_user_names_k, quiet=True), self.generic_lsof_user_names_k_json)

    def test_lsof_user_blank_columns(self):
        """
        Test 'lsof' with a user name that has a blank after each column lsof can print before USER
        """
        data = (
            'COMMAND  PID  TID TASKCMD         USER   FD   TYPE NAME\n'
            'python3 3074                mary jones    3u  IPv4 *:5306\n'
            'python3 3074 3077 worker    mary jones  rtd    DIR /\n'
        )
        result = jc.parsers.lsof.parse(data, quiet=True)
        self.assertEqual([(r['pid'], r['tid'], r['taskcmd'], r['user'], r['fd']) for r in result],
                         [(3074, None, None, 'mary jones', '3u'), (3074, 3077, 'worker', 'mary jones', 'rtd')])

        data = (
            'COMMAND  PID PPID PGID       USER   FD   TYPE NAME\n'
            'python3 3074    1 3074 mary jones    3u  IPv4 *:5306\n'
        )
        result = jc.parsers.lsof.parse(data, raw=True, quiet=True)
        self.assertEqual((result[0]['pid'], result[0]['ppid'], result[0]['pgid'], result[0]['user'], result[0]['fd']),
                         ('3074', '1', '3074', 'mary jones', '3u'))

    def test_lsof_ppid_pgid_integers(self):
        """
        Test 'lsof -R -g' ppid and pgid are integers in processed output
        """
        data = (
            'COMMAND  PID PPID PGID USER   FD   TYPE NAME\n'
            'python3 3074    1 3074  kim    3u  IPv4 *:5306\n'
        )
        result = jc.parsers.lsof.parse(data, quiet=True)
        self.assertEqual((result[0]['pid'], result[0]['ppid'], result[0]['pgid']), (3074, 1, 3074))

    def test_lsof_user_multibyte(self):
        """
        Test 'lsof' with user names lsof pads by their UTF-8 length
        """
        data = (
            'COMMAND  PID                 USER   FD   TYPE NAME\n'
            'python3 3074      \u0430\u043b\u0435\u043a\u0441\u0435\u0439\u0032    3u  IPv4 *:5302\n'
            'python3 3076         \u5c71\u7530\u592a\u90ce    3u  IPv4 *:5304\n'
        )
        result = jc.parsers.lsof.parse(data, quiet=True)
        self.assertEqual([(r['pid'], r['user'], r['fd'], r['type'], r['name']) for r in result],
                         [(3074, '\u0430\u043b\u0435\u043a\u0441\u0435\u0439\u0032', '3u', 'IPv4', '*:5302'),
                          (3076, '\u5c71\u7530\u592a\u90ce', '3u', 'IPv4', '*:5304')])

    def test_lsof_without_header(self):
        """
        Test the 'lsof' output of BusyBox, which has no header row. Should raise ParseError
        """
        data = '1\t/bin/busybox\t0\t/dev/null\n1\t/bin/busybox\t1\tpipe:[12345]\n'
        self.assertRaises(ParseError, jc.parsers.lsof.parse, data, quiet=True)

    def test_lsof_np_i_osx_26_7_3(self):
        """
        Test 'lsof -nP -i' on macOS 26.7.3, where the NODE column holds the protocol
        """
        result = jc.parsers.lsof.parse(self.osx_26_7_3_lsof_np_i, quiet=True)
        self.assertEqual(result, self.osx_26_7_3_lsof_np_i_json)
        self.assertEqual([(r['node'], r['protocol']) for r in result],
                         [(None, 'TCP'), (None, 'TCP'), (None, 'TCP'), (None, 'UDP'), (None, 'UDP'), (None, 'TCP')])

        raw = jc.parsers.lsof.parse(self.osx_26_7_3_lsof_np_i, raw=True, quiet=True)
        self.assertEqual([r['node'] for r in raw], ['TCP', 'TCP', 'TCP', 'UDP', 'UDP', 'TCP'])
        self.assertTrue(all('protocol' not in r for r in raw))

    def test_lsof_protocol_linux(self):
        """
        Test that 'sudo lsof' on Centos 7.7 has the protocol of the network files and null for the other files
        """
        result = jc.parsers.lsof.parse(self.centos_7_7_lsof_sudo, quiet=True)
        self.assertTrue(all('protocol' in r for r in result))
        self.assertEqual(sorted(set(r['protocol'] for r in result if r['protocol'])), ['ALL', 'TCP', 'UDP'])
        self.assertTrue(all(r['node'] is None for r in result if r['protocol']))
        self.assertTrue(all(r['protocol'] is None for r in result if r['node'] is not None))
        self.assertEqual(set(r['type'] for r in result if r['protocol'] in ('TCP', 'UDP')), {'IPv4', 'IPv6'})

    def test_lsof_protocol_with_digits(self):
        """
        Test that a protocol name with a digit in it is not read as a node number
        """
        data = (
            'COMMAND     PID    USER   FD   TYPE             DEVICE SIZE/OFF   NODE NAME\n'
            'configd     544    root   12u  IPv6 0x1c2d3e4f5a6b7c07      0t0 ICMPV6 *:*\n'
            'configd     544    root  cwd    DIR               1,16      640      2 /\n'
        )
        result = jc.parsers.lsof.parse(data, quiet=True)
        self.assertEqual([(r['node'], r['protocol']) for r in result], [(None, 'ICMPV6'), (2, None)])


if __name__ == '__main__':
    unittest.main()
