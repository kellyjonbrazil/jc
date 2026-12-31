import os
import json
import unittest
import jc.parsers.sysctl

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sysctl-a.out'), 'r', encoding='utf-8') as f:
        centos_7_7_sysctl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/sysctl-a.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_sysctl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/sysctl-a.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_sysctl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/sysctl-a.out'), 'r', encoding='utf-8') as f:
        freebsd12_sysctl = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sysctl-a.json'), 'r', encoding='utf-8') as f:
        centos_7_7_sysctl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/sysctl-a.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_sysctl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/sysctl-a.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_sysctl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/sysctl-a.json'), 'r', encoding='utf-8') as f:
        freebsd12_sysctl_json = json.loads(f.read())


    def test_sysctl_line_separators(self):
        """
        Test 'sysctl' with line-break characters other than LF in a value
        """
        data = 'kernel.hostname = ha\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\nkernel.ostype = Linux\n'
        result = jc.parsers.sysctl.parse(data, quiet=True)
        self.assertEqual(result['kernel.hostname'], 'ha\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result['kernel.ostype'], 'Linux')

    def test_sysctl_nodata(self):
        """
        Test plain 'sysctl' with no data
        """
        self.assertEqual(jc.parsers.sysctl.parse('', quiet=True), {})

    def test_sysctl_centos_7_7(self):
        """
        Test plain 'sysctl' on Centos 7.7
        """
        self.assertEqual(jc.parsers.sysctl.parse(self.centos_7_7_sysctl, quiet=True), self.centos_7_7_sysctl_json)

    def test_sysctl_ubuntu_18_4(self):
        """
        Test plain 'sysctl' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.sysctl.parse(self.ubuntu_18_4_sysctl, quiet=True), self.ubuntu_18_4_sysctl_json)

    def test_sysctl_osx_10_14_6(self):
        """
        Test plain 'sysctl' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.sysctl.parse(self.osx_10_14_6_sysctl, quiet=True), self.osx_10_14_6_sysctl_json)

    def test_sysctl_freebsd12(self):
        """
        Test plain 'sysctl' on FreeBSD12
        """
        self.assertEqual(jc.parsers.sysctl.parse(self.freebsd12_sysctl, quiet=True), self.freebsd12_sysctl_json)

    def test_sysctl_repeated_and_continued_values(self):
        """
        Test 'sysctl' repeated keys and continuation lines
        """
        data = 'a.b = 1\na.b = 2\nc.d = 3\nmore\nnodelim\n'
        self.assertEqual(jc.parsers.sysctl.parse(data, raw=True, quiet=True), {'a.b': '1\n2', 'c.d': '3\nmore\nnodelim'})

    def test_sysctl_continuation_without_key(self):
        """
        Test 'sysctl' continuation line before any key
        """
        with self.assertRaises(IndexError):
            jc.parsers.sysctl.parse('nodelim\na.b = 1\n', quiet=True)

    def test_sysctl_non_finite_values(self):
        """
        Test 'sysctl -a' with values of nan and inf: the text is kept
        """
        data = 'kernel.hostname = nan\nkernel.domainname = inf\nvm.x = 1.5\nvm.y = 12\n'
        expected = {'kernel.hostname': 'nan', 'kernel.domainname': 'inf', 'vm.x': 1.5, 'vm.y': 12}
        self.assertEqual(jc.parsers.sysctl.parse(data, quiet=True), expected)

    def test_sysctl_bsd_equals_in_first_value(self):
        """
        Test 'sysctl' on macOS and BSD with ' = ' in the value of the first line
        """
        boottime = '{ sec = 1700000000, usec = 123456 } Tue Nov 14 14:13:20 2023'
        clockrate = '{ hz = 250, tick = 4000, tickadj = 0, profhz = 250, stathz = 250 }'
        swapusage = 'total = 1024.00M  used = 256.25M  free = 767.75M  (encrypted)'

        for key, value in (
            ('kern.boottime', boottime),
            ('kern.clockrate', clockrate),
            ('vm.swapusage', swapusage)
        ):
            with self.subTest(key=key):
                data = f'{key}: {value}\nkern.maxproc: 4000\n'
                expected = {key: value, 'kern.maxproc': 4000}
                self.assertEqual(jc.parsers.sysctl.parse(data, quiet=True), expected)

    def test_sysctl_linux_colon_in_first_value(self):
        """
        Test 'sysctl' on Linux with ': ' in the value of the first line
        """
        data = 'kernel.core_pattern = |/bin/handler: %p = %e\nkernel.pid_max = 32768\n'
        expected = {'kernel.core_pattern': '|/bin/handler: %p = %e', 'kernel.pid_max': 32768}
        self.assertEqual(jc.parsers.sysctl.parse(data, quiet=True), expected)

    def test_sysctl_e(self):
        """
        Test 'sysctl -e' on macOS and FreeBSD, which prints = without spaces
        """
        data = (
            'kern.boottime={ sec = 1700000000, usec = 123456 } Tue Nov 14 14:13:20 2023\n'
            'kern.ostype=Darwin\n'
            'kern.version=Darwin Kernel Version 23.1.0: Mon Oct  9 21:27:24 PDT 2023; root:xnu-10002.41.9~6/RELEASE_ARM64\n'
            'kern.maxproc=4000\n'
            'kern.bootargs=\n'
        )
        with_colon = '\n'.join(line.replace('=', ': ', 1) for line in data.splitlines()) + '\n'
        expected = {
            'kern.boottime': '{ sec = 1700000000, usec = 123456 } Tue Nov 14 14:13:20 2023',
            'kern.ostype': 'Darwin',
            'kern.version': 'Darwin Kernel Version 23.1.0: Mon Oct  9 21:27:24 PDT 2023; root:xnu-10002.41.9~6/RELEASE_ARM64',
            'kern.maxproc': 4000,
            'kern.bootargs': ''
        }
        self.assertEqual(jc.parsers.sysctl.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.sysctl.parse(with_colon, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
