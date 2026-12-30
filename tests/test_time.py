import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.time

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time2.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time-p.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time_p = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time-verbose.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time_verbose = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time-l.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_l = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time-p.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_p = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time-lp.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_lp = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/time-l.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_time_l = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/time-lp.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_time_lp = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time2.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time-p.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time_p_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/time-verbose.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_time_verbose_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time-l.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_l_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time-p.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_p_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/time-lp.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_time_lp_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/time-l.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_time_l_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/time-lp.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_time_lp_json = json.loads(f.read())


    def test_time_nodata(self):
        """
        Test plain 'time' with no data
        """
        self.assertEqual(jc.parsers.time.parse('', quiet=True), {})

    def test_time_ubuntu_18_4(self):
        """
        Test plain 'time' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.time.parse(self.ubuntu_18_4_time, quiet=True), self.ubuntu_18_4_time_json)

    def test_time2_ubuntu_18_4(self):
        """
        Test plain 'time' on Ubuntu 18.4 with ? in CPU%
        """
        self.assertEqual(jc.parsers.time.parse(self.ubuntu_18_4_time2, quiet=True), self.ubuntu_18_4_time2_json)

    def test_time_p_ubuntu_18_4(self):
        """
        Test 'time -p' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.time.parse(self.ubuntu_18_4_time_p, quiet=True), self.ubuntu_18_4_time_p_json)

    def test_time_verbose_ubuntu_18_4(self):
        """
        Test 'time --verbose' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.time.parse(self.ubuntu_18_4_time_verbose, quiet=True), self.ubuntu_18_4_time_verbose_json)

    def test_time_osx_10_14_6(self):
        """
        Test plain 'time' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.time.parse(self.osx_10_14_6_time, quiet=True), self.osx_10_14_6_time_json)

    def test_time_l_osx_10_14_6(self):
        """
        Test 'time -l' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.time.parse(self.osx_10_14_6_time_l, quiet=True), self.osx_10_14_6_time_l_json)

    def test_time_p_osx_10_14_6(self):
        """
        Test 'time -p' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.time.parse(self.osx_10_14_6_time_p, quiet=True), self.osx_10_14_6_time_p_json)

    def test_time_lp_osx_10_14_6(self):
        """
        Test 'time -lp' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.time.parse(self.osx_10_14_6_time_lp, quiet=True), self.osx_10_14_6_time_lp_json)

    def test_time_no_centiseconds(self):
        """
        Test 'time' output with no centiseconds data
        """
        data = '''        Command being timed: "echo"
        User time (seconds): 5156.20
        System time (seconds): 0.05
        Percent of CPU this job got: 99%
        Elapsed (wall clock) time (h:mm:ss or m:ss): 1:25:56
        Average shared text size (kbytes): 0
        Average unshared data size (kbytes): 0
        Average stack size (kbytes): 0
        Average total size (kbytes): 0
        Maximum resident set size (kbytes): 21760
        Average resident set size (kbytes): 0
        Major (requiring I/O) page faults: 0
        Minor (reclaiming a frame) page faults: 4975
        Voluntary context switches: 1
        Involuntary context switches: 8159
        Swaps: 0
        File system inputs: 0
        File system outputs: 6272
        Socket messages sent: 0
        Socket messages received: 0
        Signals delivered: 0
        Page size (bytes): 4096
        Exit status: 0'''

        expected = {"command_being_timed":"echo","user_time":5156.2,"system_time":0.05,"cpu_percent":99,"elapsed_time":"1:25:56","average_shared_text_size":0,"average_unshared_data_size":0,"average_stack_size":0,"average_total_size":0,"maximum_resident_set_size":21760,"average_resident_set_size":0,"major_pagefaults":0,"minor_pagefaults":4975,"voluntary_context_switches":1,"involuntary_context_switches":8159,"swaps":0,"block_input_operations":0,"block_output_operations":6272,"messages_sent":0,"messages_received":0,"signals_delivered":0,"page_size":4096,"exit_status":0,"elapsed_time_hours":1,"elapsed_time_minutes":25,"elapsed_time_seconds":56,"elapsed_time_centiseconds":0,"elapsed_time_total_seconds":5156.0}
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_l_osx_26_7_3(self):
        """
        Test 'time -l' on OSX 26.7.3, which prints a 'cycles elapsed' line
        """
        self.assertEqual(jc.parsers.time.parse(self.osx_26_7_3_time_l, quiet=True), self.osx_26_7_3_time_l_json)

    def test_time_lp_osx_26_7_3(self):
        """
        Test 'time -lp' on OSX 26.7.3, which prints a 'cycles elapsed' line
        """
        self.assertEqual(jc.parsers.time.parse(self.osx_26_7_3_time_lp, quiet=True), self.osx_26_7_3_time_lp_json)

    def test_time_h_osx_26_7_3(self):
        """
        Test 'time -h' and 'time -hl' on OSX 26.7.3 and 'time -h' on Chimera Linux (FreeBSD time), which print the times with units
        """
        for name in ('osx-26.7.3/time-h', 'osx-26.7.3/time-hl', 'generic/time-chimera-h-minutes'):
            with self.subTest(name):
                path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/' + name)
                with open(path + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(path + '.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())
                self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_h_long_forms(self):
        """
        Test the forms of 'time -h' for hours and days (units that are zero are left out) and for a decimal comma
        """
        data = '\t2h3m4.05s real\t\t1h5.00s user\t\t1d2h3m4.50s sys\n'
        expected = {'real_time': 7384.05, 'user_time': 3605.0, 'system_time': 93784.5}
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

        expected = {'real_time': '2h3m4.05s', 'user_time': '1h5.00s', 'system_time': '1d2h3m4.50s'}
        self.assertEqual(jc.parsers.time.parse(data, raw=True, quiet=True), expected)

        data = '\t1m0,07s real\t\t0,20s user\t\t0,00s sys\n'
        expected = {'real_time': 60.07, 'user_time': 0.2, 'system_time': 0.0}
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_verbose_command_with_elapsed(self):
        """
        Test 'time --verbose' with a command that contains the word 'elapsed'
        """
        data = self.ubuntu_18_4_time_verbose.replace('"echo"', '"./elapsed 2.5"')
        self.assertIn('./elapsed', data)
        expected = dict(self.ubuntu_18_4_time_verbose_json, command_being_timed='./elapsed 2.5')
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_failed_command_debian_12(self):
        """
        Test GNU 'time' output of a command that failed, which starts with a
        line for the exit status or signal
        """
        for name in ('time-exit-status', 'time-verbose-exit-status', 'time-signal', 'time-verbose-signal'):
            with self.subTest(name):
                path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/' + name)
                with open(path + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(path + '.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())
                self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_bash_builtin(self):
        """
        Test the output of the Bash 'time' builtin
        """
        data = '\nreal\t1m2.500s\nuser\t0m0.015s\nsys\t0m0.004s\n'
        expected = {'real_time': 62.5, 'user_time': 0.015, 'system_time': 0.004}
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_ksh_builtin(self):
        """
        Test the output of the 'time' builtin of ksh93u+m and mksh
        """
        expected = {'real_time': 62.0, 'user_time': 0.01, 'system_time': 0.0}
        for data in (
            '\nreal\t1m02.00s\nuser\t0m00.01s\nsys\t0m00.00s\n',
            '    1m02.00s real     0m00.01s user     0m00.00s system\n'
        ):
            with self.subTest(data=data):
                self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_busybox(self):
        """
        Test BusyBox 'time' and 'time -v', which print a space after the minutes
        """
        for name in ('time-busybox', 'time-busybox-verbose'):
            with self.subTest(name):
                path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/' + name)
                with open(path + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(path + '.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())
                self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

    def test_time_busybox_hours(self):
        """
        Test BusyBox 'time', which prints no hundredths from one hour on
        """
        data = 'real\t1h 2m 03s\nuser\t0m 0.52s\nsys\t0m 0.00s\n'
        expected = {'real_time': 3723.0, 'user_time': 0.52, 'system_time': 0.0}
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)

        data = self.ubuntu_18_4_time_verbose.replace('0:00.00', '1h 2m 03s')
        self.assertIn('1h 2m 03s', data)
        result = jc.parsers.time.parse(data, quiet=True)
        self.assertEqual(result['elapsed_time'], '1h 2m 03s')
        self.assertEqual(result['elapsed_time_hours'], 1)
        self.assertEqual(result['elapsed_time_total_seconds'], 3723.0)

    def test_time_zsh_builtin_pipeline(self):
        """
        Test the output of the Zsh 'time' builtin for a pipeline, which has a line for each command. Should raise ParseError
        """
        data = (
            'sleep 1.2  0.00s user 0.00s system 0% cpu 1.202 total\n'
            'cat  0.00s user 0.00s system 0% cpu 1.202 total\n'
        )
        with self.assertRaises(ParseError):
            jc.parsers.time.parse(data, quiet=True)

    def test_time_zsh_builtin(self):
        """
        Test the output of the Zsh 'time' builtin
        """
        data = 'make -j 4  1.23s user 0.10s system 99% cpu 1:02.30 total\n'
        expected = {
            'command_being_timed': 'make -j 4',
            'real_time': 62.3,
            'user_time': 1.23,
            'system_time': 0.1,
            'cpu_percent': 99
        }
        self.assertEqual(jc.parsers.time.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
