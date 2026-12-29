import os
import unittest
import json
from unittest.mock import patch
import jc.parsers.file
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/file.out'), 'r', encoding='utf-8') as f:
        centos_7_7_file = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/file.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_file = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/file.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_file = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/file2.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_file2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/file3.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_file3 = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/file.json'), 'r', encoding='utf-8') as f:
        centos_7_7_file_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/file.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_file_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/file.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_file_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/file2.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_file2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/file3.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_file3_json = json.loads(f.read())


    def test_file_line_separators(self):
        """
        Test 'file' with line-break characters other than LF in a file name
        """
        data = 'bin:                          directory\na\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j:                       ASCII text\n'
        result = jc.parsers.file.parse(data, quiet=True)
        self.assertEqual(result[1]['filename'], 'a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['type'], 'ASCII text')

    def test_file_whitespace_in_names(self):
        """
        Test 'file' with leading and trailing whitespace in file names
        """
        names = ['a', ' a', 'a ', '\u00a0a', 'a\u00a0', ' ']
        data = ''.join(name + ': ASCII text\n' for name in names)
        result = jc.parsers.file.parse(data, quiet=True)
        self.assertEqual([item['filename'] for item in result], names)
        self.assertEqual({item['type'] for item in result}, {'ASCII text'})

    def test_file_universal_binary(self):
        """
        Test 'file' with macOS universal binaries
        """
        ls_type = 'Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e]'
        dyld_type = 'Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit dynamic linker x86_64] [arm64e]'
        data = (
            '/etc/hosts:    ASCII text\n'
            f'/bin/ls:       {ls_type}\n'
            '/bin/ls (for architecture x86_64):\tMach-O 64-bit executable x86_64\n'
            '/bin/ls (for architecture arm64e):\tMach-O 64-bit executable arm64e\n'
            f'a: b:          {dyld_type}\n'
            'a: b (for architecture x86_64):\tMach-O 64-bit dynamic linker x86_64\n'
            'a: b (for architecture arm64e):\tMach-O 64-bit dynamic linker arm64e\n'
            'note (for architecture arm64e):\thidden: ASCII text\n'
        )
        expected = [
            {'filename': '/etc/hosts', 'type': 'ASCII text'},
            {'filename': '/bin/ls', 'type': ls_type},
            {'filename': 'a: b', 'type': dyld_type},
            {'filename': 'note (for architecture arm64e):\thidden', 'type': 'ASCII text'}
        ]

        # file(1) is not supported on Windows, and that warning is not under test
        with patch('jc.utils.compatibility'), \
             patch('jc.utils.warning_message') as warning:
            self.assertEqual(jc.parsers.file.parse(data), expected)

        warning.assert_not_called()

    def test_file_universal_binary_mode_prefixes(self):
        """
        Test 'file' with macOS setuid/setgid/sticky universal binaries
        """
        ps_type = 'setuid Mach-O universal binary with 3 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e] [arm64e.x1:Mach-O 64-bit executable arm64e.x1]'
        write_type = 'setgid Mach-O universal binary with 3 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e] [arm64e.x1:Mach-O 64-bit executable arm64e.x1]'
        sticky_type = 'sticky Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e]'
        combo_type = 'setuid, setgid, sticky Mach-O universal binary with 2 architectures: [x86_64:Mach-O 64-bit executable x86_64] [arm64e:Mach-O 64-bit executable arm64e]'
        data = (
            f'/bin/ps:        {ps_type}\n'
            '/bin/ps (for architecture x86_64):\tMach-O 64-bit executable x86_64\n'
            '/bin/ps (for architecture arm64e):\tMach-O 64-bit executable arm64e\n'
            '/bin/ps (for architecture arm64e.x1):\tMach-O 64-bit executable arm64e.x1\n'
            f'/usr/bin/write: {write_type}\n'
            '/usr/bin/write (for architecture x86_64):\tMach-O 64-bit executable x86_64\n'
            '/usr/bin/write (for architecture arm64e):\tMach-O 64-bit executable arm64e\n'
            '/usr/bin/write (for architecture arm64e.x1):\tMach-O 64-bit executable arm64e.x1\n'
            f'a: b:           {sticky_type}\n'
            'a: b (for architecture x86_64):\tMach-O 64-bit executable x86_64\n'
            'a: b (for architecture arm64e):\tMach-O 64-bit executable arm64e\n'
            f'bin_7755:       {combo_type}\n'
            'bin_7755 (for architecture x86_64):\tMach-O 64-bit executable x86_64\n'
            'bin_7755 (for architecture arm64e):\tMach-O 64-bit executable arm64e\n'
            '/etc/hosts:     ASCII text\n'
        )
        expected = [
            {'filename': '/bin/ps', 'type': ps_type},
            {'filename': '/usr/bin/write', 'type': write_type},
            {'filename': 'a: b', 'type': sticky_type},
            {'filename': 'bin_7755', 'type': combo_type},
            {'filename': '/etc/hosts', 'type': 'ASCII text'}
        ]

        with patch('jc.utils.compatibility'), \
             patch('jc.utils.warning_message') as warning:
            self.assertEqual(jc.parsers.file.parse(data), expected)

        warning.assert_not_called()

    def test_file_mode_prefixes_and_cannot_open(self):
        """
        Test 'file' with setuid/setgid/sticky prefixes on colon descriptions and cannot open errors
        """
        expected = [
            {'filename': '/etc/master.passwd', 'type': 'cannot open: Permission denied'},
            {'filename': '/usr/bin/sudo', 'type': 'setuid cannot open: Permission denied'},
            {'filename': 'g_7000.gz', 'type': 'setuid, setgid, sticky cannot open: Permission denied'},
            {'filename': 'a: b', 'type': 'cannot open: Permission denied'},
            {'filename': 'a: b', 'type': "cannot open `a: b' (No such file or directory)"},
            {'filename': 'a: b', 'type': "setgid, sticky cannot open 'a: b' (No such file or directory)"},
            {'filename': 'g_4644.gz', 'type': 'setuid gzip compressed data, was "hello.txt", last modified: Tue Dec 29 09:04:30 2026, from Unix, truncated'},
            {'filename': 'dir/b: c', 'type': 'setuid, setgid, sticky gzip compressed data, was "hello.txt", last modified: Tue Dec 29 09:04:30 2026, from Unix, truncated'},
            {'filename': 'a: cannot open report.txt', 'type': 'ASCII text'}
        ]
        data = ''.join(f"{item['filename']}:  {item['type']}\n" for item in expected)
        self.assertEqual(jc.parsers.file.parse(data, quiet=True), expected)

    def test_file_quiet_suppresses_newline_warning(self):
        """
        Test 'file' suppresses the newline filename warning when quiet=True
        """
        data = 'first line\nsecond line: ASCII text\nthird line\n'
        expected = [{'filename': 'second line', 'type': 'ASCII text'}]
        with patch('jc.utils.compatibility'), \
             patch('jc.utils.warning_message') as warning:
            self.assertEqual(jc.parsers.file.parse(data, quiet=True), expected)
        warning.assert_not_called()

        with patch('jc.utils.compatibility'), \
             patch('jc.utils.warning_message') as warning:
            self.assertEqual(jc.parsers.file.parse(data, quiet=False), expected)
        warning.assert_called_once()

    def test_file_colon_in_description(self):
        """
        Test 'file' with descriptions that contain ': '
        """
        expected = [
            {'filename': name, 'type': file_type}
            for name in ('a', 'dir/b: c')
            for file_type in (
                'gzip compressed data, was "backup.tar", last modified: Tue Nov 14 22:13:20 2023, from Unix, original size modulo 2^32 500',
                'gzip compressed data, last modified: Tue Nov 14 22:13:20 2023, max compression',
                'JPEG image data, Exif standard: [\\012- TIFF image data, little-endian, direntries=14, orientation=upper-left, width=4096]',
                'Audio file with ID3 version 2.3.0, contains: MPEG ADTS, layer III, v1, 128 kbps, 44.1 kHz, JntStereo',
                'Composite Document File V2 Document, Little Endian, Os: Windows, Version 6.2, MSI Installer, Code page: 1252, Title: Installation Database',
                'GNU message catalog (little endian), revision 0.0, 41 messages, Project-Id-Version: demo',
                'OpenEXR image data, version 2, storage: scanline, compression: zip',
                'Zstandard compressed data (v0.8+), Dictionary ID: None',
                'Byte-compiled Python module for CPython 3.12 or newer, timestamp-based, .py timestamp: Mon Dec 28 02:50:00 2026 UTC, .py size: 1024 bytes',
                'DOS/MBR boot sector; partition 1 : ID=0xee, start-CHS (0x0,0,2), end-CHS (0x3ff,255,63), startsector 1, 40959 sectors, extended partition table (last)',
                "ELF 64-bit LSB core file x86-64, version 1 (SYSV), SVR4-style, from 'sleep', real uid: 0, effective uid: 0, real gid: 0, effective gid: 0, execfn: '/usr/bin/sleep', platform: 'x86_64'",
                'LUKS encrypted file, ver 2 [, , sha256] UUID: 17797491-22d4-4fcb-af29-f17f82e0d749',
                'RIFF (little-endian) data, Web/P image, VP8 encoding, 64x64, Scaling: [none]x[none], YUV color, decoders should clamp',
                'RIFF (little-endian) data, WebP image, VP8 encoding, 64x64, Scaling: [none]x[none], YUV color, decoders should clamp',
                'Squashfs filesystem, little endian, version 4.0, 473 bytes, 2 inodes, blocksize: 131072 bytes, created: Mon Dec 28 02:50:03 2026',
                'TIFF image data, little-endian, direntries=12, width=64, height=64, bps=158, compression=none, PhotometricInterpretation=RGB, description=Scan: page 1'
            )
        ]
        data = ''.join(f"{item['filename']}:  {item['type']}\n" for item in expected)
        self.assertEqual(jc.parsers.file.parse(data, quiet=True), expected)

    def test_file_print0(self):
        """
        Test 'file -0' (the file name ends with a NUL) on macOS (file 5.41) and Linux (file 5.46)
        """
        data = (
            'a.txt\0:                                                                    ASCII text\n'
            'a.zip\0:                                                                    Zip archive data, at least v1.0 to extract, compression method=store\n'
            'arrow -> name.txt\0:                                                        ASCII text\n'
            'caf\xe9.txt\0:                                                                  Unicode text, UTF-8 text\n'
            'dir with spaces\0:                                                          directory\n'
            'fifo\0:                                                                     fifo (named pipe)\n'
            'suid.sh\0:                                                                  setuid , ASCII text\n'
            'c: d.txt\0:   ASCII text\n'
            'e: f.gz\0:    gzip compressed data, was "e: f", last modified: Tue Dec 29 19:19:07 2026, from Unix, original size modulo 2^32 2\n'
            'n\\012l.txt\0: ASCII text\n'
        )
        expected = [
            {'filename': 'a.txt', 'type': 'ASCII text'},
            {'filename': 'a.zip', 'type': 'Zip archive data, at least v1.0 to extract, compression method=store'},
            {'filename': 'arrow -> name.txt', 'type': 'ASCII text'},
            {'filename': 'caf\xe9.txt', 'type': 'Unicode text, UTF-8 text'},
            {'filename': 'dir with spaces', 'type': 'directory'},
            {'filename': 'fifo', 'type': 'fifo (named pipe)'},
            {'filename': 'suid.sh', 'type': 'setuid , ASCII text'},
            {'filename': 'c: d.txt', 'type': 'ASCII text'},
            {'filename': 'e: f.gz', 'type': 'gzip compressed data, was "e: f", last modified: Tue Dec 29 19:19:07 2026, from Unix, original size modulo 2^32 2'},
            {'filename': 'n\\012l.txt', 'type': 'ASCII text'}
        ]
        self.assertEqual(jc.parsers.file.parse(data, quiet=True), expected)

    def test_file_print0_twice(self):
        """
        Test 'file -00' (a NUL after each file name and each description, no line ends) on Linux (file 5.46)
        """
        data = 'a.txt\0ASCII text\0c: d.txt\0ASCII text\0n\\012l.txt\0ASCII text\0sub\0directory\0'
        expected = [
            {'filename': 'a.txt', 'type': 'ASCII text'},
            {'filename': 'c: d.txt', 'type': 'ASCII text'},
            {'filename': 'n\\012l.txt', 'type': 'ASCII text'},
            {'filename': 'sub', 'type': 'directory'}
        ]
        self.assertEqual(jc.parsers.file.parse(data, quiet=True), expected)

    def test_file_brief(self):
        """
        Test 'file -b' (no file names) on macOS (file 5.41): not supported
        """
        data = (
            'ASCII text\n'
            'Zip archive data, at least v1.0 to extract, compression method=store\n'
            'directory\n'
            'fifo (named pipe)\n'
            'setuid , ASCII text\n'
        )
        with self.assertRaisesRegex(ParseError, '-b option'):
            jc.parsers.file.parse(data, quiet=True)

        with self.assertRaisesRegex(ParseError, '-b option'):
            jc.parsers.file.parse('ASCII text\n', quiet=True)

    def test_file_line_without_type(self):
        """
        Test 'file' with a line that has no description next to lines that have one
        """
        data = 'new\nline.txt:       ASCII text\nnonl.txt:       ASCII text\n'
        expected = [
            {'filename': 'line.txt', 'type': 'ASCII text'},
            {'filename': 'nonl.txt', 'type': 'ASCII text'}
        ]
        with patch('jc.utils.compatibility'), \
             patch('jc.utils.warning_message') as warning:
            self.assertEqual(jc.parsers.file.parse(data), expected)

        warning.assert_called_once()

    def test_file_nodata(self):
        """
        Test 'file' with no data
        """
        self.assertEqual(jc.parsers.file.parse('', quiet=True), [])

    def test_file_centos_7_7(self):
        """
        Test 'file *' on Centos 7.7
        """
        self.assertEqual(jc.parsers.file.parse(self.centos_7_7_file, quiet=True), self.centos_7_7_file_json)

    def test_file_ubuntu_18_4(self):
        """
        Test 'file *' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.file.parse(self.ubuntu_18_4_file, quiet=True), self.ubuntu_18_4_file_json)

    def test_file_osx_10_14_6(self):
        """
        Test 'file *' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.file.parse(self.osx_10_14_6_file, quiet=True), self.osx_10_14_6_file_json)

    def test_file2_osx_10_14_6(self):
        """
        Test 'file *' with filetpe descriptions including colons on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.file.parse(self.osx_10_14_6_file2, quiet=True), self.osx_10_14_6_file2_json)

    def test_file3_osx_10_14_6(self):
        """
        Test 'file *' with gzip filetpe descriptions including ': ' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.file.parse(self.osx_10_14_6_file3, quiet=True), self.osx_10_14_6_file3_json)


if __name__ == '__main__':
    unittest.main()
