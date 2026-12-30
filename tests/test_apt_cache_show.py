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

    def test_apt_cache_show_nodata(self):
        """
        Test 'apt_cache_show' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_apt_cache_show_all_fixtures(self):
        """
        Test 'apt_cache_show' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_apt_cache_show_continuation_after_description(self):
        """
        Test 'apt_cache_show' with an indented continuation line of a field after Description-en
        """
        data = (
            'Package: a\n'
            'Description-en: short text\n'
            ' long text\n'
            'Description-md5: 00000000000000000000000000000000\n'
            'Tag: admin::boot, role::program,\n'
            ' works-with::software:running\n'
            'Section: admin\n'
        )
        result = jc.parse('apt_cache_show', data, quiet=True)
        self.assertEqual(result[0]['description'], 'short text  long text')
        self.assertEqual(result[0]['description_md5'], '00000000000000000000000000000000')
        self.assertEqual(result[0]['tag'], ['admin::boot', 'role::program', 'works-with::software:running'])
        self.assertEqual(result[0]['section'], 'admin')

    def test_apt_cache_show_folded_fields(self):
        """
        Test 'apt_cache_show' with fields that are continued on indented lines
        """
        data = (
            'Package: a\n'
            'Depends: libc6,\n'
            ' libfoo1 (>= 1.2),\n'
            '\tlibbar2\n'
            'Conflicts: old-a\n'
            ' , other-a\n'
            'Tag:\n'
            ' admin::boot,\n'
            ' \n'
            ' role::program\n'
            'Maintainer: A Maintainer\n'
            ' <a@example.com>\n'
            'Description: short text\n'
            ' long text\n'
        )
        expected = [{
            'package': 'a',
            'depends': ['libc6', 'libfoo1 (>= 1.2)', 'libbar2'],
            'conflicts': ['old-a', 'other-a'],
            'tag': ['admin::boot', 'role::program'],
            'maintainer': 'A Maintainer <a@example.com>',
            'description': 'short text  long text'
        }]
        self.assertEqual(jc.parse('apt_cache_show', data, quiet=True), expected)

        raw = jc.parse('apt_cache_show', data, raw=True, quiet=True)
        self.assertEqual(raw[0]['depends'], 'libc6, libfoo1 (>= 1.2), libbar2')

    def test_apt_cache_show_folded_field_owner(self):
        """
        Test 'apt_cache_show' where indented lines only continue the field right before them
        """
        data = (
            'Package: a\n'
            'Depends: libc6\n'
            'Depends_: libfoo1,\n'
            ' libbar2\n'
            'Recommends: dbus\n'
            'Description-en: short text\n'
            ' long text\n'
            'Not a field\n'
            ' text\n'
            'Suggests: vim\n'
            '\n'
            ' text\n'
            'Package: b\n'
            'Suggests: emacs\n'
        )
        expected = [
            {
                'package': 'a',
                'depends': ['libc6'],
                'recommends': ['dbus'],
                'description': 'short text  long text',
                'suggests': ['vim']
            },
            {
                'package': 'b',
                'suggests': ['emacs']
            }
        ]
        self.assertEqual(jc.parse('apt_cache_show', data, quiet=True), expected)

    def test_apt_cache_show_description_and_description_en(self):
        """
        Test 'apt_cache_show' where a stanza has both Description and
        Description-en: the Description-en text is used, in either order
        """
        expected = [{
            'package': 'a',
            'description': 'short text  long text',
            'section': 'admin'
        }]
        data = (
            'Package: a\n'
            'Description: other short text\n'
            ' other long text\n'
            'Description-en: short text\n'
            ' long text\n'
            'Section: admin\n'
        )
        self.assertEqual(jc.parse('apt_cache_show', data, quiet=True), expected)

        data = (
            'Package: a\n'
            'Description-en: short text\n'
            ' long text\n'
            'Description: other short text\n'
            ' other long text\n'
            'Section: admin\n'
        )
        self.assertEqual(jc.parse('apt_cache_show', data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
