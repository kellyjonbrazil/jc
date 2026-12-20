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

    def test_apt_get_sqq_nodata(self):
        """
        Test 'apt-get -sqq' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_apt_get_sqq_all_fixtures(self):
        """
        Test 'apt-get -sqq' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_apt_get_sqq_origins(self):
        """
        Test 'apt-get -sqq' with three origins and a comma inside a version
        """
        data = (
            'Inst openssl [3.0.11-1~deb12u2] (3.0.15-1~deb12u1 Debian:12.8/stable, Debian-Security:12/stable-security, Acme:1/stable [amd64])\n'
            'Inst acme-tool [1.0] (2.0,3 Acme:12/stable-updates [amd64])\n'
        )
        expected = [
            {
                'operation': 'unpack',
                'package': 'openssl',
                'broken': '3.0.11-1~deb12u2',
                'proposed_pkg_ver': '3.0.15-1~deb12u1 Debian:12.8/stable',
                'existing_pkg_ver': 'Debian-Security:12/stable-security',
                'origins': ['Debian:12.8/stable', 'Debian-Security:12/stable-security', 'Acme:1/stable'],
                'architecture': 'amd64'
            },
            {
                'operation': 'unpack',
                'package': 'acme-tool',
                'broken': '1.0',
                'proposed_pkg_ver': '2.0,3 Acme:12/stable-updates',
                'existing_pkg_ver': None,
                'origins': ['Acme:12/stable-updates'],
                'architecture': 'amd64'
            }
        ]
        self.assertEqual(jc.parse('apt_get_sqq', data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
