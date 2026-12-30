import os
import unittest
import json
import jc.parsers.hashsum

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/md5sum.out'), 'r', encoding='utf-8') as f:
        centos_7_7_md5sum = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sha256sum.out'), 'r', encoding='utf-8') as f:
        centos_7_7_sha256sum = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sha384sum.out'), 'r', encoding='utf-8') as f:
        centos_7_7_sha384sum = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/shasum-portable.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_shasum_portable = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/sha256sum-binary.out'), 'r', encoding='utf-8') as f:
        ubuntu_24_04_sha256sum_binary = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/shasum-universal-bits.out'), 'r', encoding='utf-8') as f:
        ubuntu_24_04_shasum_universal_bits = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/md5.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_md5 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/shasum.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_shasum = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/sha256sum-line-separator.out'), 'r', encoding='utf-8') as f:
        generic_sha256sum_line_separator = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/md5sum.json'), 'r', encoding='utf-8') as f:
        centos_7_7_md5sum_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/md5sum-raw.json'), 'r', encoding='utf-8') as f:
        centos_7_7_md5sum_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sha256sum.json'), 'r', encoding='utf-8') as f:
        centos_7_7_sha256sum_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sha256sum-raw.json'), 'r', encoding='utf-8') as f:
        centos_7_7_sha256sum_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sha384sum.json'), 'r', encoding='utf-8') as f:
        centos_7_7_sha384sum_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/sha384sum-raw.json'), 'r', encoding='utf-8') as f:
        centos_7_7_sha384sum_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/shasum-portable.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_shasum_portable_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/shasum-portable-raw.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_04_shasum_portable_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/sha256sum-binary.json'), 'r', encoding='utf-8') as f:
        ubuntu_24_04_sha256sum_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/sha256sum-binary-raw.json'), 'r', encoding='utf-8') as f:
        ubuntu_24_04_sha256sum_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/shasum-universal-bits.json'), 'r', encoding='utf-8') as f:
        ubuntu_24_04_shasum_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/shasum-universal-bits-raw.json'), 'r', encoding='utf-8') as f:
        ubuntu_24_04_shasum_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/md5.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_md5_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/md5-raw.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_md5_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/sha256sum-escaped-filenames.out'), 'r', encoding='utf-8') as f:
        generic_sha256sum_escaped_filenames = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/sha256sum-escaped-filenames.json'), 'r', encoding='utf-8') as f:
        generic_sha256sum_escaped_filenames_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/md5sum-tag-escaped-filenames.out'), 'r', encoding='utf-8') as f:
        generic_md5sum_tag_escaped_filenames = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/md5sum-tag-escaped-filenames.json'), 'r', encoding='utf-8') as f:
        generic_md5sum_tag_escaped_filenames_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/shasum.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_shasum_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/shasum-raw.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_shasum_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/sha256sum-line-separator.json'), 'r', encoding='utf-8') as f:
        generic_sha256sum_line_separator_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/hashsum-bsd-style.out'), 'r', encoding='utf-8') as f:
        generic_hashsum_bsd_style = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/hashsum-bsd-style.json'), 'r', encoding='utf-8') as f:
        generic_hashsum_bsd_style_json = json.loads(f.read())

    def test_hashsum_nodata(self):
        """
        Test 'hashsum' parser with no data
        """
        self.assertEqual(jc.parsers.hashsum.parse('', quiet=True), [])

    def test_md5sum_centos_7_7(self):
        """
        Test 'md5sum' on Centos 7.7
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.centos_7_7_md5sum, quiet=True), self.centos_7_7_md5sum_json)

    def test_md5sum_centos_7_7_raw(self):
        """
        Test 'md5sum' on Centos 7.7, raw output
        """
        self.assertEqual(
            jc.parsers.hashsum.parse(self.centos_7_7_md5sum, quiet=True, raw=True),
            self.centos_7_7_md5sum_raw_json)

    def test_sha256sum_centos_7_7(self):
        """
        Test 'sha256sum' on Centos 7.7
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.centos_7_7_sha256sum, quiet=True), self.centos_7_7_sha256sum_json)

    def test_sha256sum_centos_7_7_raw(self):
        """
        Test 'sha256sum' on Centos 7.7, raw output
        """
        self.assertEqual(
            jc.parsers.hashsum.parse(self.centos_7_7_sha256sum, quiet=True, raw=True),
            self.centos_7_7_sha256sum_raw_json)

    def test_sha384sum_centos_7_7(self):
        """
        Test 'sha384sum' on Centos 7.7
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.centos_7_7_sha384sum, quiet=True), self.centos_7_7_sha384sum_json)

    def test_sha384sum_centos_7_7_raw(self):
        """
        Test 'sha384sum' on Centos 7.7, raw output
        """
        self.assertEqual(jc.parsers.hashsum.parse(
            self.centos_7_7_sha384sum, quiet=True, raw=True),
            self.centos_7_7_sha384sum_raw_json)

    def test_sha256sum_ubuntu_18_04_unsupported_mode(self):
        """
        Test 'sha256sum' on Ubuntu 18.04, portable mode (no friendly name)
        """
        self.assertEqual(jc.parsers.hashsum.parse(
            self.ubuntu_18_04_shasum_portable, quiet=True),
            self.ubuntu_18_04_shasum_portable_json)

    def test_sha256sum_ubuntu_18_04_unsupported_mode_raw(self):
        """
        Test 'sha256sum' on Ubuntu 18.04, portable mode (no friendly name), raw output
        """
        self.assertEqual(jc.parsers.hashsum.parse(
            self.ubuntu_18_04_shasum_portable, quiet=True, raw=True),
            self.ubuntu_18_04_shasum_portable_raw_json)

    def test_sha256sum_ubuntu_24_04_binary(self):
        """
        Test 'sha256sum' on Ubuntu 24.04, binary mode
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.ubuntu_24_04_sha256sum_binary, quiet=True), self.ubuntu_24_04_sha256sum_json)

    def test_sha256sum_ubuntu_24_04_binary_raw(self):
        """
        Test 'sha256sum' on Ubuntu 24.04, binary mode, raw output
        """
        self.assertEqual(jc.parsers.hashsum.parse(
            self.ubuntu_24_04_sha256sum_binary, quiet=True, raw=True),
            self.ubuntu_24_04_sha256sum_raw_json)

    def test_shasum_ubuntu_24_04_universal_bits(self):
        """
        Test 'shasum' on Ubuntu 24.04, universal and bits modes
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.ubuntu_24_04_shasum_universal_bits, quiet=True), self.ubuntu_24_04_shasum_json)

    def test_shasum_ubuntu_24_04_raw(self):
        """
        Test 'shasum' on Ubuntu 24.04, universal and bits modes, raw output
        """
        self.assertEqual(
            jc.parsers.hashsum.parse(self.ubuntu_24_04_shasum_universal_bits, quiet=True, raw=True),
            self.ubuntu_24_04_shasum_raw_json)

    def test_md5_osx_10_14_6(self):
        """
        Test 'md5' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.osx_10_14_6_md5, quiet=True), self.osx_10_14_6_md5_json)

    def test_md5_osx_10_14_6_raw(self):
        """
        Test 'md5' on OSX 10.14.6, raw output
        """
        self.assertEqual(
            jc.parsers.hashsum.parse(self.osx_10_14_6_md5, quiet=True, raw=True),
            self.osx_10_14_6_md5_raw_json)

    def test_shasum_osx_10_14_6(self):
        """
        Test 'shasum' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.osx_10_14_6_shasum, quiet=True), self.osx_10_14_6_shasum_json)

    def test_shasum_osx_10_14_6_raw(self):
        """
        Test 'shasum' on OSX 10.14.6, raw output
        """
        self.assertEqual(
            jc.parsers.hashsum.parse(self.osx_10_14_6_shasum, quiet=True, raw=True),
            self.osx_10_14_6_shasum_raw_json)

    def test_sha256sum_line_separator(self):
        """
        Test 'sha256sum' with a filename containing U+2028 (LINE SEPARATOR):
        the line must stay a single record
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.generic_sha256sum_line_separator, quiet=True), self.generic_sha256sum_line_separator_json)

    def test_hashsum_bsd_style(self):
        """
        Test 'md5' and 'shasum' BSD style output with parentheses and equals signs in file names
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.generic_hashsum_bsd_style, quiet=True), self.generic_hashsum_bsd_style_json)

    def test_openssl_dgst(self):
        """
        Test 'openssl dgst' with a space and parentheses in file names, and standard input
        """
        data = ('SHA2-256(a b.txt)= 2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881\n'
                'HMAC-SHA2-256(c (1).txt)= c37d838fcf6818329d212276870f46930ca432dade53737dcab19efa3c6eb431\n'
                '(stdin)= a1fce4363854ff888cff4b8e7875d600c2682390412a8cf79b37d0b11148b0fa\n')
        expected = [
            {'filename': 'a b.txt', 'mode': None, 'hash': '2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881'},
            {'filename': 'c (1).txt', 'mode': None, 'hash': 'c37d838fcf6818329d212276870f46930ca432dade53737dcab19efa3c6eb431'},
            {'filename': 'stdin', 'mode': None, 'hash': 'a1fce4363854ff888cff4b8e7875d600c2682390412a8cf79b37d0b11148b0fa'}
        ]
        self.assertEqual(jc.parsers.hashsum.parse(data, raw=True, quiet=True), expected)

    def test_shasum_tag_truncated_sha512(self):
        """
        Test 'shasum -a 512256 --tag', which has a slash in the algorithm name
        """
        data = 'SHA512/256 (a b.txt) = 6a1db6c1dd481f7aab2adb9c262b210edcca35624ec64c29ffca6857b1e30253\n'
        expected = [
            {'filename': 'a b.txt', 'mode': None, 'hash': '6a1db6c1dd481f7aab2adb9c262b210edcca35624ec64c29ffca6857b1e30253'}
        ]
        self.assertEqual(jc.parsers.hashsum.parse(data, raw=True, quiet=True), expected)

    def test_sha256sum_escaped_filenames(self):
        """
        Test 'sha256sum' with backslash, newline and carriage return in file names
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.generic_sha256sum_escaped_filenames, quiet=True), self.generic_sha256sum_escaped_filenames_json)

    def test_md5sum_tag_escaped_filenames(self):
        """
        Test 'md5sum --tag' with backslash, newline and carriage return in file names
        """
        self.assertEqual(jc.parsers.hashsum.parse(self.generic_md5sum_tag_escaped_filenames, quiet=True), self.generic_md5sum_tag_escaped_filenames_json)

    def test_md5sum_binary_escaped_filename_raw(self):
        """
        Test 'md5sum -b' with an escaped file name, raw output
        """
        data = ('\\d41d8cd98f00b204e9800998ecf8427e *back\\\\slash\\n\n'
                'd41d8cd98f00b204e9800998ecf8427e *plain\\n\n')
        expected = [
            {'filename': 'back\\slash\n', 'mode': '*', 'hash': 'd41d8cd98f00b204e9800998ecf8427e'},
            {'filename': 'plain\\n', 'mode': '*', 'hash': 'd41d8cd98f00b204e9800998ecf8427e'}
        ]
        self.assertEqual(jc.parsers.hashsum.parse(data, raw=True, quiet=True), expected)

    def test_hashsum_escaped_invalid_line(self):
        """
        Test 'hashsum' still rejects an invalid line that starts with a backslash
        """
        with self.assertRaisesRegex(ValueError, r'Invalid line format: "\\not a hash"'):
            jc.parsers.hashsum.parse('\\not a hash\n', quiet=True)

    def test_hashsum_md5_r_no_mode(self):
        """
        Test 'md5 -r' lines keep the whole file name
        """
        h = 'd41d8cd98f00b204e9800998ecf8427e'
        data = '\n'.join([
            h + ' release.tar.gz',
            h + ' selease.tar.gz',
            h + ' *star',
            h + '  space'
        ])
        result = jc.parsers.hashsum.parse(data, quiet=True)
        self.assertEqual([x['filename'] for x in result], ['release.tar.gz', 'selease.tar.gz', '*star', ' space'])
        self.assertEqual([x['mode'] for x in result], ['binary'] * 4)

    def test_hashsum_md5sum_modes_kept(self):
        """
        Test md5sum lines with mode characters still split the mode from the name
        """
        h = 'd41d8cd98f00b204e9800998ecf8427e'
        result = jc.parsers.hashsum.parse(h + ' *star\n' + h + '  space', quiet=True)
        self.assertEqual([x['filename'] for x in result], ['star', 'space'])
        self.assertEqual([x['mode'] for x in result], ['binary', 'text'])

    def test_hashsum_zero_terminated(self):
        data = 'd41d8cd98f00b204e9800998ecf8427e  a\0d41d8cd98f00b204e9800998ecf8427e *b\\c\0'
        self.assertEqual(jc.parsers.hashsum.parse(data, quiet=True), [
            {'filename': 'a', 'mode': 'text', 'hash': 'd41d8cd98f00b204e9800998ecf8427e'},
            {'filename': 'b\\c', 'mode': 'binary', 'hash': 'd41d8cd98f00b204e9800998ecf8427e'}
        ])


    def test_hashsum_zero_terminated_newline_in_name(self):
        """
        Test `sha256sum -z` and `md5sum -z --tag` (coreutils 9.7) with a
        newline in a file name, which is not escaped with -z
        """
        data = (
            '87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7  normal\0'
            'a3a5e715f0cc574a73c3f9bebb6bc24f32ffd5b67b387244c2c909da779a1478  new\nline\0'
            '8d74beec1be996322ad76813bafb92d40839895d6dd7ee808b17ca201eac98be  back\\slash\0'
        )
        self.assertEqual(jc.parsers.hashsum.parse(data, quiet=True), [
            {'filename': 'normal', 'mode': 'text', 'hash': '87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7'},
            {'filename': 'new\nline', 'mode': 'text', 'hash': 'a3a5e715f0cc574a73c3f9bebb6bc24f32ffd5b67b387244c2c909da779a1478'},
            {'filename': 'back\\slash', 'mode': 'text', 'hash': '8d74beec1be996322ad76813bafb92d40839895d6dd7ee808b17ca201eac98be'}
        ])

        data = 'MD5 (normal) = 60b725f10c9c85c70d97880dfe8191b3\0MD5 (new\nline) = 2cd6ee2c70b0bde53fbe6cac3c8b8bb1\0'
        self.assertEqual(jc.parsers.hashsum.parse(data, quiet=True), [
            {'filename': 'normal', 'mode': 'binary', 'hash': '60b725f10c9c85c70d97880dfe8191b3'},
            {'filename': 'new\nline', 'mode': 'binary', 'hash': '2cd6ee2c70b0bde53fbe6cac3c8b8bb1'}
        ])


if __name__ == '__main__':
    unittest.main()
