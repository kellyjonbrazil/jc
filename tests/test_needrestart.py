import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.

class MyTests(unittest.TestCase):

    def test_needsrestart_nodata(self):
        """
        Test 'needsrestart' with no data
        """
        test_utils.run_no_data(self, __file__, {})

    def test_needsrestart_all_fixtures(self):
        """
        Test 'needsrestart' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_needsrestart_multiple_containers(self):
        """
        Test 'needsrestart' with more than one NEEDRESTART-CONT line
        """
        data = (
            'NEEDRESTART-VER: 3.6\n'
            'NEEDRESTART-CONT: LXC db1\n'
            'NEEDRESTART-SVC: exim4.service\n'
            'NEEDRESTART-CONT: LXC web1\n'
        )
        expected = {
            'version': '3.6',
            'container': 'LXC web1',
            'container_list': ['LXC db1', 'LXC web1'],
            'service': ['exim4.service']
        }
        expected_raw = {
            'needrestart_ver': '3.6',
            'needrestart_cont': 'LXC web1',
            'needrestart_cont_list': ['LXC db1', 'LXC web1'],
            'needrestart_svc': ['exim4.service']
        }
        self.assertEqual(jc.parse('needrestart', data, quiet=True), expected)
        self.assertEqual(jc.parse('needrestart', data, raw=True, quiet=True), expected_raw)


if __name__ == '__main__':
    unittest.main()
