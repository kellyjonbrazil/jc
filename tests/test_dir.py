import os
import json
import unittest
import jc.parsers.dir
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-ODTC.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_ODTC = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-ODTC.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_ODTC_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-C.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_C = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-mix.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_mix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-mix.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_mix_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-files.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_files = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-files.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_files_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-dirs.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_dirs = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-dirs.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_dirs_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-S.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_S = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-S.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_S_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-links.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_links = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-links.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_links_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-a-profile.out'),
                'r', encoding='utf-8') as f:
        windows_10_dir_a_profile = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows-10/dir-a-profile.json'),
                'r', encoding='utf-8') as f:
        windows_10_dir_a_profile_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-11/dir-en-IN.out'),
                'r', encoding='utf-8') as f:
        windows_11_dir_en_IN = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-11/dir-AD-Q-X.out'),
                'r', encoding='utf-8') as f:
        windows_11_dir_AD_Q_X = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-11/dir-en-IN.json'),
                'r', encoding='utf-8') as f:
        windows_11_dir_en_IN_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-11/dir-AD-Q-X.json'),
                'r', encoding='utf-8') as f:
        windows_11_dir_AD_Q_X_json = json.loads(f.read())


    def test_dir_error(self):
        self.assertEqual(jc.parsers.dir.parse("Access is denied.", quiet=True), [])

    def test_dir_empty(self):
        self.assertEqual(jc.parsers.dir.parse("", quiet=True), [])

    def test_dir_windows_10(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir, quiet=True),
                         self.windows_10_dir_json)

    def test_dir_windows_10_ODTC(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_ODTC, quiet=True),
                         self.windows_10_dir_ODTC_json)

    def test_dir_windows_10_C(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_C, quiet=True),
                         self.windows_10_dir_json)

    def test_dir_windows_10_mix(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_mix, quiet=True),
                         self.windows_10_dir_mix_json)

    def test_dir_windows_10_files(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_files, quiet=True),
                         self.windows_10_dir_files_json)

    def test_dir_windows_10_dirs(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_dirs, quiet=True),
                         self.windows_10_dir_dirs_json)

    def test_dir_windows_10_S(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_S, quiet=True),
                         self.windows_10_dir_S_json)

    def test_dir_windows_10_links(self):
        self.assertEqual(jc.parsers.dir.parse(self.windows_10_dir_links, quiet=True),
                         self.windows_10_dir_links_json)

    def test_dir_windows_a_profile(self):
        """
        Test 'dir /a C:\\Users\\<user>' (real output with the profile's junctions)
        """
        result = jc.parsers.dir.parse(self.windows_10_dir_a_profile, quiet=True)
        self.assertEqual(result, self.windows_10_dir_a_profile_json)

        # dir counts the junctions in its "Dir(s)" total
        self.assertEqual(sum(1 for x in result if x['dir']), 26)
        cookies = [x for x in result if x['filename'] == 'Cookies'][0]
        self.assertEqual(cookies['link_to'], 'C:\\Users\\jdoe\\AppData\\Local\\Microsoft\\Windows\\INetCookies')

    def test_dir_drive_letter_d(self):
        """
        Test that the D: drive letter is not stripped from the parent path.
        Regression test: lstrip(" Directory of ") strips any char in the set
        {' ','D','i','r','e','c','t','o','y','f'}, which incorrectly removes
        the 'D' from 'D:\\'.
        """
        data = (
            ' Volume in drive D has no label.\r\n'
            ' Volume Serial Number is 1234-5678\r\n'
            '\r\n'
            ' Directory of D:\\Users\\testuser\r\n'
            '\r\n'
            '03/24/2021  03:15 PM    <DIR>          .\r\n'
            '03/24/2021  03:15 PM    <DIR>          ..\r\n'
        )
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual(result[0]['parent'], 'D:\\Users\\testuser')


    def test_dir_line_separator(self):
        """
        Test 'dir' with a line-break character other than LF inside a field
        """
        data = ' Directory of C:\\Shared\r\n\r\n03/24/2021  03:15 PM                 0 a.txt\u2028 Directory of other\r\n03/24/2021  03:16 PM            54,784 payroll.xlsx\r\n'
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual([x['parent'] for x in result], ['C:\\Shared', 'C:\\Shared'])
        self.assertEqual(result[0]['size'], 0)
        self.assertEqual(result[1]['filename'], 'payroll.xlsx')

    def test_dir_filename_whitespace(self):
        """
        Test that leading and repeated spaces in file and directory names are kept
        """
        data = (' Directory of C:\\Shared\n\n'
                '01/01/1999  12:00 AM       999,999,999 file  name.txt\n'
                '03/24/2021  03:15 PM                 0 file name.txt\n'
                '03/24/2021  03:15 PM             1,088  lead.txt\n'
                '03/24/2021  03:15 PM    <DIR>           lead dir\n'
                '03/24/2021  03:15 PM    <DIR>          a  b\n')
        result = jc.parsers.dir.parse(data, raw=True, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['file  name.txt', 'file name.txt', ' lead.txt', ' lead dir', 'a  b'])
        self.assertEqual([r['size'] for r in result], ['999,999,999', '0', '1,088', None, None])
        self.assertEqual([r['dir'] for r in result], [False, False, False, True, True])

    def test_dir_junction_symlink(self):
        """
        Test <JUNCTION>, <SYMLINKD>, and <SYMLINK> rows
        """
        data = (' Directory of C:\\Shared\n\n'
                '03/24/2021  03:15 PM    <JUNCTION>     my  link [C:\\Target]\n'
                '03/24/2021  03:15 PM    <SYMLINKD>     sdir [C:\\Other]\n'
                '03/24/2021  03:15 PM    <SYMLINK>      f.txt [g.txt]\n')
        result = jc.parsers.dir.parse(data, raw=True, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['my  link', 'sdir', 'f.txt'])
        self.assertEqual([r['link_to'] for r in result], ['C:\\Target', 'C:\\Other', 'g.txt'])
        self.assertEqual([r['size'] for r in result], ['<JUNCTION>', '<SYMLINKD>', '<SYMLINK>'])
        self.assertEqual([r['dir'] for r in result], [True, True, False])
        self.assertEqual(result[0]['parent'], 'C:\\Shared')

    def test_dir_link_to_brackets_in_name(self):
        """
        Test that link_to splits at the bracketed target, not at brackets
        in the name, and that non-link rows are never split
        """
        data = (' Directory of C:\\Shared\n\n'
                '03/24/2021  03:15 PM    <JUNCTION>     a [b] c [C:\\Target [1]]\n'
                '03/24/2021  03:15 PM    <SYMLINKD>     d [e] [\\\\srv\\share]\n'
                '03/24/2021  03:15 PM    <JUNCTION>     m [\\??\\Volume{1234}\\]\n'
                '03/24/2021  03:15 PM    <SYMLINK>      f [g] [h i.txt]\n'
                '03/24/2021  03:15 PM    <SYMLINK>      nolink\n'
                '03/24/2021  03:15 PM    <DIR>          j [C:\\k]\n'
                '03/24/2021  03:15 PM             1,088 a [b]\n')
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result],
                         ['a [b] c', 'd [e]', 'm', 'f [g]', 'nolink', 'j [C:\\k]', 'a [b]'])
        self.assertEqual([r.get('link_to', 'absent') for r in result],
                         ['C:\\Target [1]', '\\\\srv\\share', '\\??\\Volume{1234}\\', 'h i.txt', None, 'absent', 'absent'])

    def test_dir_windows_11_en_IN(self):
        """
        Test 'dir' with the India region (31-12-2026  01:13 AM)
        """
        self.assertEqual(jc.parsers.dir.parse(self.windows_11_dir_en_IN, quiet=True),
                         self.windows_11_dir_en_IN_json)

    def test_dir_regions(self):
        """
        Test the date, time, and size formats of other Windows regions. The
        rows are from output that people posted in public issues and PRs.
        """
        rows = (
            ('26/09/2025  04:54    <DIR>          .',
             '26/09/2025', '04:54', None, '.'),
            ('27/11/2020  06:40            40,336 Lenovo.Modern.Contracts.BatteryManagement.dll',
             '27/11/2020', '06:40', 40336, 'Lenovo.Modern.Contracts.BatteryManagement.dll'),
            ('23-07-2024  18:18               298 pyvenv.cfg',
             '23-07-2024', '18:18', 298, 'pyvenv.cfg'),
            ('2024/08/05  11:46            19,637 D.cpp',
             '2024/08/05', '11:46', 19637, 'D.cpp'),
            ('2024-06-19  03:23 AM       100,587,008 libclang.dll',
             '2024-06-19', '03:23 AM', 100587008, 'libclang.dll'),
            ('19.08.2019  01:18             3\u00a0584 MyNamespace.Interfaces.dll',
             '19.08.2019', '01:18', 3584, 'MyNamespace.Interfaces.dll'),
            ('22/04/2026  12:12 pm               101 README.md',
             '22/04/2026', '12:12 pm', 101, 'README.md'),
            ('06/10/2026  20.45           265.071 KmU1qUtzRvgx7vWKu4cxNTS5Wtw1Bp3BDrw3PKCp.pdf',
             '06/10/2026', '20.45', 265071, 'KmU1qUtzRvgx7vWKu4cxNTS5Wtw1Bp3BDrw3PKCp.pdf'),
        )
        for row, date, time, size, filename in rows:
            with self.subTest(row=row):
                result = jc.parsers.dir.parse(' Directory of C:\\demo\n\n' + row + '\n', quiet=True)
                self.assertEqual(result, [{
                    'date': date,
                    'time': time,
                    'dir': size is None,
                    'size': size,
                    'filename': filename,
                    'parent': 'C:\\demo',
                    'epoch': None
                }])

    def test_dir_regions_epoch(self):
        """
        Test that the epoch is also calculated for 2024-05-03  17:14
        """
        data = ' Directory of C:\\demo\n\n2024-05-03  17:14             8\u00a0196 .DS_Store\n'
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual(result[0]['size'], 8196)
        self.assertEqual(result[0]['epoch'], 1714781640)

    def test_dir_regions_day_first(self):
        """
        Test that there is no epoch for `10/11/2026  01:13 PM` if another row
        of the listing shows that the day is first (Windows 11, Australian
        region)
        """
        data = (
            ' Directory of C:\\demo\n\n'
            '10/11/2026  01:13 PM                 5 a.txt\n'
            '30/12/2026  02:14 PM         1,536,000 big.bin\n'
        )
        self.assertEqual([x['epoch'] for x in jc.parsers.dir.parse(data, quiet=True)], [None, None])

        data = data.replace('30/12/2026', '12/30/2026')
        self.assertTrue(all(x['epoch'] for x in jc.parsers.dir.parse(data, quiet=True)))

    def test_dir_regions_link(self):
        """
        Test that a row with a 24-hour clock keeps its type and link target
        """
        data = ' Directory of C:\\demo\n\n22.12.2016  14:15    <JUNCTION>     ide-haskell-repl [Z:\\ide-haskell-repl]\n'
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual(result[0]['dir'], True)
        self.assertEqual(result[0]['filename'], 'ide-haskell-repl')
        self.assertEqual(result[0]['link_to'], 'Z:\\ide-haskell-repl')

    def test_dir_windows_11_AD_Q_X(self):
        """
        Test 'dir /AD /Q /X' (owner and short name columns)
        """
        self.assertEqual(jc.parsers.dir.parse(self.windows_11_dir_AD_Q_X, quiet=True),
                         self.windows_11_dir_AD_Q_X_json)

    def test_dir_owner(self):
        """
        Test that `/Q` cuts off a long owner without a space before the
        filename, and prints `...` if it can't read the owner
        """
        data = (' Directory of C:\\\n\n'
                '01-04-2024  01:03 PM    <JUNCTION>     NT AUTHORITY\\SYSTEM    Documents and Settings [C:\\Users]\n'
                '26-07-2025  01:05 PM    <DIR>          NT SERVICE\\TrustedInstaProgram Files\n'
                '17-08-2025  03:05 PM    <DIR>          ...                    Recovery\n'
                '01-04-2024  12:54 PM               174 BUILTIN\\Administrators  lead.txt\n')
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual([r['owner'] for r in result],
                         ['NT AUTHORITY\\SYSTEM', 'NT SERVICE\\TrustedInsta', None, 'BUILTIN\\Administrators'])
        self.assertEqual([r['filename'] for r in result],
                         ['Documents and Settings', 'Program Files', 'Recovery', ' lead.txt'])
        self.assertEqual(result[0]['link_to'], 'C:\\Users')
        self.assertNotIn('short_name', result[0])

        # no owner can be read, so only the padding shows that it is `/Q`
        result = jc.parsers.dir.parse(''.join(data.splitlines(True)[i] for i in (0, 4)), quiet=True)
        self.assertEqual((result[0]['owner'], result[0]['filename']), (None, 'Recovery'))
        self.assertNotIn('short_name', result[0])

    def test_dir_short_name(self):
        """
        Test that `/X` leaves the column blank if there is no short name
        """
        data = (' Directory of C:\\\n\n'
                '06-09-2026  12:41 AM            12,288 DUMPST~1.LOG DumpStack.log\n'
                '01-04-2024  12:56 PM    <DIR>                       PerfLogs\n'
                '29-12-2026  10:58 PM    <DIR>          PROGRA~1     Program Files\n')
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual([r['short_name'] for r in result], ['DUMPST~1.LOG', None, 'PROGRA~1'])
        self.assertEqual([r['filename'] for r in result], ['DumpStack.log', 'PerfLogs', 'Program Files'])
        self.assertNotIn('owner', result[0])

    def test_dir_no_owner_or_short_name(self):
        """
        Test that filenames that look like the `/Q` and `/X` columns are kept
        """
        for name in ('REPORT01.TXT copy.txt', '... and more.txt', 'PROGRA~1.TXT', ' lead.txt'):
            data = ' Directory of C:\\demo\n\n03/24/2021  03:15 PM             1,088 ' + name + '\n'
            result = jc.parsers.dir.parse(data, quiet=True)
            self.assertEqual(result[0]['filename'], name)
            self.assertFalse({'owner', 'short_name'} & set(result[0]))

        data = ' Directory of C:\\demo\n\n03/24/2021  03:15 PM    <SYMLINKD>     a [\\\\srv\\share]\n'
        result = jc.parsers.dir.parse(data, quiet=True)
        self.assertEqual((result[0]['filename'], result[0]['link_to']), ('a', '\\\\srv\\share'))
        self.assertNotIn('owner', result[0])

    def test_dir_not_english(self):
        """
        Test that output in another language gives an error. This row is not
        real output: it is the German header with the row of another report.
        """
        data = ' Verzeichnis von C:\\demo\n\n19.08.2019  01:30    <DIR>          .\n'
        with self.assertRaises(ParseError):
            jc.parsers.dir.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
