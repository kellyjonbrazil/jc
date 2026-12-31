import os
import json
import unittest
import io
import contextlib
from unittest import mock
from jc.exceptions import ParseError
import jc.parsers.stat_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


# To create streaming output use:
# $ cat stat.out | jc --stat-s | jello -c > stat-streaming.json


class MyTests(unittest.TestCase):

    BSD_OWNER_LINE = ('16777221 73839387 -rw-r--r-- 1 jdoe CORP\\Domain Users 0 307 "May 22 16:15:02 2020" '
                      '"Mar 11 13:47:39 2020" "Mar 11 13:47:39 2020" "Mar 11 13:47:39 2020" 4096 8 0 airport-I.json\n')
    BSD_RAW_LINE = '16777220 8619420 0100644 1 501 20 0 307 1590189302 1583959659 1583959659 1583959659 4096 8 0 my  file.txt\n'

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/stat.out'), 'r', encoding='utf-8') as f:
        centos_7_7_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/stat.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/stat.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.6/stat-x.out'), 'r', encoding='utf-8') as f:
        osx_26_6_stat_x = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.6/stat-x.json'), 'r', encoding='utf-8') as f:
        osx_26_6_stat_x_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/stat-filename-with-spaces.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_stat_filename_with_spaces = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/stat.out'), 'r', encoding='utf-8') as f:
        freebsd12_stat = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/stat-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/stat-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/stat-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/stat-filename-with-spaces-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_stat_filename_with_spaces_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/stat-streaming.json'), 'r', encoding='utf-8') as f:
        freebsd12_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/stat-linux-arrows.out'), 'r', encoding='utf-8') as f:
        generic_stat_linux_arrows = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/stat-linux-arrows-streaming.json'), 'r', encoding='utf-8') as f:
        generic_stat_linux_arrows_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/stat-linux-uutils.out'), 'r', encoding='utf-8') as f:
        generic_stat_linux_uutils = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/stat-linux-uutils-streaming.json'), 'r', encoding='utf-8') as f:
        generic_stat_linux_uutils_streaming_json = json.loads(f.read())

    # real output of 'stat -f . /proc': GNU coreutils 9.4 on Ubuntu 24.04
    file_system_status = (
        '  File: "."\n'
        '    ID: ef7378d1c3397163 Namelen: 255     Type: ext2/ext3\n'
        'Block size: 4096       Fundamental block size: 4096\n'
        'Blocks: Total: 66053021   Free: 61684060   Available: 13394591\n'
        'Inodes: Total: 16777216   Free: 16243727\n'
        '  File: "/proc"\n'
        '    ID: 1500000000 Namelen: 255     Type: proc\n'
        'Block size: 4096       Fundamental block size: 4096\n'
        'Blocks: Total: 0          Free: 0          Available: 0\n'
        'Inodes: Total: 0          Free: 0\n'
    )

    def test_stat_s_nodata(self):
        """
        Test 'stat' with no data
        """
        self.assertEqual(list(jc.parsers.stat_s.parse([], quiet=True)), [])

    def test_stat_s_unparsable(self):
        data = 'unparsable data'
        g = jc.parsers.stat_s.parse(data.splitlines(), quiet=True)
        with self.assertRaises(ParseError):
            list(g)

    def test_stat_s_centos_7_7(self):
        """
        Test 'stat /bin/*' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.centos_7_7_stat.splitlines(), quiet=True)), self.centos_7_7_stat_streaming_json)

    def test_stat_s_ubuntu_18_4(self):
        """
        Test 'stat /bin/*' on Ubuntu 18.4
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.ubuntu_18_4_stat.splitlines(), quiet=True)), self.ubuntu_18_4_stat_streaming_json)

    def test_stat_s_osx_10_14_6(self):
        """
        Test 'stat /bin/*' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.osx_10_14_6_stat.splitlines(), quiet=True)), self.osx_10_14_6_stat_streaming_json)

    def test_stat_s_filename_with_spaces_osx_10_14_6(self):
        """
        Test 'stat' filename with spaces on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.osx_10_14_6_stat_filename_with_spaces.splitlines(), quiet=True)), self.osx_10_14_6_stat_filename_with_spaces_streaming_json)

    def test_stat_s_freebsd12(self):
        """
        Test 'stat /foo/*' on FreeBSD12
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.freebsd12_stat.splitlines(), quiet=True)), self.freebsd12_stat_streaming_json)

    def test_stat_s_arrows(self):
        """
        Test 'stat' with ' -> ' in the names of files, directories, and symbolic links
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.generic_stat_linux_arrows.splitlines(), quiet=True)), self.generic_stat_linux_arrows_streaming_json)

    def test_stat_s_arrows_link_to(self):
        """
        Test that only symbolic links get link_to, split at the first ' -> '
        """
        result = list(jc.parsers.stat_s.parse(self.generic_stat_linux_arrows.splitlines(), raw=True, quiet=True))
        self.assertEqual([(r['file'], r.get('link_to')) for r in result], [('arrowtarget', 'a -> b'), ('deploy.key', None), ('deploy.key -> old', None), ('dir -> y', None), ('lnk', 'x -> target'), ('normallnk', 'tgt')])
        self.assertEqual(result[2]['type'], 'regular empty file')

    def test_stat_s_uutils(self):
        """
        Test 'stat' of uutils coreutils 0.2.2 (Ubuntu 25.10): a '  size:' label and '"name" -> "target"' for symbolic links
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.generic_stat_linux_uutils.splitlines(True), quiet=True)), self.generic_stat_linux_uutils_streaming_json)

        result, err = self._stderr(self.generic_stat_linux_uutils)
        self.assertEqual([(r['file'], r.get('link_to')) for r in result],
                         [('file.txt', None), ('link', 'file.txt'), ('dir', None), ('my file.txt', None),
                          ('my link', 'my file.txt'), ('/dev/null', None)])
        self.assertEqual(err, '')

    def test_stat_s_uutils_link_quotes(self):
        """
        Test that the names of a uutils symbolic link are not unescaped and that GNU names keep their double quotes
        """
        uutils_size = '  size: 6         \tBlocks: 0          IO Block: 4096   symbolic link\n'
        gnu_size = '  Size: 6         \tBlocks: 0          IO Block: 4096   symbolic link\n'
        fields = {'size': '6', 'blocks': '0', 'io_blocks': '4096', 'type': 'symbolic link'}

        data = '  File: "a"b" -> " -> "\n' + uutils_size
        result = list(jc.parsers.stat_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual(result, [dict(file='a"b', link_to=' -> ', **fields)])

        data = '  File: "lnk" -> "f"\n' + gnu_size
        result = list(jc.parsers.stat_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual(result, [dict(file='"lnk"', link_to='"f"', **fields)])

    def test_stat_s_link_quoted(self):
        """
        Test a symbolic link in the quoted format of older 'stat' versions
        """
        data = '  File: \u2018lnk\u2019 -> \u2018a -> b\u2019\n  Size: 6         \tBlocks: 0          IO Block: 4096   symbolic link\n'
        result = list(jc.parsers.stat_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual(result, [{'file': 'lnk', 'link_to': 'a -> b', 'size': '6', 'blocks': '0', 'io_blocks': '4096', 'type': 'symbolic link'}])


    def test_stat_s_bsd_apostrophe(self):
        """
        Test 'stat' on macOS/FreeBSD with an apostrophe and a quote in the file names
        """
        pre = '16777220 161929661 -rw-r--r-- 1 kbrazil staff 0 5 "Aug 13 15:03:52 2021" "Aug 13 14:37:03 2021" "Aug 13 14:37:03 2021" "Aug 13 14:37:03 2021" 4096 8 0 '
        data = [pre + "it's here.txt\n", pre + 'say "hi" \\ x.txt\n', pre + 'a  b.txt\n']
        result = list(jc.parsers.stat_s.parse(data, raw=True, quiet=True))
        self.assertEqual([r['file'] for r in result], ["it's here.txt", 'say "hi" \\ x.txt', 'a  b.txt'])
        self.assertEqual(result[0]['access_time'], 'Aug 13 15:03:52 2021')
        self.assertEqual(result[0]['unix_flags'], '0')

    def test_stat_s_linux_whitespace_file_name(self):
        """
        Test 'stat' on Linux with a file name that is only whitespace
        """
        rest = ('  Size: 0         \tBlocks: 0          IO Block: 4096   regular empty file\n'
                'Device: 801h/2049d\tInode: 12          Links: 1\n'
                'Access: (0644/-rw-r--r--)  Uid: ( 1000/    user)   Gid: ( 1000/    user)\n'
                'Access: 2021-08-13 15:03:52.000000000 -0700\n'
                'Modify: 2021-08-13 15:03:52.000000000 -0700\n'
                'Change: 2021-08-13 15:03:52.000000000 -0700\n'
                ' Birth: -\n')
        data = ("  File: '   '\n" + rest + '  File:    \n' + rest + '  File: ok\n' + rest).splitlines(True)
        result = list(jc.parsers.stat_s.parse(data, raw=True, quiet=True))
        self.assertEqual([r['file'] for r in result], ["'   '", '   ', 'ok'])
        self.assertEqual([r['inode'] for r in result], ['12', '12', '12'])

    def _linux(self, f='x', acc='Access: (0644/-rw-r--r--)  Uid: ( 1000/    user)   Gid: ( 1000/    user)', atime='Access: 2021-08-13 15:03:52.000000000 -0700'):
        return ('  File: ' + f + '\n'
                '  Size: 0         \tBlocks: 0          IO Block: 4096   regular empty file\n'
                'Device: 801h/2049d\tInode: 12          Links: 1\n'
                + acc + '\n' + atime + '\n'
                'Modify: 2021-08-13 15:03:52.000000000 -0700\n'
                'Change: 2021-08-13 15:03:52.000000000 -0700\n'
                ' Birth: -\n')

    def test_stat_s_curly_quotes_one_pair(self):
        """
        Test only one pair of curly quotes is removed from a name
        """
        names = ['\u2018a\u2019', 'deploy.sh\u2019', '\u2018deploy.sh', '\u2018\u2018b\u2019\u2019']
        data = ''.join(self._linux(f=n) for n in names)
        result = list(jc.parsers.stat_s.parse((data).splitlines(True), raw=True, quiet=True))
        self.assertEqual([r['file'] for r in result], ['a', 'deploy.sh\u2019', '\u2018deploy.sh', '\u2018b\u2019'])

    def test_stat_s_owner_names_with_blanks(self):
        """
        Test user and group names that contain blanks
        """
        acc = 'Access: (0644/-rw-r--r--)  Uid: ( 1000/ svc x 0 root)   Gid: ( 1001/sudo users)'
        result = list(jc.parsers.stat_s.parse((self._linux(acc=acc)).splitlines(True), raw=True, quiet=True))
        self.assertEqual((result[0]['uid'], result[0]['user'], result[0]['gid'], result[0]['group']), ('1000', 'svc x 0 root', '1001', 'sudo users'))
        self.assertEqual(result[0]['flags'], '-rw-r--r--')

    def test_stat_s_old_access_time(self):
        """
        Test an access time before the year 2000
        """
        result = list(jc.parsers.stat_s.parse((self._linux(atime='Access: 1996-02-03 04:05:06.000000000 -0700')).splitlines(True), raw=True, quiet=True))
        self.assertEqual(result[0]['access_time'], '1996-02-03 04:05:06.000000000 -0700')

    def test_stat_s_long_word_linear(self):
        """
        Test a long name on a macOS/FreeBSD line is parsed quickly
        """
        name = 'a' * 200000
        line = '1027739696 1155 -rw-r--r-- 1 u g 0 0 "Aug 13 15:03:52 2021" "Aug 13 15:03:52 2021" "Aug 13 15:03:52 2021" "Aug 13 15:03:52 2021" 4096 0 0 ' + name + '\n'
        result = list(jc.parsers.stat_s.parse((line).splitlines(True), raw=True, quiet=True))
        self.assertEqual(result[0]['file'], name)

    def test_stat_s_name_with_newline_keeps_format(self):
        """
        Test a macOS/FreeBSD name that contains a newline and '  File: ' does not switch the format
        """
        row = '1027739696 1155 -rw-r--r-- 1 u g 0 0 "Aug 13 15:03:52 2021" "Aug 13 15:03:52 2021" "Aug 13 15:03:52 2021" "Aug 13 15:03:52 2021" 4096 0 0 '
        data = [row + 'a\n', '  File: helper\n', row + 'b\n']
        result = list(jc.parsers.stat_s.parse(data, raw=True, quiet=True, ignore_exceptions=True))
        self.assertEqual([r.get('file') for r in result], ['a\n  File: helper', 'b'])
        self.assertEqual([r['_jc_meta']['success'] for r in result], [True, True])

    def test_stat_s_bsd_group_name_with_blank(self):
        """
        Test 'stat' on macOS/FreeBSD with a group name that contains a blank and a backslash
        """
        result = list(jc.parsers.stat_s.parse(self.BSD_OWNER_LINE.splitlines(True), raw=True, quiet=True))
        self.assertEqual((result[0]['user'], result[0]['group'], result[0]['file']), ('jdoe', 'CORP\\Domain Users', 'airport-I.json'))
        self.assertEqual((result[0]['rdev'], result[0]['size'], result[0]['access_time'], result[0]['block_size'], result[0]['blocks']),
                         ('0', '307', 'May 22 16:15:02 2020', '4096', '8'))

    def test_stat_s_bsd_raw_format(self):
        """
        Test 'stat -r' on macOS/FreeBSD with a file name that contains blanks
        """
        result = list(jc.parsers.stat_s.parse(self.BSD_RAW_LINE.splitlines(True), quiet=True))
        self.assertEqual((result[0]['file'], result[0]['flags'], result[0]['user'], result[0]['group']), ('my  file.txt', '0100644', '501', '20'))
        self.assertEqual((result[0]['size'], result[0]['access_time'], result[0]['birth_time'], result[0]['block_size'], result[0]['unix_flags']),
                         (307, '1590189302', '1583959659', 4096, '0'))

    def test_stat_s_bsd_unparsable(self):
        """
        Test 'stat' on macOS/FreeBSD with a line that matches no format
        """
        data = ['1 2 not stat data\n', self.BSD_RAW_LINE]
        result = list(jc.parsers.stat_s.parse(data, raw=True, quiet=True, ignore_exceptions=True))
        self.assertEqual([r['_jc_meta']['success'] for r in result], [False, True])
        self.assertEqual(result[0]['_jc_meta']['error'], 'ParseError: Not stat data')
        self.assertEqual(result[1]['file'], 'my  file.txt')

    def _stderr(self, data, quiet=False):
        """Returns the parsed records and the warnings, with whitespace normalized."""
        err = io.StringIO()
        with mock.patch('sys.platform', 'linux'), contextlib.redirect_stderr(err):
            result = list(jc.parsers.stat_s.parse(data.splitlines(True), raw=True, quiet=quiet))
        return result, ' '.join(err.getvalue().split())

    def test_stat_s_filename_newline(self):
        """
        Test 'stat' on Linux with file names that contain a newline (GNU stat 9.10)
        """
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/stat-filename-newline.out'), 'r', encoding='utf-8') as f:
            data = f.read()
        with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/stat-filename-newline-streaming.json'), 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(list(jc.parsers.stat_s.parse(data.splitlines(True), quiet=True)), expected)

        result, err = self._stderr(data)
        self.assertEqual([(r['file'], r.get('link_to')) for r in result],
                         [('lin\nk', 'tar\nget'), ('lnk', 'plain.txt'), ('pay\nroll.csv', None), ('plain.txt', None)])
        self.assertEqual(result[2]['size'], '0')
        self.assertEqual(result[2]['inode'], '142302')
        self.assertEqual(err, 'jc: Warning - item[0]: the file name contains a newline or the output was changed: "lin\\nk" '
                              'jc: Warning - item[2]: the file name contains a newline or the output was changed: "pay\\nroll.csv"')

        result, err = self._stderr(data, quiet=True)
        self.assertEqual(result[2]['file'], 'pay\nroll.csv')
        self.assertEqual(err, '')

    def test_stat_s_filename_newline_blank_line(self):
        """
        Test 'stat' on Linux with a file name that ends with a newline
        """
        result, err = self._stderr(self._linux(f='a\n') + self._linux(f='b'))
        self.assertEqual([r['file'] for r in result], ['a\n', 'b'])
        self.assertEqual(err, 'jc: Warning - item[0]: the file name contains a newline or the output was changed: "a\\n"')

    def test_stat_s_repeated_line_warning(self):
        """
        Test 'stat' on Linux warns about a record with a repeated line and keeps the output
        """
        data = self._linux(f='a') + 'Modify: 2000-01-01 00:00:00.000000000 -0700\n' + self._linux(f='b')
        result, err = self._stderr(data)
        self.assertEqual([r['file'] for r in result], ['a', 'b'])
        self.assertEqual(result[0]['modify_time'], '2000-01-01 00:00:00.000000000 -0700')
        self.assertEqual(err, 'jc: Warning - item[0]: the file name contains a newline or the output was changed: "a"')

    def test_stat_s_missing_line_warning(self):
        """
        Test 'stat' on Linux warns about a record without Size:, Device: and Access: lines
        """
        result, err = self._stderr('  File: a\n' + self._linux(f='b'))
        self.assertEqual(result, [{'file': 'a'}, result[1]])
        self.assertEqual(result[1]['file'], 'b')
        self.assertEqual(err, 'jc: Warning - item[0]: the file name contains a newline or the output was changed: "a"')

    def test_stat_s_bsd_filename_newline(self):
        """
        Test 'stat' on macOS/FreeBSD with a file name that contains newlines
        """
        result, err = self._stderr(self.BSD_RAW_LINE.replace('my  file.txt', 'pay') + 'roll\n.csv\n' + self.BSD_OWNER_LINE)
        self.assertEqual([r['file'] for r in result], ['pay\nroll\n.csv', 'airport-I.json'])
        self.assertEqual(result[0]['unix_flags'], '0')
        self.assertEqual(result[1]['group'], 'CORP\\Domain Users')
        self.assertEqual(err, 'jc: Warning - item[0]: the file name contains a newline or the output was changed: "pay\\nroll\\n.csv"')

    def test_stat_s_bsd_error_line(self):
        """
        Test 'stat' on macOS/FreeBSD with an error message from stat (2>&1) between records: an error record, and the file names are kept
        """
        line = 'stat: missing.txt: stat: No such file or directory'
        data = self.BSD_RAW_LINE + line + '\n' + self.BSD_OWNER_LINE
        result = list(jc.parsers.stat_s.parse(data.splitlines(True), raw=True, quiet=True, ignore_exceptions=True))
        self.assertEqual([r.get('file') for r in result], [None, 'my  file.txt', 'airport-I.json'])
        self.assertEqual(result[0]['_jc_meta']['line'].rstrip('\n'), line)
        self.assertFalse(result[0]['_jc_meta']['success'])

    def test_stat_s_linux_unparsable_line(self):
        """
        Test a line after the Size: line that is not stat data is still an error
        """
        result = list(jc.parsers.stat_s.parse((self._linux(f='a') + 'not stat data\n').splitlines(True), raw=True, quiet=True, ignore_exceptions=True))
        self.assertEqual([r['_jc_meta']['success'] for r in result], [False, True])
        self.assertEqual(result[0]['_jc_meta']['line'], 'not stat data')
        self.assertEqual(result[1]['file'], 'a')

    def test_stat_s_x_osx_26_6(self):
        """
        Test 'stat -x' on macOS 26.6
        """
        self.assertEqual(list(jc.parsers.stat_s.parse(self.osx_26_6_stat_x.splitlines(True), quiet=True)), self.osx_26_6_stat_x_json)

    def test_stat_s_x_quoted_filename(self):
        """
        Test 'stat -x' on macOS removes only the outer quotes from a file name with quotes and a newline
        """
        data = self.osx_26_6_stat_x.replace('"/etc/hosts"', '""a"\nb"')
        self.assertEqual(list(jc.parsers.stat_s.parse(data.splitlines(True), quiet=True))[0]['file'], '"a"\nb')

    def test_stat_s_x_character_device(self):
        """
        Test 'stat -x /dev/null' on macOS, which has a birth time of 0. The raw
        output is used since Windows cannot convert that time to a timestamp
        """
        data = (
            '  File: "/dev/null"\n'
            '  Size: 0            FileType: Character Device\n'
            '  Mode: (0666/crw-rw-rw-)         Uid: (    0/    root)  Gid: (    0/   wheel)\n'
            'Device: 184,14242869   Inode: 342    Links: 1\n'
            'Access: Wed Dec 23 10:22:13 2026\n'
            'Modify: Wed Dec 23 10:22:22 2026\n'
            'Change: Wed Dec 23 10:22:22 2026\n'
            ' Birth: Wed Dec 31 16:00:00 1969\n'
        )
        expected = [{
            'file': '/dev/null', 'size': '0', 'type': 'Character Device', 'access': '0666',
            'flags': 'crw-rw-rw-', 'uid': '0', 'user': 'root', 'gid': '0', 'group': 'wheel',
            'device': '184,14242869', 'inode': '342', 'links': '1',
            'access_time': 'Wed Dec 23 10:22:13 2026', 'modify_time': 'Wed Dec 23 10:22:22 2026',
            'change_time': 'Wed Dec 23 10:22:22 2026', 'birth_time': 'Wed Dec 31 16:00:00 1969'
        }]
        self.assertEqual(list(jc.parsers.stat_s.parse(data.splitlines(True), raw=True, quiet=True)), expected)

    def test_stat_s_x_special_mode(self):
        """
        Test 'stat -x' on macOS with setuid and sticky bits, which are printed twice
        """
        data = (
            '  File: "tool"\n'
            '  Size: 0            FileType: Regular File\n'
            '  Mode: (44755/-rwsr-xr-x)         Uid: (  501/     joe)  Gid: (   20/   staff)\n'
            'Device: 1,15   Inode: 342    Links: 1\n'
            '  File: "tmp"\n'
            '  Size: 64           FileType: Directory\n'
            '  Mode: (11777/drwxrwxrwt)         Uid: (    0/    root)  Gid: (    0/   wheel)\n'
            'Device: 1,15   Inode: 343    Links: 2\n'
        )
        output = list(jc.parsers.stat_s.parse(data.splitlines(True), raw=True, quiet=True))
        self.assertEqual([e['access'] for e in output], ['4755', '1777'])

    def test_stat_s_file_system(self):
        """
        Test 'stat -f', which prints the file system status and raises a ParseError instead of giving the whole record in 'file'
        """
        with self.assertRaisesRegex(ParseError, 'stat -f'):
            list(jc.parsers.stat_s.parse(self.file_system_status.splitlines(), quiet=True))

        output = list(jc.parsers.stat_s.parse(self.file_system_status.splitlines(), quiet=True, ignore_exceptions=True))
        self.assertEqual([entry['_jc_meta']['success'] for entry in output], [False, False])

        # real output for a file name that contains the same text: still a name
        data = (
            '  File: a\n'
            '    ID: 1 Namelen: 255     Type: proc\n'
            '  Size: 0         \tBlocks: 0          IO Block: 4096   regular empty file\n'
            'Device: 254,0\tInode: 755696      Links: 1\n'
            'Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)\n'
            'Access: 2026-12-30 09:43:08.858568961 +0000\n'
            'Modify: 2026-12-30 09:43:08.858568961 +0000\n'
            'Change: 2026-12-30 09:43:08.858568961 +0000\n'
            ' Birth: 2026-12-30 09:43:08.853883673 +0000\n'
        )
        output = list(jc.parsers.stat_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([entry['file'] for entry in output], ['a\n    ID: 1 Namelen: 255     Type: proc'])


if __name__ == '__main__':
    unittest.main()
