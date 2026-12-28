import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc
from jc.exceptions import ParseError

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.

class MyTests(unittest.TestCase):

    def test_sevenzip_nodata(self):
        """
        Test 'sevenzip' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_sevenzip_all_fixtures(self):
        """
        Test 'sevenzip' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_sevenzip_normal_listing_raises(self):
        """
        Test 'sevenzip' with the normal file table from a listing without -slt
        """
        fixture = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            'fixtures',
            'generic',
            'sevenzip-no-slt.out'
        )

        with open(fixture) as in_file:
            data = in_file.read()

        with self.assertRaises(ParseError):
            jc.parse('sevenzip', data, quiet=True)

    def test_sevenzip_no_banner_raises(self):
        """
        Test 'sevenzip' with the output of the -ba switch, which leaves out the archive properties
        """
        data = 'Path = one.txt\nFolder = -\nSize = 12\nPacked Size = 12\n\n'
        with self.assertRaises(ParseError):
            jc.parse('sevenzip', data, quiet=True)


if __name__ == '__main__':
    unittest.main()
