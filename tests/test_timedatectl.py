import os
import unittest
import json
import jc.parsers.timedatectl

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/timedatectl.out'), 'r', encoding='utf-8') as f:
        centos_7_7_timedatectl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/timedatectl.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_timedatectl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/timedatectl-rtc-local.out'), 'r', encoding='utf-8') as f:
        timedatectl_rtc_local = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/timedatectl-timesync-status.out'), 'r', encoding='utf-8') as f:
        timedatectl_timesync_status = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/timedatectl.json'), 'r', encoding='utf-8') as f:
        centos_7_7_timedatectl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/timedatectl.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_timedatectl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/timedatectl-rtc-local.json'), 'r', encoding='utf-8') as f:
        timedatectl_rtc_local_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/timedatectl-timesync-status.json'), 'r', encoding='utf-8') as f:
        timedatectl_timesync_status_json = json.loads(f.read())


    def test_timedatectl_nodata(self):
        """
        Test 'timedatectl' with no data
        """
        self.assertEqual(jc.parsers.timedatectl.parse('', quiet=True), {})

    def test_timedatectl_centos_7_7(self):
        """
        Test 'timedatectl' on Centos 7.7
        """
        self.assertEqual(jc.parsers.timedatectl.parse(self.centos_7_7_timedatectl, quiet=True), self.centos_7_7_timedatectl_json)

    def test_timedatectl_ubuntu_18_4(self):
        """
        Test 'timedatectl' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.timedatectl.parse(self.ubuntu_18_4_timedatectl, quiet=True), self.ubuntu_18_4_timedatectl_json)

    def test_timedatectl_rtc_local(self):
        """
        Test 'timedatectl' with RTC set to local
        """
        self.assertEqual(jc.parsers.timedatectl.parse(self.timedatectl_rtc_local, quiet=True), self.timedatectl_rtc_local_json)

    def test_timedatectl_timesync_status(self):
        """
        Test 'timedatectl timesync-status'
        """
        self.assertEqual(jc.parsers.timedatectl.parse(self.timedatectl_timesync_status, quiet=True), self.timedatectl_timesync_status_json)

    def test_timedatectl_timesync_status_units(self):
        """
        Test 'timedatectl timesync-status' with values in seconds and microseconds
        """
        data = (
            '       Offset: +2.345678s\n'
            '        Delay: 65.884ms\n'
            '       Jitter: 523us\n'
        )
        result = jc.parsers.timedatectl.parse(data, quiet=True)
        self.assertEqual((result['offset'], result['offset_unit']), (2.345678, 's'))
        self.assertEqual((result['delay'], result['delay_unit']), (65.884, 'ms'))
        self.assertEqual((result['jitter'], result['jitter_unit']), (523.0, 'us'))

    def test_timedatectl_timesync_status_long_offset(self):
        """
        Test 'timedatectl timesync-status' with values of one minute or more, which have several units, and a value of 0, which has none
        """
        data = (
            '       Offset: -1h 2min 3.500000s\n'
            '        Delay: 1min 500ms\n'
            '       Jitter: 0\n'
        )
        result = jc.parsers.timedatectl.parse(data, quiet=True)
        self.assertEqual((result['offset'], result['offset_unit']), (-3723.5, 's'))
        self.assertEqual((result['delay'], result['delay_unit']), (60.5, 's'))
        self.assertEqual((result['jitter'], result['jitter_unit']), (0.0, None))


if __name__ == '__main__':
    unittest.main()
