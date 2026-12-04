import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc.parsers.pacman

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.

class MyTests(unittest.TestCase):

    def test_pacman_nodata(self):
        """
        Test 'pacman' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_pacman_all_fixtures(self):
        """
        Test 'pacman' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_pacman_wrapped_fields_after_empty_multiline_field(self):
        """
        Test 'pacman' with wrapped fields after a multiline field that is None
        """
        data = (
            'Name            : coolprompt\n'
            'Version         : 1.0-1\n'
            'Required By     : None\n'
            'Optional For    : coolprompt-themes\n'
            '                  coolprompt-extras\n'
            'Backup Files    : None\n'
            '\n'
            'Name            : zstd\n'
            'Version         : 1.5.6-1\n'
            'Description     : Zstandard - Fast real-time\n'
            '                  compression algorithm\n'
            'Optional Deps   : None\n'
            'Depends On      : glibc  gcc-libs\n'
            '                  zlib  xz\n'
            '                  lz4\n'
        )
        expected = [
            {
                'name': 'coolprompt',
                'version': '1.0-1',
                'optional_for': ['coolprompt-themes', 'coolprompt-extras']
            },
            {
                'name': 'zstd',
                'version': '1.5.6-1',
                'description': 'Zstandard - Fast real-time compression algorithm',
                'depends_on': ['glibc', 'gcc-libs', 'zlib', 'xz', 'lz4']
            }
        ]
        self.assertEqual(jc.parsers.pacman.parse(data, quiet=True), expected)

    def test_pacman_two_space_lists(self):
        """
        Test list fields are split on two spaces
        """
        data = (
            'Name            : foo\n'
            'Version         : 1.0\n'
            'Depends On      : glibc bash  zlib\n'
            'Provides        : None\n'
            'Required By     : a  b\n'
            '                  c d\n'
        )
        result = jc.parsers.pacman.parse(data, quiet=True)
        self.assertEqual(result[0]['depends_on'], ['glibc bash', 'zlib'])
        self.assertEqual(result[0]['provides'], [])
        self.assertEqual(result[0]['required_by'], ['a', 'b', 'c d'])

    def test_pacman_many_wrapped_lines(self):
        """
        Test a field wrapped over many lines
        """
        data = 'Name            : foo\nLicenses        : \U0001F600  x\n' + '                  \U0001F600  y\n' * 40000
        result = jc.parsers.pacman.parse(data, quiet=True)
        self.assertEqual(len(result[0]['licenses']), 80002)
        self.assertEqual(result[0]['licenses'][:3], ['\U0001F600', 'x', '\U0001F600'])


if __name__ == '__main__':
    unittest.main()
