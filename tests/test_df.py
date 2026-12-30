import os
import json
import unittest
import jc.parsers.df

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-h.out'), 'r', encoding='utf-8') as f:
        freebsd15_df_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-h.json'), 'r', encoding='utf-8') as f:
        freebsd15_df_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-si.out'), 'r', encoding='utf-8') as f:
        freebsd15_df_hh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-si.json'), 'r', encoding='utf-8') as f:
        freebsd15_df_hh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-ih.out'), 'r', encoding='utf-8') as f:
        freebsd15_df_ih = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-ih.json'), 'r', encoding='utf-8') as f:
        freebsd15_df_ih_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/df-k.out'), 'r', encoding='utf-8') as f:
        freebsd15_df_k = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/df.out'), 'r', encoding='utf-8') as f:
        centos_7_7_df = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/df.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_df = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/df.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_df = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/df.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_df = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/df-h.out'), 'r', encoding='utf-8') as f:
        centos_7_7_df_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/df-h.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_df_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/df-h.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_df_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/df-h.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_df_h = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/df-hh.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_df_hh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem.out'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-wide-chars.out'), 'r', encoding='utf-8') as f:
        generic_df_linux_wide_chars = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-wide-chars.json'), 'r', encoding='utf-8') as f:
        generic_df_linux_wide_chars_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem-in-mount-point.out'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_in_mount_point = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem-in-mount-point.json'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_in_mount_point_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem-blanks.out'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_blanks = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem-blanks.json'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_blanks_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-ih.out'), 'r', encoding='utf-8') as f:
        generic_df_linux_ih = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-ih.json'), 'r', encoding='utf-8') as f:
        generic_df_linux_ih_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-26.04/df-iT.out'), 'r', encoding='utf-8') as f:
        ubuntu_26_04_df_iT = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-26.04/df-iT.json'), 'r', encoding='utf-8') as f:
        ubuntu_26_04_df_iT_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/df.json'), 'r', encoding='utf-8') as f:
        centos_7_7_df_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/df.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_df_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/df.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_df_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/df.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_df_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/df-h.json'), 'r', encoding='utf-8') as f:
        centos_7_7_df_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/df-h.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_df_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/df-h.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_df_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/df-h.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_df_h_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/df-hh.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_df_hh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem.json'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem-many-rows.out'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_many_rows = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-long-filesystem-many-rows.json'), 'r', encoding='utf-8') as f:
        generic_df_linux_long_filesystem_many_rows_json = json.loads(f.read())


    def test_df_nodata(self):
        """
        Test plain 'df' with no data
        """
        self.assertEqual(jc.parsers.df.parse('', quiet=True), [])

    def test_df_centos_7_7(self):
        """
        Test plain 'df' on Centos 7.7
        """
        self.assertEqual(jc.parsers.df.parse(self.centos_7_7_df, quiet=True), self.centos_7_7_df_json)

    def test_df_ubuntu_18_4(self):
        """
        Test plain 'df' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.df.parse(self.ubuntu_18_4_df, quiet=True), self.ubuntu_18_4_df_json)

    def test_df_osx_10_11_6(self):
        """
        Test plain 'df' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.df.parse(self.osx_10_11_6_df, quiet=True), self.osx_10_11_6_df_json)

    def test_df_osx_10_14_6(self):
        """
        Test plain 'df' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.df.parse(self.osx_10_14_6_df, quiet=True), self.osx_10_14_6_df_json)

    def test_df_h_centos_7_7(self):
        """
        Test 'df -h' on Centos 7.7
        """
        self.assertEqual(jc.parsers.df.parse(self.centos_7_7_df_h, quiet=True), self.centos_7_7_df_h_json)

    def test_df_h_ubuntu_18_4(self):
        """
        Test 'df -h' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.df.parse(self.ubuntu_18_4_df_h, quiet=True), self.ubuntu_18_4_df_h_json)

    def test_df_h_osx_10_11_6(self):
        """
        Test 'df -h' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.df.parse(self.osx_10_11_6_df_h, quiet=True), self.osx_10_11_6_df_h_json)

    def test_df_h_osx_10_14_6(self):
        """
        Test 'df -h' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.df.parse(self.osx_10_14_6_df_h, quiet=True), self.osx_10_14_6_df_h_json)

    def test_df_hh_osx_10_14_6(self):
        """
        Test 'df -H' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.df.parse(self.osx_10_14_6_df_hh, quiet=True), self.osx_10_14_6_df_hh_json)

    def test_df_long_filesystem(self):
        """
        Test older version of 'df' with long filesystem data
        """
        self.assertEqual(jc.parsers.df.parse(self.generic_df_linux_long_filesystem, quiet=True), self.generic_df_linux_long_filesystem_json)

    def test_df_long_filesystem_in_mount_point(self):
        """
        Test older version of 'df' with a long filesystem name that is also
        part of the mount point
        """
        result = jc.parsers.df.parse(self.generic_df_linux_long_filesystem_in_mount_point, quiet=True)
        self.assertEqual(result, self.generic_df_linux_long_filesystem_in_mount_point_json)
        self.assertEqual(result[0]['filesystem'], '/dev/mapper/VolGroup00-LogVol00')
        self.assertEqual(result[0]['mounted_on'], '/mnt//dev/mapper/VolGroup00-LogVol00')

    def test_df_long_filesystem_many_rows(self):
        """
        Test older version of 'df' with a wide filesystem column and many rows
        """
        self.assertEqual(jc.parsers.df.parse(self.generic_df_linux_long_filesystem_many_rows, quiet=True), self.generic_df_linux_long_filesystem_many_rows_json)

    def test_df_centos_7_7_trailing_newline(self):
        """
        Test plain 'df' on Centos 7.7 with a trailing newline
        """
        cmd_output = self.centos_7_7_df + '\n'
        self.assertEqual(jc.parsers.df.parse(cmd_output, quiet=True), self.centos_7_7_df_json)


    def test_df_line_separator(self):
        """
        Test 'df' with a line-break character other than LF inside a field
        """
        data = 'Filesystem     1K-blocks  Used Available Use% Mounted on\ntmpfs               1024     0      1024   0% /mnt/x\u2028/dev/sda1         100000 99999         1 100% /data\n'
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['mounted_on'], '/mnt/x\u2028/dev/sda1         100000 99999         1 100% /data')


    def test_df_wide_chars(self):
        """
        Test 'df' with wide, combining, zero-width and U+2063 characters
        """
        self.assertEqual(jc.parsers.df.parse(self.generic_df_linux_wide_chars, quiet=True), self.generic_df_linux_wide_chars_json)
    def test_df_whitespace_only_line(self):
        """
        Test 'df' with a line that has only spaces between rows
        """
        data = ('Filesystem     1K-blocks    Used Available Use% Mounted on\n'
                '/dev/sda1            100      50        50  50% /\n'
                '   \n'
                'tmpfs                 10       0        10   0% /tmp\n')
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual([x['filesystem'] for x in result], ['/dev/sda1', 'tmpfs'])
        self.assertEqual(result[1]['mounted_on'], '/tmp')

    def test_df_short_row(self):
        """
        Test 'df' with a row shorter than the header
        """
        data = 'Filesystem      Size  Used Avail Use% Mounted on\n/dev/sdd       1008'
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual(result[0]['filesystem'], '/dev/sdd')
        self.assertEqual(result[0]['size'], 1008)
        self.assertIsNone(result[0]['used'])
        self.assertIsNone(result[0]['use_percent'])
        self.assertIsNone(result[0]['mounted_on'])

    def test_df_long_filesystem_blanks(self):
        """
        Test older version of 'df' with long filesystem names that contain blanks
        """
        result = jc.parsers.df.parse(self.generic_df_linux_long_filesystem_blanks, quiet=True)
        self.assertEqual(result, self.generic_df_linux_long_filesystem_blanks_json)
        self.assertEqual(result[0]['filesystem'], '//nas/Team Photos 2024')
        self.assertEqual(result[0]['capacity_percent'], 100)
        self.assertEqual(result[0]['mounted_on'], '/mnt/share')
        self.assertEqual(result[1]['mounted_on'], '/mnt/My Share')
        self.assertEqual(result[3]['filesystem'], '//nas/Team\u00a0Photos\u00a02024')

    def test_df_inodes_human_readable(self):
        """
        Test 'df -ih' inode counts with unit suffixes
        """
        result = jc.parsers.df.parse(self.generic_df_linux_ih, quiet=True)
        self.assertEqual(result, self.generic_df_linux_ih_json)
        self.assertEqual([x['iused'] for x in result], [20480, 1536, 121])
        self.assertEqual([x['ifree'] for x in result], [499, 3040870, 779])
        self.assertEqual([x['inodes'] for x in result], [20480, 3040870, 900])

    def test_df_inodes(self):
        """
        Test 'df -iT' on Linux: all counts and iused_percent are integers. iuse% is
        kept as printed
        """
        self.assertEqual(jc.parsers.df.parse(self.ubuntu_26_04_df_iT, quiet=True), self.ubuntu_26_04_df_iT_json)

    def test_df_inodes_no_percent(self):
        """
        Test 'df -i' for a filesystem without a fixed number of inodes (btrfs)
        """
        data = (
            'Filesystem     Inodes IUsed IFree IUse% Mounted on\n'
            '/dev/sda2           0     0     0     - /\n'
        )
        self.assertEqual(jc.parsers.df.parse(data, quiet=True), [
            {'filesystem': '/dev/sda2', 'inodes': 0, 'iused': 0, 'ifree': 0, 'iuse%': '-', 'iused_percent': None, 'mounted_on': '/'}
        ])

    def test_df_long_filesystem_same_placeholder(self):
        """
        Test a short filesystem equal to the placeholder of another row stays in its own row
        """
        import hashlib
        long_name = '/dev/mapper/vg0-home-extremely-long-name'
        tail = '       100         1        99   1% /a'
        tail2 = '       200         2       198   1% /b'
        short_name = hashlib.sha256(long_name.encode('utf-8')).hexdigest()[:14]
        data = (
            'Filesystem     1K-blocks      Used Available Use% Mounted on\n'
            + long_name + tail + '\n'
            + short_name.ljust(14) + tail2 + '\n'
        )
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual([x['filesystem'] for x in result], [long_name, short_name])
        self.assertEqual([x['mounted_on'] for x in result], ['/a', '/b'])

    def test_df_zero_width_filesystem(self):
        """
        Test a filesystem name wider in characters than in display cells is not replaced
        """
        name = 'data' + '\u200b' * 20
        data = (
            'Filesystem     1K-blocks      Used Available Use% Mounted on\n'
            'overlay        123638648 106862528  16759736  87% /\n'
            + name + ' ' * 11 + '     1000       200       800  20% /x\n'
        )
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[1]['filesystem'], name)
        self.assertEqual(result[1]['mounted_on'], '/x')


    def test_df_wrapped_long_filesystem(self):
        """
        Test GNU df without -P, which prints a filesystem name that does
        not fit its column on its own line and the values on the next,
        indented line. The two lines are one record, not two.
        """
        data = (
            'Filesystem      1K-blocks       Used  Available  Use% Mounted on\n'
            '/dev/mapper/ubuntu--vg-ubuntu--lv\n'
            '                 20511356   12345678    7145678   64% /\n'
            'tmpfs             1930668          0    1930668    0% /dev/shm\n'
        )
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['filesystem'], '/dev/mapper/ubuntu--vg-ubuntu--lv')
        self.assertEqual(result[0]['1k_blocks'], 20511356)
        self.assertEqual(result[0]['used'], 12345678)
        self.assertEqual(result[0]['available'], 7145678)
        self.assertEqual(result[0]['use_percent'], 64)
        self.assertEqual(result[0]['mounted_on'], '/')
        self.assertEqual(result[1]['filesystem'], 'tmpfs')

    def test_df_wrapped_long_filesystem_h_and_type(self):
        """
        Test wrapped filesystem names with 'df -h' and 'df -T' headers,
        and a wrapped name containing blanks with a mount point
        containing blanks.
        """
        result = jc.parsers.df.parse(
            'Filesystem       Size   Used  Avail  Use% Mounted on\n'
            '/dev/mapper/ubuntu--vg-root\n'
            '                  98G    60G    33G   65% /\n',
            quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['filesystem'], '/dev/mapper/ubuntu--vg-root')
        self.assertEqual(result[0]['use_percent'], 65)
        self.assertEqual(result[0]['mounted_on'], '/')

        result = jc.parsers.df.parse(
            'Filesystem     Type   1K-blocks       Used  Available  Use% Mounted on\n'
            '/dev/mapper/ubuntu--vg-ubuntu--lv\n'
            '               ext4    20511356   12345678    7145678   64% /\n',
            quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['type'], 'ext4')
        self.assertEqual(result[0]['1k_blocks'], 20511356)
        self.assertEqual(result[0]['mounted_on'], '/')

        result = jc.parsers.df.parse(
            'Filesystem      1K-blocks       Used  Available  Use% Mounted on\n'
            '//nas/Team Photos 2024\n'
            '                  1000000     500000     500000   50% /mnt/My Share\n',
            quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['filesystem'], '//nas/Team Photos 2024')
        self.assertEqual(result[0]['1k_blocks'], 1000000)
        self.assertEqual(result[0]['mounted_on'], '/mnt/My Share')

    def test_df_busybox_long_filesystem(self):
        """
        Test 'df', 'df -h', and 'df -P' of BusyBox 1.38 on Alpine with long
        filesystem names. Only 'df -P' prints these rows on one line.
        """
        for name in ('df-linux-busybox', 'df-linux-busybox-h', 'df-linux-busybox-P'):
            with self.subTest(name=name):
                path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic', name)
                with open(f'{path}.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(f'{path}.json', 'r', encoding='utf-8') as f:
                    expected = json.loads(f.read())
                self.assertEqual(jc.parsers.df.parse(data, quiet=True), expected)

    def test_df_busybox_ph(self):
        """
        Test 'df -Ph' of BusyBox 1.38, which prints powers of 1024 under a
        'Capacity' header
        """
        path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/df-linux-busybox-Ph')
        with open(f'{path}.out', 'r', encoding='utf-8') as f:
            data = f.read()
        with open(f'{path}.json', 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())
        self.assertEqual(jc.parsers.df.parse(data, quiet=True), expected)

    def test_df_filesystem_with_percent_and_path(self):
        """
        Test 'df' (coreutils 9.7) with a filesystem name that contains a
        percent value followed by a path. The values of the row are the ones
        in front of the mount point, which starts below its header.
        """
        data = (
            'Filesystem                   1K-blocks  Used Available Use% Mounted on\n'
            'tmpfs                             1024     0      1024   0% /mnt/a\n'
            'data 9000 100 8900 2% /mnt/b      1024     0      1024   0% /mnt/c\n'
        )
        result = jc.parsers.df.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['mounted_on'], '/mnt/a')
        self.assertEqual(result[1], {
            'filesystem': 'data 9000 100 8900 2% /mnt/b',
            '1k_blocks': 1024,
            'used': 0,
            'available': 1024,
            'use_percent': 0,
            'mounted_on': '/mnt/c'
        })


    def test_df_h_freebsd15(self):
        """
        Test 'df -h' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.df.parse(self.freebsd15_df_h, quiet=True), self.freebsd15_df_h_json)

    def test_df_hh_freebsd15(self):
        """
        Test 'df -H' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.df.parse(self.freebsd15_df_hh, quiet=True), self.freebsd15_df_hh_json)

    def test_df_ih_freebsd15(self):
        """
        Test 'df -ih' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.df.parse(self.freebsd15_df_ih, quiet=True), self.freebsd15_df_ih_json)

    def test_df_h_freebsd15_units(self):
        """
        Test FreeBSD 15.2 'df -h' (powers of 1024, unit K) and 'df -H' (powers of 1000, unit k) against 'df -k' of the same host
        """
        exact = {x['mounted_on']: x for x in jc.parsers.df.parse(self.freebsd15_df_k, quiet=True)}
        for data in (self.freebsd15_df_h, self.freebsd15_df_hh, self.freebsd15_df_ih):
            result = jc.parsers.df.parse(data, quiet=True)
            self.assertEqual(len(result), len(exact))
            for row in result:
                ref = exact[row['mounted_on']]
                for key, ref_key in (('size', '1024_blocks'), ('used', 'used'), ('available', 'available')):
                    if ref[ref_key] > 1024:
                        self.assertAlmostEqual(row[key], ref[ref_key] * 1024, delta=ref[ref_key] * 1024 * 0.025)

        result = jc.parsers.df.parse(self.freebsd15_df_h, quiet=True)
        self.assertEqual(result[0]['size'], 18 * 1024 ** 3)
        self.assertEqual(result[1]['size'], 1024)
        self.assertEqual(result[2]['used'], 651 * 1024)
        result = jc.parsers.df.parse(self.freebsd15_df_hh, quiet=True)
        self.assertEqual(result[0]['size'], 20 * 1000 ** 3)

    def test_df_ih_freebsd15_inodes(self):
        """
        Test FreeBSD 15.2 'df -ih': the inode counts are powers of 1000 while the sizes are powers of 1024
        """
        result = jc.parsers.df.parse(self.freebsd15_df_ih, quiet=True)
        self.assertEqual(result[0]['iused'], 34000)
        self.assertEqual(result[0]['ifree'], 2500000)
        self.assertEqual(result[0]['size'], 18 * 1024 ** 3)

    def test_df_h_freebsd15_no_kilobyte_size(self):
        """
        Test FreeBSD 15.2 'df -h /': a listing without a size in K is read as powers of 1000
        """
        data = (
            'Filesystem         Size    Used   Avail Capacity  Mounted on\n'
            '/dev/gpt/rootfs     18G    2.7G     14G    16%    /\n'
        )
        self.assertEqual(jc.parsers.df.parse(data, quiet=True)[0]['size'], 18 * 1000 ** 3)


if __name__ == '__main__':
    unittest.main()
