import os
import json
import unittest
from unittest import mock
from jc.exceptions import ParseError
import jc.parsers.ls_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# To create streaming output use:
# $ cat ls-al.out | jc --ls-s | jello -c > ls-al-streaming.json


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lh.out'), 'r', encoding='utf-8') as f:
        ls_busybox_lh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lh.json'), 'r', encoding='utf-8') as f:
        ls_busybox_lh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lhR.out'), 'r', encoding='utf-8') as f:
        ls_busybox_lhR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lhR.json'), 'r', encoding='utf-8') as f:
        ls_busybox_lhR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-freebsd-lhR.out'), 'r', encoding='utf-8') as f:
        ls_freebsd_lhR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-freebsd-lhR.json'), 'r', encoding='utf-8') as f:
        ls_freebsd_lhR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-al.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-al.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls-al.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-al.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alh.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alh.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls-alh.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alh.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alR.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alR.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alR.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-lR-empty-folder.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_lR_empty_folder = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-l-iso.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_l_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-devices.out'), 'r', encoding='utf-8') as f:
        ls_l_devices = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-entry-like-dirnames.out'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_dirnames = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-newline-structure-like-names.out'), 'r', encoding='utf-8') as f:
        ls_l_newline_structure_like_names = f.read()

    # output

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-al-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_al_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-al-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_al_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-al-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_al_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alh-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alh_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alh-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alh_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alh-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alh_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alR-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alR_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alR-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alR_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alR-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alR_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-lR-empty-folder-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_lR_empty_folder_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-l-iso-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_l_iso_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-devices-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_devices_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-long-iso-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_long_iso_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-entry-like-dirnames-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_dirnames_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-spaces.out'), 'r', encoding='utf-8') as f:
        ls_lR_spaces = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-spaces-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_spaces_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-spaces-streaming.json'), 'r', encoding='utf-8') as f:
        ls_lR_spaces_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-spaces-long-iso-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_spaces_long_iso_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-no-stat.out'), 'r', encoding='utf-8') as f:
        ls_lR_no_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-no-stat-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_no_stat_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-no-stat-streaming.json'), 'r', encoding='utf-8') as f:
        ls_lR_no_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-no-stat-long-iso-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_no_stat_long_iso_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-arrows.out'), 'r', encoding='utf-8') as f:
        ls_l_arrows = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-arrows-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_arrows_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-empty-first-dirs.out'), 'r', encoding='utf-8') as f:
        ls_l_empty_first_dirs = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-empty-first-dirs-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_empty_first_dirs_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-osx-l-entry-like-empty-dirnames.out'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_empty_dirnames = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-osx-l-entry-like-empty-dirnames-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_empty_dirnames_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date.out'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date-long-iso-streaming.json'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date_long_iso_streaming_json = json.loads(f.read())

    # real output without the owner or the group column: GNU coreutils 9.7 (-lg,
    # -lo, -lgo, -lG is the same as -lo, with long-iso and full-iso dates, and
    # devices), BusyBox 1.38.0 (-lg), uutils coreutils 0.2.2 (-o, -lgh), and
    # macOS 26.7.3 (-lo and -lg)
    missing_column_listings = {
        'gnu -lg': (
            'total 312\n'
            '-rw-r--r--. 1 root      3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x. 2 root      6 Dec 29 21:32 dir with spaces\n'
            'lrwxrwxrwx. 1 root      5 Dec 29 21:32 link.txt -> a.txt\n'
            '-rw-r--r--. 1 root      0 Mar  4  2020 old.txt\n'
        ),
        'gnu -lo': (
            '/w:\n'
            'total 312\n'
            '-rw-r--r--. 1 joeuser      3 Dec 28 19:27 a.txt\n'
            '-rw-r--r--. 1 joeuser   5000 Dec 28 19:27 b.bin\n'
            'drwxr-xr-x. 2 root    196608 Dec 29 21:32 big\n'
        ),
        'gnu -lo old file': '-rw-r--r--. 1 joeuser      0 Mar  4  2020 old.txt\n',
        'gnu -lgo': (
            'total 312\n'
            '-rw-r--r--. 1      3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x. 2      6 Dec 29 21:32 dir with spaces\n'
        ),
        'gnu -lg long-iso': (
            'total 312\n'
            '-rw-r--r--. 1 root      3 2026-12-28 19:27 a.txt\n'
            'drwxr-xr-x. 2 root      6 2026-12-29 21:32 dir with spaces\n'
        ),
        'gnu -lo full-iso': (
            'total 312\n'
            '-rw-r--r--. 1 joeuser      3 2026-12-28 19:27:00.000000000 +0000 a.txt\n'
            'drwxr-xr-x. 2 root         6 2026-12-29 21:32:35.921165449 +0000 dir with spaces\n'
        ),
        'gnu -lg devices': (
            'crw-rw-rw-. 1 nogroup 1, 3 Jul 25 00:00 /dev/null\n'
            'crw-rw-rw-. 1 nogroup 1, 5 Jul 25 00:00 /dev/zero\n'
        ),
        'busybox -lg': (
            'total 312\n'
            '-rw-r--r--    1 root             3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x    2 root             6 Dec 29 21:30 dir with spaces\n'
            '-rw-r--r--    1 root             0 Mar  4  2020 old.txt\n'
        ),
        'busybox -lg devices': 'crw-rw-rw-    1 nobody      1,   3 Jul 25 00:00 /dev/null\n',
        'uutils -o': (
            'total 312\n'
            '-rw-r--r--+ 1 joeuser      3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x+ 2 root    196608 Dec 29 21:31 big\n'
        ),
        'uutils -lgh': (
            'total 312K\n'
            '-rw-r--r--+ 1 root    3 Dec 28 19:27 a.txt\n'
            '-rw-r--r--+ 1 root 4.9K Dec 28 19:27 b.bin\n'
        ),
        'macos -lo': (
            'total 128\n'
            '-rw-r--r--  2 joeuser    2 Dec 29 10:44 a.txt\n'
            'lrwxr-xr-x  1 joeuser    5 Dec 29 10:44 link -> a.txt\n'
            '-rw-r--r--  1 joeuser    0 Jan  2  2015 old.txt\n'
        ),
        'macos -lg': (
            'total 128\n'
            '-rw-r--r--  2 staff    2 Dec 29 10:44 a.txt\n'
            'drwxr-xr-x  3 staff   96 Dec 29 10:44 sub\n'
        )
    }

    def test_ls_s_empty_dir(self):
        """
        Test plain 'ls' on an empty directory
        """
        self.assertEqual(list(jc.parsers.ls_s.parse([], quiet=True)), [])

    def test_ls_s_centos_7_7_raise_exception(self):
        """
        Test plain 'ls /' on Centos 7.7 (raises ParseError)
        """
        g = jc.parsers.ls_s.parse(self.centos_7_7_ls.splitlines(), quiet=True)
        with self.assertRaises(ParseError):
            list(g)

    def test_ls_s_al_centos_7_7(self):
        """
        Test 'ls -al /' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.centos_7_7_ls_al.splitlines(), quiet=True)), self.centos_7_7_ls_al_streaming_json)

    def test_ls_s_al_ubuntu_18_4(self):
        """
        Test 'ls -al /' on Ubuntu 18.4
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ubuntu_18_4_ls_al.splitlines(), quiet=True)), self.ubuntu_18_4_ls_al_streaming_json)

    def test_ls_s_al_osx_10_14_6(self):
        """
        Test 'ls -al /' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.osx_10_14_6_ls_al.splitlines(), quiet=True)), self.osx_10_14_6_ls_al_streaming_json)

    def test_ls_s_alh_centos_7_7(self):
        """
        Test 'ls -alh /' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.centos_7_7_ls_alh.splitlines(), quiet=True)), self.centos_7_7_ls_alh_streaming_json)

    def test_ls_s_alh_ubuntu_18_4(self):
        """
        Test 'ls -alh /' on Ubuntu 18.4
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ubuntu_18_4_ls_alh.splitlines(), quiet=True)), self.ubuntu_18_4_ls_alh_streaming_json)

    def test_ls_s_alh_osx_10_14_6(self):
        """
        Test 'ls -alh /' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.osx_10_14_6_ls_alh.splitlines(), quiet=True)), self.osx_10_14_6_ls_alh_streaming_json)

    def test_ls_s_alR_centos_7_7(self):
        """
        Test 'ls -alR /usr' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.centos_7_7_ls_alR.splitlines(), quiet=True)), self.centos_7_7_ls_alR_streaming_json)

    def test_ls_s_alR_ubuntu_18_4(self):
        """
        Test 'ls -alR /usr' on Ubuntu 18.4
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ubuntu_18_4_ls_alR.splitlines(), quiet=True)), self.ubuntu_18_4_ls_alR_streaming_json)

    def test_ls_s_alR_osx_10_14_6(self):
        """
        Test 'ls -alR /usr' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.osx_10_14_6_ls_alR.splitlines(), quiet=True)), self.osx_10_14_6_ls_alR_streaming_json)

    def test_ls_s_lR_empty_folder_osx_10_14_6(self):
        """
        Test 'ls -lR' for empty directories on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.osx_10_14_6_ls_lR_empty_folder.splitlines(), quiet=True)), self.osx_10_14_6_ls_lR_empty_folder_streaming_json)

    def test_ls_s_l_iso_ubuntu_18_4(self):
        """
        Test 'ls -l --time-style=full-iso' for files with convertible dates on Ubuntu 18.4
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ubuntu_18_4_ls_l_iso.splitlines(), quiet=True)), self.ubuntu_18_4_ls_l_iso_streaming_json)

    def test_ls_s_l_devices(self):
        """
        Test 'ls -l' on block and character device entries (e.g. /dev),
        which report major/minor numbers instead of a size.
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_devices.splitlines(), quiet=True)), self.ls_l_devices_streaming_json)

    def test_ls_s_l_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso', whose date field is 2 tokens
        wide instead of the default/full-iso 3.
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_long_iso.splitlines(), quiet=True)), self.ls_l_long_iso_streaming_json)

    def test_ls_s_l_entry_like_dirnames(self):
        """
        Test 'ls -l -- *' where some directory names look like 'ls -l'
        entry lines or a 'total' line, and a filename ends in ':'. The
        'name:' headers are only recognized by position (first line or
        after a blank line, and followed by a 'total' line).
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_entry_like_dirnames.splitlines(), quiet=True)), self.ls_l_entry_like_dirnames_streaming_json)

    def test_ls_s_l_newline_structure_like_names(self):
        """
        Test 'ls -l' (without -b) with filenames containing a newline
        followed by text that looks like a 'total' line or a 'name:'
        header. The continuation lines are reported as parsing errors
        and do not set a parent.
        """
        result = list(jc.parsers.ls_s.parse(self.ls_l_newline_structure_like_names.splitlines(), quiet=True, ignore_exceptions=True))
        self.assertEqual([x['_jc_meta']['success'] for x in result], [True, True, False, True, False, True])
        self.assertEqual(result[2]['_jc_meta']['line'], 'total 1')
        self.assertEqual(result[4]['_jc_meta']['line'], 'alpha:')
        self.assertFalse(any('parent' in x for x in result))

    def test_ls_s_l_newline_structure_like_names_raise_exception(self):
        """
        Test 'ls -l' (without -b) with filenames containing a newline
        followed by text that looks like a 'total' line (raises ParseError)
        """
        g = jc.parsers.ls_s.parse(self.ls_l_newline_structure_like_names.splitlines(), quiet=True)
        with self.assertRaises(ParseError):
            list(g)

    def test_ls_s_l_total_units(self):
        """
        Test 'ls -l' 'total' lines with a unit, decimal point, or digit
        grouping (e.g. -h, --si, --block-size=MiB), with and without line
        endings
        """
        for total in ('total 4.0K', 'total 13k', 'total 12MiB', 'total 1,234,567'):
            for ending in ('', '\n', '\r\n'):
                data = ['d:' + ending, total + ending, '-rw-r--r-- 1 u g 0 Jan  1 10:00 a' + ending]
                result = list(jc.parsers.ls_s.parse(data, raw=True, quiet=True))
                self.assertEqual([(r['filename'], r['parent']) for r in result], [('a', 'd')])

    def test_ls_s_total_like_name(self):
        """
        Test that a line that only starts like a 'total' line is not
        skipped as one (raises ParseError)
        """
        for data in (['total 1.php'], ['total 1.php\n', '-rw-r--r-- 1 u g 0 Jan  1 10:00 a\n']):
            with self.assertRaises(ParseError):
                list(jc.parsers.ls_s.parse(data, quiet=True))

    def test_ls_s_l_entry_like_dirname_crlf(self):
        """
        Test a directory header that looks like an entry line and is
        followed by a 'total' line, with CRLF line endings
        """
        data = ['-rw-r--r-- 1 u g 0 Jan  1 10:00 d:\r\n', 'total 4.0K\r\n', '-rw-r--r-- 1 u g 0 Jan  1 10:00 a\r\n']
        result = list(jc.parsers.ls_s.parse(data, raw=True, quiet=True))
        self.assertEqual([(r['filename'], r['parent']) for r in result], [('a', '-rw-r--r-- 1 u g 0 Jan  1 10:00 d')])

    def test_ls_s_lazy(self):
        """
        Test that records are yielded while input is still being read
        (at most one line of lookahead)
        """
        lines = self.ls_l_entry_like_dirnames.splitlines()
        consumed = []

        def line_gen():
            for i, line in enumerate(lines):
                consumed.append(i)
                yield line

        g = jc.parsers.ls_s.parse(line_gen(), quiet=True)
        first = next(g)
        self.assertEqual(first['filename'], 'notes:')
        self.assertEqual(consumed[-1], 1)
        second = next(g)
        self.assertEqual(second['filename'], 'run.sh')
        self.assertEqual(consumed[-1], 5)

    def test_ls_s_lR_empty_folders_osx_layout(self):
        """
        Test macOS 'ls -lR' layout with several empty directories in a row (no 'total' lines)
        """
        data = 'total 8\ndrwxr-xr-x  2 u  staff   64 Jan  3 14:46 a\ndrwxr-xr-x  2 u  staff   64 Jan  3 14:46 b\n-rw-r--r--  1 u  staff  400 Jan  3 14:46 id_rsa.pub\n\n./a:\n\n./b:\n\n./c:\ntotal 8\n-rw-r--r--  1 u  staff  12 Jan  3 14:46 notes\n\n./d:\n'
        result = list(jc.parsers.ls_s.parse(data.split('\n'), raw=True, quiet=True))
        self.assertEqual([r['filename'] for r in result], ['a', 'b', 'id_rsa.pub', 'notes'])
        self.assertEqual([r.get('parent') for r in result], [None, None, None, './c'])

    def test_ls_s_lR_spaces(self):
        """
        Test 'ls -lR' with filenames and a directory name that start or end with whitespace
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_lR_spaces.splitlines(), quiet=True)), self.ls_lR_spaces_streaming_json)

    def test_ls_s_lR_spaces_names(self):
        """
        Test that leading, trailing, repeated, and whitespace-only filenames are kept as printed
        """
        result = list(jc.parsers.ls_s.parse(self.ls_lR_spaces.splitlines(), raw=True, quiet=True))
        self.assertEqual([r['filename'] for r in result], ['  ', ' lead', ' sub ', 'co:lon', 'plain', 'trail ', 'two  sp', '\xa0nbsp', '\xfcn\xef', 'x '])
        self.assertEqual(result[-1]['parent'], './ sub ')
        self.assertEqual(result[0]['date'], 'Oct 1 12:00')

    def test_ls_s_l_spaces_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso' with filenames that start or end with whitespace
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_spaces_long_iso.splitlines(), quiet=True)), self.ls_l_spaces_long_iso_streaming_json)

    def test_ls_s_l_device_leading_space(self):
        """
        Test a device entry whose filename starts with a space, with the line ending kept
        """
        result = list(jc.parsers.ls_s.parse(['crw-rw-rw- 1 root root 1, 3 Sep 16 08:00  null\n'], quiet=True))
        self.assertEqual(result, [{'filename': ' null', 'flags': 'crw-rw-rw-', 'links': 1, 'owner': 'root', 'group': 'root', 'major_number': 1, 'minor_number': 3, 'date': 'Sep 16 08:00'}])

    def test_ls_s_l_trailing_space_crlf(self):
        """
        Test that only the line ending is removed from a filename that ends with spaces
        """
        result = list(jc.parsers.ls_s.parse(['-rw-r--r-- 1 u g 0 Oct  1 12:00 trail  \r\n'], raw=True, quiet=True))
        self.assertEqual(result[0]['filename'], 'trail  ')
        self.assertEqual(result[0]['date'], 'Oct 1 12:00')

    def test_ls_s_lR_no_stat(self):
        """
        Test 'ls -lR' with entries in a directory that can be read but not searched
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_lR_no_stat.splitlines(), quiet=True)), self.ls_lR_no_stat_streaming_json)

    def test_ls_s_lR_no_stat_names(self):
        """
        Test that entries ls cannot stat are separate entries with null fields
        """
        result = list(jc.parsers.ls_s.parse(self.ls_lR_no_stat.splitlines(), raw=True, quiet=True))
        self.assertEqual([(r['parent'], r['filename']) for r in result], [('.', 'locked'), ('.', 'open'), ('./locked', 'afile'), ('./locked', 'alink'), ('./locked', 'fifo'), ('./locked', 'sub'), ('./locked', 'two  sp'), ('./open', 'zfile')])
        self.assertEqual(result[3], {'filename': 'alink', 'parent': './locked', 'flags': 'l?????????', 'links': None, 'owner': None, 'group': None, 'size': None, 'date': None})

    def test_ls_s_l_no_stat_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso' where the first entries cannot be stat'ed
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_no_stat_long_iso.splitlines(), quiet=True)), self.ls_l_no_stat_long_iso_streaming_json)

    def test_ls_s_l_no_stat_device(self):
        """
        Test a character device entry that cannot be stat'ed
        """
        result = list(jc.parsers.ls_s.parse(['c????????? ? ? ? ?            ? tty0'], quiet=True))
        self.assertEqual(result, [{'filename': 'tty0', 'flags': 'c?????????', 'links': None, 'owner': None, 'group': None, 'size': None, 'date': None}])

    def test_ls_s_l_arrows(self):
        """
        Test 'ls -l' with ' -> ' in the names of files, directories, and symbolic links
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_arrows.splitlines(), quiet=True)), self.ls_l_arrows_streaming_json)

    def test_ls_s_l_arrows_link_to(self):
        """
        Test that only symbolic links get link_to, split at the first ' -> '
        """
        result = list(jc.parsers.ls_s.parse(self.ls_l_arrows.splitlines(), raw=True, quiet=True))
        self.assertEqual([(r['filename'], r.get('link_to')) for r in result], [('arrowtarget', 'a -> b'), ('deploy.key', None), ('deploy.key -> old', None), ('dir -> y', None), ('lnk', 'x -> target'), ('normallnk', 'tgt')])
        self.assertEqual(result[2]['flags'], '-rw-r--r--.')

    def test_ls_s_l_empty_first_dirs(self):
        """
        Test 'ls -l dir1 dir2 ...' where the first directories are empty
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_empty_first_dirs.splitlines(), quiet=True)), self.ls_l_empty_first_dirs_streaming_json)

    def test_ls_s_l_entry_like_empty_dirnames(self):
        """
        Test 'ls -l -- *' in the macOS layout (no 'total' line for an
        empty directory) where the names of empty directories look like
        'ls -l' entry lines. Their headers are not entries of the
        directory listed before them.
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_entry_like_empty_dirnames.splitlines(), quiet=True)), self.ls_l_entry_like_empty_dirnames_streaming_json)

    def test_ls_s_l_entry_like_empty_dirnames_line_endings(self):
        """
        Test the same listing with the line endings kept, as read from STDIN
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_entry_like_empty_dirnames.splitlines(True), quiet=True)), self.ls_l_entry_like_empty_dirnames_streaming_json)

    def test_ls_s_l_entry_like_filename_first_line(self):
        """
        Test 'ls -l' on a file whose name ends in ':' followed by a
        directory. The first line is an entry, not a directory header.
        """
        data = '-rw-r--r--  1 root  wheel  0 Oct 21 07:24 notes:\n\nalpha:\n\nzeta:\ntotal 0\n-rw-r--r--  1 root  wheel  0 Oct 21 07:24 notes.txt\n'
        result = list(jc.parsers.ls_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual([(r.get('parent'), r['filename']) for r in result], [(None, 'notes:'), ('zeta', 'notes.txt')])

    def test_ls_s_l_seconds_date(self):
        """
        Test 'ls -l' with times that ls cannot convert to a date and prints as a number of seconds
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_seconds_date.splitlines(), quiet=True)), self.ls_l_seconds_date_streaming_json)

    def test_ls_s_l_seconds_date_names(self):
        """
        Test that a date printed as a number of seconds does not take words from the filename
        """
        result = list(jc.parsers.ls_s.parse(self.ls_l_seconds_date.splitlines(), raw=True, quiet=True))
        self.assertEqual([(r['filename'], r.get('link_to'), r['date']) for r in result], [('a b report.txt', None, '9223372036854775807'), ('k', '/etc/passwd', '9223372036854775807'), ('null', None, '9223372036854775807'), ('old notes', None, '-9223372036854775808'), ('report.txt', None, 'Oct 1 12:00'), ('run.sh', None, '9223372036854775807')])

    def test_ls_s_l_seconds_date_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso' where the date of the first entry is a number of seconds
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_l_seconds_date_long_iso.splitlines(), quiet=True)), self.ls_l_seconds_date_long_iso_streaming_json)

    def test_ls_s_l_seconds_date_full_iso_device(self):
        """
        Test a character device entry of 'ls -l --time-style=full-iso' with a date printed as a number of seconds
        """
        result = list(jc.parsers.ls_s.parse(['crw-r--r-- 1 root root 1, 3                -9223372036854775808 two  sp'], quiet=True))
        self.assertEqual(result, [{'filename': 'two  sp', 'flags': 'crw-r--r--', 'links': 1, 'owner': 'root', 'group': 'root', 'major_number': 1, 'minor_number': 3, 'date': '-9223372036854775808', 'epoch': None, 'epoch_utc': None}])

    def test_ls_s_l_long_iso_year_not_four_digits(self):
        """
        Test 'ls -l --time-style=long-iso' where the first entry's year is not four digits
        """
        data = 'total 0\n-rw-r--r-- 1 u g 0 11476-08-14 10:00 a b\n-rw-r--r-- 1 u g 0 -002-12-31 10:00 c d\n-rw-r--r-- 1 u g 0 2024-01-01 10:00 e f\n'
        result = list(jc.parsers.ls_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual([(r['date'], r['filename']) for r in result], [('11476-08-14 10:00', 'a b'), ('-002-12-31 10:00', 'c d'), ('2024-01-01 10:00', 'e f')])

    def test_ls_s_macos_attribute_fields(self):
        """
        Test the fields for the lines `ls -lhe@` prints below an entry on macOS
        """
        data = (
            'total 0\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 both\n'
            '\tcom.example.color\t   4B \n'
            '\tcom.example.longer\t 1.5K \n'
            ' 0: group:everyone deny delete\n'
            ' 1: user:joe inherited allow read,write\n'
            '-rw-r--r--+ 1 joe  wheel     0B Dec 24 01:10 list\n'
            ' 0: group:everyone deny delete\n'
            '-rw-r--r--  1 joe  wheel     0B Dec 24 01:10 none\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 plain\n'
            '\tcom.example.plain\t1500 \n'
        )
        both, acl_only, none, plain = list(jc.parsers.ls_s.parse(data.splitlines(True), quiet=True))
        self.assertEqual(both['filename'], 'both')
        self.assertEqual(both['extended_attributes'], [
            {'name': 'com.example.color', 'size': 4, 'size_bytes': 4},
            {'name': 'com.example.longer', 'size': 1, 'size_bytes': 1536}
        ])
        self.assertEqual(both['acl'], ['group:everyone deny delete', 'user:joe inherited allow read,write'])
        self.assertEqual(acl_only['acl'], ['group:everyone deny delete'])
        self.assertNotIn('extended_attributes', acl_only)
        self.assertNotIn('extended_attributes', none)
        self.assertNotIn('acl', none)
        self.assertEqual(plain['extended_attributes'], [{'name': 'com.example.plain', 'size': 1500}])

        raw = list(jc.parsers.ls_s.parse(data.splitlines(True), raw=True, quiet=True))
        self.assertEqual(raw[0]['extended_attributes'][1], {'name': 'com.example.longer', 'size': '1.5K'})

    def test_ls_s_macos_attribute_lines(self):
        """
        Test that the lines `ls -lRhe@` prints below an entry on macOS are not entries
        """
        data = (
            'total 0\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 acl file\n'
            '\tcom.example.color\t   4B \n'
            '\tcom.example.longer\t 1.2K \n'
            ' 0: group:everyone deny delete\n'
            ' 1: group:everyone allow read\n'
            '-rw-r--r--+ 1 joe  wheel     0B Dec 24 01:10 attr\n'
            ' 0: group:everyone deny delete\n'
            'drwxr-xr-x  3 joe  wheel    96B Dec 24 01:10 d\n'
            '\n'
            './d:\n'
            'total 0\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 in\n'
            '\tcom.b\t   2B \n'
        )
        result = list(jc.parsers.ls_s.parse(data.splitlines(True), quiet=True))
        self.assertEqual([(r['filename'], r.get('parent')) for r in result], [('acl file', None), ('attr', None), ('d', None), ('in', './d')])

    def test_ls_s_l_darwin_file_flags(self):
        """
        Test the file flags column of 'ls -lO' on macOS
        """
        data = (
            'total 10\n'
            'drwxrwxr-x  61 root  admin  sunlnk                 1952 Dec 22 23:53 Applications\n'
            '-rwxr-xr-x@  1 root  wheel  restricted,compressed 84032 Nov  6 10:42 true\n'
            '-rw-r--r--   1 user  staff  -                         0 Dec 23 19:14 a file\n'
        )
        expected = [
            ('Applications', ['sunlnk'], 1952, 'Dec 22 23:53'),
            ('true', ['restricted', 'compressed'], 84032, 'Nov 6 10:42'),
            ('a file', [], 0, 'Dec 23 19:14')
        ]
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(e['filename'], e['file_flags'], e['size'], e['date']) for e in output], expected)

        output = list(jc.parsers.ls_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual([e['file_flags'] for e in output], ['sunlnk', 'restricted,compressed', '-'])

    def test_ls_s_l_darwin_single_device_number(self):
        """
        Test device entries of 'ls -l' on macOS, which prints the device number as one hex value (or 0)
        """
        data = (
            'crw-rw-rw-  1 root  wheel  0x3000002 Dec 23 19:14 /dev/null\n'
            'crw--w----  1 root  tty    0 Dec 23 19:14 /dev/console\n'
            'crw-rw-rw-  1 root  wheel  -  0x3000003 Dec 23 19:14 /dev/zero\n'
            'crw-rw-rw-  1 root  wheel    9,   1 Dec 23 19:14 /dev/example\n'
            'brw-rw----  1 root  disk     0,   0 Dec 23 19:14 /dev/example0\n'
        )
        expected = [
            ('/dev/null', 3, 2, 'Dec 23 19:14'),
            ('/dev/console', 0, 0, 'Dec 23 19:14'),
            ('/dev/zero', 3, 3, 'Dec 23 19:14'),
            ('/dev/example', 9, 1, 'Dec 23 19:14'),
            ('/dev/example0', 0, 0, 'Dec 23 19:14')
        ]
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(e['filename'], e['major_number'], e['minor_number'], e['date']) for e in output], expected)

    def test_ls_s_l_darwin_full_time(self):
        """
        Test the full date of 'ls -lT' on macOS and BSD
        """
        data = (
            'total 24\n'
            '-rw-r--r--@ 1 user  staff  9000 Dec 26 05:20:00 2020 a file\n'
            '-rw-r--r--  1 user  staff     1  6 Dec 05:20:00 2020 notes.txt\n'
            'lrwxr-xr-x  1 user  staff     6 Jan  5 15:04:05 2024 link -> a file\n'
            '-rw-r--r--  1 user  staff     0 Jan  1 00:00:00 2000   2020\n'
            '-rw-r--r--  1 user  staff  -  0 Feb 29 23:59:59 2024 flags\n'
            'crw-rw-rw-  1 root  wheel  0x3000002 Dec 23 19:14:01 2026 /dev/null\n'
        )
        expected = [
            ('a file', 'Dec 26 05:20:00 2020', 1608988800),
            ('notes.txt', '6 Dec 05:20:00 2020', 1607260800),
            ('link', 'Jan 5 15:04:05 2024', 1704495845),
            ('  2020', 'Jan 1 00:00:00 2000', 946713600),
            ('flags', 'Feb 29 23:59:59 2024', 1709279999),
            ('/dev/null', 'Dec 23 19:14:01 2026', 1798082041)
        ]
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(e['filename'], e['date'], e['epoch']) for e in output], expected)
        self.assertTrue(all(e['epoch_utc'] is None for e in output))

    def test_ls_s_l_day_first_dates(self):
        """
        Test dates with the day before the month (e.g. en_GB on macOS). They
        have no epoch, and are not passed to the slow timestamp conversion
        """
        data = (
            'total 24\n'
            '-rw-r--r--  1 user  staff  9000  6 Dec 05:20 a file\n'
            '-rw-r--r--  1 user  staff     1 26 Dec  2020 notes.txt\n'
            '-rw-r--r--  1 user  staff     0  1 Jan 00:00 2020\n'
        )
        expected = [
            ('a file', '6 Dec 05:20', None, None),
            ('notes.txt', '26 Dec 2020', None, None),
            ('2020', '1 Jan 00:00', None, None)
        ]
        with mock.patch('jc.utils.timestamp') as timestamp:
            output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(e['filename'], e['date'], e['epoch'], e['epoch_utc']) for e in output], expected)
        timestamp.assert_not_called()

    def test_ls_s_l_filename_like_year(self):
        """
        Test that a filename like a year is not read as part of the date
        """
        data = (
            '-rw-r--r-- 1 user staff 0 Dec 26 05:20 2020\n'
            '-rw-r--r-- 1 user staff 0 Dec 26  2020 2021\n'
        )
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(e['filename'], e['date']) for e in output], [('2020', 'Dec 26 05:20'), ('2021', 'Dec 26 2020')])
        self.assertNotIn('epoch', output[0])

    def test_ls_s_lhR_freebsd(self):
        """
        Test 'ls -lhR' on FreeBSD, which prints a space before the unit of
        the 'total' lines
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_freebsd_lhR.splitlines(), quiet=True)), self.ls_freebsd_lhR_json)

    def test_ls_s_lh_busybox(self):
        """
        Test 'ls -lh' and 'ls -lhR' of BusyBox (e.g. on Alpine), which pads
        the value of the 'total' lines with spaces
        """
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_busybox_lh.splitlines(), quiet=True)), self.ls_busybox_lh_json)
        self.assertEqual(list(jc.parsers.ls_s.parse(self.ls_busybox_lhR.splitlines(), quiet=True)), self.ls_busybox_lhR_json)

    def test_ls_s_l_size_bytes(self):
        """
        Test sizes with a unit, as printed with -h, --si and --block-size.
        There is no 'size_bytes' field for a size without a unit
        """
        sizes = [
            ('1.5K', 1, 1536), ('2.9M', 2, 3040870), ('5.0G', 5, 5368709120), ('1,5K', 15, 1536),
            ('0B', 0, 0), ('88B', 88, 88), ('1.6k', 1, 1600), ('3MiB', 3, 3145728), ('3000kB', 3000, 3000000),
            ('88', 88, None), ('3,010,560', 3010560, None)
        ]
        data = 'total 12\n' + ''.join(f'-rw-r--r-- 1 joe joe {size} Dec 24 12:00 a\n' for size, _, _ in sizes)
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(e['size'], e.get('size_bytes')) for e in output], [(size, size_bytes) for _, size, size_bytes in sizes])

    def test_ls_s_l_missing_owner_or_group_column(self):
        """
        Test long listings without the owner or the group column (e.g. 'ls
        -g' or 'ls -o'), which raise a ParseError instead of shifting fields,
        on every entry line with ignore_exceptions
        """
        for name, data in self.missing_column_listings.items():
            with self.subTest(name):
                with self.assertRaisesRegex(ParseError, 'owner and group columns'):
                    list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))

                output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True, ignore_exceptions=True))
                self.assertTrue(output)
                self.assertTrue(all('owner and group columns' in e['_jc_meta']['error'] for e in output))

    def test_ls_s_lZ(self):
        """
        Test the security context column of 'ls -lZ' (coreutils 9.4 on Ubuntu 24.04, which
        has no SELinux, and an SELinux context), and an entry that can't be stat'ed
        """
        data = (
            'total 8\n'
            'crw-rw-rw- 1 root root ?   1, 3 Dec 27 02:13 null\n'
            '-rw-r--r-- 1 root root ? 2.9K Dec 30 19:23 passwd\n'
            '-rw-r--r--. 1 root root unconfined_u:object_r:user_home_t:s0:c1,c2 81 Dec 30 19:01 my file\n'
            '-????????? ? ? ? ? ?            ? ? x\n'
        )
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        fields = ('filename', 'group', 'security_context', 'size', 'major_number', 'date')
        self.assertEqual([tuple(e.get(key) for key in fields) for e in output], [
            ('null', 'root', None, None, 1, 'Dec 27 02:13'),
            ('passwd', 'root', None, 2, None, 'Dec 30 19:23'),
            ('my file', 'root', 'unconfined_u:object_r:user_home_t:s0:c1,c2', 81, None, 'Dec 30 19:01'),
            ('? x', None, None, None, None, None)
        ])
        self.assertTrue(all('security_context' in e for e in output))

        # without -Z
        data = 'total 0\n-????????? ? ? ? ?            ? ? x\n-rw-r--r-- 1 root root 81 Dec 30 19:01 a:b:c 1\n'
        output = list(jc.parsers.ls_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([e['filename'] for e in output], ['? x', 'a:b:c 1'])
        self.assertFalse(any('security_context' in e for e in output))


if __name__ == '__main__':
    unittest.main()
