import unittest
import os
import sys
import jc.parsers.ldd
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()


class MyTests(unittest.TestCase):

    def test_ldd_nodata(self):
        """
        Test 'ldd' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_ldd_all_fixtures(self):
        """
        Test 'ldd' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_ldd_spaces_in_names(self):
        """
        Test 'ldd' with spaces in file, library and path names
        """
        data = (
            'bin/my tool:\n'
            '\tlibselinux.so.1 => /tmp/vendor libs/libselinux.so.1 (0x00007f0cbe2ef000)\n'
            '\t/opt/My App/ld linux.so.2 (0x00007f0cbe359000)\n'
            '\n'
            '\tVersion information:\n'
            '\tbin/my tool:\n'
            '\t\tmy lib.so.2 (MY_1.0) => /opt/My App/my lib.so.2\n'
            'second tool:\n'
            '\tlibc.so.6 => /lib64/libc.so.6 (0x00007f0cbe0e7000)\n'
        )
        result = jc.parsers.ldd.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['file'], 'bin/my tool')
        self.assertEqual(result[0]['dependencies'], [
            {'name': 'libselinux.so.1', 'path': '/tmp/vendor libs/libselinux.so.1', 'address': '0x00007f0cbe2ef000'},
            {'name': '/opt/My App/ld linux.so.2', 'path': None, 'address': '0x00007f0cbe359000'}
        ])
        self.assertEqual(result[0]['version_info'], [
            {'for': 'bin/my tool', 'requires': [
                {'name': 'my lib.so.2', 'version': 'MY_1.0', 'path': '/opt/My App/my lib.so.2'}
            ]}
        ])
        self.assertEqual(result[1]['file'], 'second tool')
        self.assertEqual(result[1]['dependencies'], [
            {'name': 'libc.so.6', 'path': '/lib64/libc.so.6', 'address': '0x00007f0cbe0e7000'}
        ])

    def test_ldd_leading_space_in_file_name(self):
        """
        Test 'ldd' with file names that start with a space. The header of
        such a file starts a new record, also after version information.
        """
        data = (
            ' first tool:\n'
            '\tlibz.so.1 => /lib64/libz.so.1 (0x00007f0cbe2e2000)\n'
            '\n'
            '\tVersion information:\n'
            '\t./ first tool:\n'
            '\t\tlibz.so.1 (ZLIB_1.2) => /lib64/libz.so.1\n'
            ' b:\n'
            '\tlibselinux.so.1 => /lib64/libselinux.so.1 (0x00007f0cbe2ef000)\n'
            'c:\n'
            '\tlibc.so.6 => /lib64/libc.so.6 (0x00007f0cbe0e7000)\n'
        )
        result = jc.parsers.ldd.parse(data, quiet=True)
        self.assertEqual(result, [
            {
                'file': ' first tool',
                'dependencies': [
                    {'name': 'libz.so.1', 'path': '/lib64/libz.so.1', 'address': '0x00007f0cbe2e2000'}
                ],
                'version_info': [
                    {'for': './ first tool', 'requires': [
                        {'name': 'libz.so.1', 'version': 'ZLIB_1.2', 'path': '/lib64/libz.so.1'}
                    ]}
                ]
            },
            {
                'file': ' b',
                'dependencies': [
                    {'name': 'libselinux.so.1', 'path': '/lib64/libselinux.so.1', 'address': '0x00007f0cbe2ef000'}
                ],
                'version_info': []
            },
            {
                'file': 'c',
                'dependencies': [
                    {'name': 'libc.so.6', 'path': '/lib64/libc.so.6', 'address': '0x00007f0cbe0e7000'}
                ],
                'version_info': []
            }
        ])

    def test_ldd_unicode_whitespace_in_file_name(self):
        """
        Test 'ldd' with file names that start with or only consist of
        whitespace other than a tab. It is part of the file name.
        """
        data = (
            'a:\n'
            '\tlibc.so.6 => /lib64/libc.so.6 (0x00007f0cbe0e7000)\n'
            '\u00a0a:\n'
            '\tlibselinux.so.1 => /lib64/libselinux.so.1 (0x00007f0cbe2ef000)\n'
            '\u3000:\n'
            '\tlibz.so.1 => /lib64/libz.so.1 (0x00007f0cbe2e2000)\n'
        )
        result = jc.parsers.ldd.parse(data, quiet=True)
        self.assertEqual([x['file'] for x in result], ['a', '\u00a0a', '\u3000'])
        self.assertEqual([[d['name'] for d in x['dependencies']] for x in result],
                         [['libc.so.6'], ['libselinux.so.1'], ['libz.so.1']])


if __name__ == '__main__':
    unittest.main()
