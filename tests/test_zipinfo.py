import os
import unittest
import json
import jc.parsers.zipinfo

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/rhel-8/zipinfo.out'), 'r', encoding='utf-8') as f:
        rhel_8_zipinfo = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/zipinfo-multi.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_zipinfo_multi = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/rhel-8/zipinfo-space-in-name.out'), 'r', encoding='utf-8') as f:
        rhel_8_zipinfo_space_in_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/zipinfo-empty.out'), 'r', encoding='utf-8') as f:
        generic_zipinfo_empty = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/zipinfo-multi-empty.out'), 'r', encoding='utf-8') as f:
        generic_zipinfo_multi_empty = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/rhel-8/zipinfo.json'), 'r', encoding='utf-8') as f:
        rhel_8_zipinfo_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/zipinfo-multi.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_zipinfo_multi_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/rhel-8/zipinfo-space-in-name.json'), 'r', encoding='utf-8') as f:
        rhel_8_zipinfo_space_in_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/zipinfo-empty.json'), 'r', encoding='utf-8') as f:
        generic_zipinfo_empty_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/zipinfo-multi-empty.json'), 'r', encoding='utf-8') as f:
        generic_zipinfo_multi_empty_json = json.loads(f.read())


    def test_zipinfo_line_separators(self):
        """
        Test 'zipinfo' with line-break characters other than LF in a file name
        """
        data = 'Archive:  log4j-core-2.16.0.jar\nZip file size: 1789565 bytes, number of entries: 2\n-rw-r--r--  2.0 unx    19810 bl defN 21-Dec-12 23:35 META-INF/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\ndrwxr-xr-x  2.0 unx        0 b- stor 21-Dec-12 23:35 org/\n2 files, 19810 bytes uncompressed, 19810 bytes compressed:  0.0%\n'
        result = jc.parsers.zipinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['files'][0]['filename'], 'META-INF/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[0]['files'][1]['filename'], 'org/')

    def test_zipinfo_nodata(self):
        """
        Test 'zipinfo' parser with no data
        """
        self.assertEqual(jc.parsers.zipinfo.parse('', quiet=True), [])

    def test_zipinfo_rhel_8(self):
        """
        Test 'zipinfo' on Red Hat 8
        """
        self.assertEqual(jc.parsers.zipinfo.parse(self.rhel_8_zipinfo, quiet=True), self.rhel_8_zipinfo_json)

    def test_zipinfo_multi_osx_10_14_6(self):
        """
        Test 'zipinfo' with multiple archives on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.zipinfo.parse(self.osx_10_14_6_zipinfo_multi, quiet=True), self.osx_10_14_6_zipinfo_multi_json)

    def test_zipinfo_rhel_8_space_in_name(self):
        """
        Test 'zipinfo' on Red Hat 8 with spaces in the file path
        """
        self.assertEqual(jc.parsers.zipinfo.parse(self.rhel_8_zipinfo_space_in_name, quiet=True), self.rhel_8_zipinfo_space_in_name_json)

    def test_zipinfo_whitespace_in_names(self):
        """
        Test 'zipinfo' with leading and trailing whitespace in file names
        """
        names = ['a', ' a', '\u00a0a', 'a ', 'a\u00a0', ' ']
        data = 'Archive:  a.zip\nZip file size: 514 bytes, number of entries: 6\n'
        data += ''.join('-rw-r--r--  2.0 unx       18 b- stor 26-Oct-21 07:24 ' + name + '\n' for name in names)
        data += '6 files, 108 bytes uncompressed, 108 bytes compressed:  0.0%\n'
        result = jc.parsers.zipinfo.parse(data, quiet=True)
        self.assertEqual([item['filename'] for item in result[0]['files']], names)
        self.assertEqual({item['filesize'] for item in result[0]['files']}, {18})

    def test_zipinfo_unzip_summary_line(self):
        """
        Test 'zipinfo' with the unzip summary line, which is not a file
        """
        data = self.rhel_8_zipinfo + '\n2 archives were successfully processed.\n'
        self.assertEqual(jc.parsers.zipinfo.parse(data, quiet=True), self.rhel_8_zipinfo_json)

    def test_zipinfo_empty_zipfile(self):
        """
        Test 'zipinfo' with an archive that has no entries
        """
        self.assertEqual(jc.parsers.zipinfo.parse(self.generic_zipinfo_empty, quiet=True), self.generic_zipinfo_empty_json)

    def test_zipinfo_multi_empty_zipfile(self):
        """
        Test 'zipinfo' with an empty archive among several, which adds a warnings summary line
        """
        self.assertEqual(jc.parsers.zipinfo.parse(self.generic_zipinfo_multi_empty, quiet=True), self.generic_zipinfo_multi_empty_json)

    def test_zipinfo_unzip_summary_lines(self):
        """
        Test 'zipinfo' with each of the unzip summary lines after the last archive
        """
        for footer in ['2 archives had warnings but no fatal errors.\n',
                       '1 archive was successfully processed.\n1 archive had fatal errors.\n',
                       '1 archive was successfully processed.\n1 file had no zipfile directory.\n']:
            with self.subTest(footer=footer):
                data = self.rhel_8_zipinfo + '\n' + footer
                self.assertEqual(jc.parsers.zipinfo.parse(data, quiet=True), self.rhel_8_zipinfo_json)

    def test_zipinfo_messages(self):
        """
        Test 'zipinfo' with a self-extracting archive, which adds a warning
        before the file list, and with a pattern that matches a directory too
        """
        for name in ('zipinfo-self-extracting', 'zipinfo-multi-directory'):
            with self.subTest(name):
                fixture = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name)
                with open(fixture + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(fixture + '.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())

                self.assertEqual(jc.parsers.zipinfo.parse(data, quiet=True), expected)

    def test_zipinfo_missing_bytes(self):
        """
        Test 'zipinfo' with a zip file that lost its first bytes
        """
        data = (
            'Archive:  cut.zip\n'
            'Zip file size: 477 bytes, number of entries: 1\n'
            'error [cut.zip]:  missing 19 bytes in zipfile\n'
            '  (attempting to process anyway)\n'
            '-rw-r--r--  3.0 unx        7 tx stor 27-Jan-02 00:56 docs/notes.txt\n'
            '1 file, 7 bytes uncompressed, 7 bytes compressed:  0.0%\n'
        )
        result = jc.parsers.zipinfo.parse(data, quiet=True)
        self.assertEqual([x['filename'] for x in result[0]['files']], ['docs/notes.txt'])

    def test_zipinfo_long_and_medium_formats(self):
        """
        Test 'zipinfo' with the additional column of -l and -m, and with -T
        """
        for name in ['zipinfo-long', 'zipinfo-medium', 'zipinfo-medium-sortable-time']:
            with self.subTest(fixture=name):
                path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name)
                with open(path + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(path + '.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())
                self.assertEqual(jc.parsers.zipinfo.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
