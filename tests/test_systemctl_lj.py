import os
import json
import unittest
import jc.parsers.systemctl_lj

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl-lj.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_lj = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl-lj.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_lj_json = json.loads(f.read())


    def test_systemctl_lj_nodata(self):
        """
        Test 'systemctl -a list-jobs' with no data
        """
        self.assertEqual(jc.parsers.systemctl_lj.parse('', quiet=True), [])

    def test_systemctl_lj_ubuntu_18_4(self):
        """
        Test 'systemctl -a list-jobs' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.systemctl_lj.parse(self.ubuntu_18_4_systemctl_lj, quiet=True), self.ubuntu_18_4_systemctl_lj_json)

    def test_systemctl_lj_non_ascii(self):
        """
        Test 'systemctl list-jobs' with non-ASCII characters in a unit name
        """
        data = (
            'JOB UNIT           TYPE  STATE\n'
            '  1 caf\u00e9.service start running\n'
            '\n'
            '1 jobs listed.\n'
        )
        expected = [{'job': 1, 'unit': 'caf\u00e9.service', 'type': 'start', 'state': 'running'}]
        self.assertEqual(jc.parsers.systemctl_lj.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
