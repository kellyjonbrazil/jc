import os
import json
import unittest
import jc.parsers.finger
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/finger.out'), 'r', encoding='utf-8') as f:
        centos_7_7_finger = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/finger.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_finger = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/finger.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_finger = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/finger.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_finger = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/finger.json'), 'r', encoding='utf-8') as f:
        centos_7_7_finger_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/finger.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_finger_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/finger.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_finger_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/finger.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_finger_json = json.loads(f.read())


    def test_finger_nodata(self):
        """
        Test plain 'finger' with no data
        """
        self.assertEqual(jc.parsers.finger.parse('', quiet=True), [])

    def test_finger_long_format(self):
        """
        Test 'finger -m root' on macOS 26.5.2, which prints the long format
        """
        data = (
            'Login: root           \t\t\tName: System Administrator\n'
            'Directory: /var/root                \tShell: /bin/sh\n'
            'Last login Thu Jan  1 10:00 (UTC) on ttys001\n'
            'No Mail.\n'
            'No Plan.\n'
        )
        with self.assertRaisesRegex(ParseError, 'finger -s'):
            jc.parsers.finger.parse(data, quiet=True)

    def test_finger_no_logins(self):
        """
        Test 'finger' when nobody is logged in
        """
        self.assertEqual(jc.parsers.finger.parse('No one logged on.\n', quiet=True), [])

    def test_finger_centos_7_7(self):
        """
        Test plain 'finger' on Centos 7.7
        """
        self.assertEqual(jc.parsers.finger.parse(self.centos_7_7_finger, quiet=True), self.centos_7_7_finger_json)

    def test_finger_ubuntu_18_4(self):
        """
        Test plain 'finger' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.finger.parse(self.ubuntu_18_4_finger, quiet=True), self.ubuntu_18_4_finger_json)

    def test_finger_osx_10_14_6(self):
        """
        Test plain 'finger' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.finger.parse(self.osx_10_14_6_finger, quiet=True), self.osx_10_14_6_finger_json)

    def test_finger_osx_26_7_3(self):
        """
        Test plain 'finger' on macOS 26.7.3 (logins of the last six days are printed with the weekday)
        """
        self.assertEqual(jc.parsers.finger.parse(self.osx_26_7_3_finger, quiet=True), self.osx_26_7_3_finger_json)

    def test_finger_office_text_not_login_time(self):
        """
        Test date-like office text is not taken for the login time
        """
        data = (
            'Login    Name                 TTY  Idle  Login  Time   Office  Phone\n'
            'kbrazil  kbrazil              s00     8  Tue    09:04 Jan 1   2020 x41\n'
            'kbrazil  kbrazil              s01     8  Mar 22 07:34 Jan 1   2020 x41\n'
            'kbrazil  kbrazil              s02        No logins    Jan 1 2020 (192.168.1.22)\n'
        )
        result = jc.parsers.finger.parse(data, quiet=True)
        self.assertEqual(result[0]['login_time'], 'Tue 09:04')
        self.assertEqual(result[0]['details'], 'Jan 1   2020 x41')
        self.assertEqual(result[1]['login_time'], 'Mar 22 07:34')
        self.assertEqual(result[1]['details'], 'Jan 1   2020 x41')
        self.assertNotIn('login_time', result[2])


if __name__ == '__main__':
    unittest.main()
