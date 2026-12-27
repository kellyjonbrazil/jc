import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_pid_mountinfo

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_pid_mountinfo': (
                'fixtures/linux-proc/pid_mountinfo',
                'fixtures/linux-proc/pid_mountinfo.json'),
            'proc_pid_mountinfo_long_optional': (
                'fixtures/generic/proc-pid-mountinfo-long-optional.out',
                'fixtures/generic/proc-pid-mountinfo-long-optional.json'),
            'proc_pid_mountinfo_empty_source': (
                'fixtures/generic/proc-pid-mountinfo-empty-source.out',
                'fixtures/generic/proc-pid-mountinfo-empty-source.json'),
            'proc_pid_mountinfo_selinux_context': (
                'fixtures/generic/proc-pid-mountinfo-selinux-context.out',
                'fixtures/generic/proc-pid-mountinfo-selinux-context.json'),
            'proc_pid_mountinfo_vt_in_field': (
                'fixtures/generic/proc-pid-mountinfo-vt-in-field.out',
                'fixtures/generic/proc-pid-mountinfo-vt-in-field.json'),
            'proc_pid_mountinfo_overlay_lowerdir_plus': (
                'fixtures/generic/proc-pid-mountinfo-overlay-lowerdir-plus.out',
                'fixtures/generic/proc-pid-mountinfo-overlay-lowerdir-plus.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_pid_mountinfo_nodata(self):
        """
        Test 'proc_pid_mountinfo' with no data
        """
        self.assertEqual(jc.parsers.proc_pid_mountinfo.parse('', quiet=True), [])

    def test_proc_pid_mountinfo(self):
        """
        Test '/proc/<pid>/mountinfo'
        """
        self.assertEqual(jc.parsers.proc_pid_mountinfo.parse(self.f_in['proc_pid_mountinfo'], quiet=True),
                                                             self.f_json['proc_pid_mountinfo'])

    def test_proc_pid_mountinfo_long_optional(self):
        """
        Test '/proc/<pid>/mountinfo' with a line that has many optional fields and no separator
        """
        self.assertEqual(jc.parsers.proc_pid_mountinfo.parse(self.f_in['proc_pid_mountinfo_long_optional'], quiet=True),
                                                             self.f_json['proc_pid_mountinfo_long_optional'])


    def test_proc_pid_mountinfo_line_separator(self):
        """
        Test 'proc_pid_mountinfo' with a line-break character other than LF inside a field
        """
        data = '24 30 0:22 / /sys rw,nosuid - sysfs sysfs rw\n429 30 0:55 / /home/u/x\x1e99 1 0:99 / /tmp rw,nosuid,nodev,noexec - tmpfs tmpfs rw rw,relatime - tmpfs tmpfs rw,inode64\n'
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertNotIn(99, [x['mount_id'] for x in result])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['mount_id'], 24)
        self.assertEqual(result[0]['mount_point'], '/sys')

        # the same mount point as the kernel prints it, with spaces escaped
        data = '24 30 0:22 / /sys rw,nosuid - sysfs sysfs rw\n429 30 0:55 / /home/u/x\x1e99\\0401\\0400:99\\040/\\040/tmp rw,relatime - tmpfs tmpfs rw,inode64\n'
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual([x['mount_id'] for x in result], [24, 429])
        self.assertEqual(result[1]['mount_point'], '/home/u/x\x1e99 1 0:99 / /tmp')
        self.assertEqual(result[1]['mount_options'], ['rw', 'relatime'])
        self.assertEqual(result[1]['fs_type'], 'tmpfs')
        self.assertEqual(result[1]['mount_source'], 'tmpfs')


    def test_proc_pid_mountinfo_other_whitespace_in_field(self):
        """
        Test 'proc_pid_mountinfo' keeps non-ASCII and other whitespace inside a field
        """
        data = '429 30 0:55 / /home/u/x\x1frw,nosuid,nodev,noexec\x1f-\x1fext4\x1f/dev/sda9\x1frw rw,relatime - tmpfs tmpfs rw,inode64\n430 30 0:56 / /tmp/a\xa0b rw,relatime - tmpfs /dev/sda1\xa0ro,nosuid rw,inode64\n'
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['mount_point'], '/home/u/x\x1frw,nosuid,nodev,noexec\x1f-\x1fext4\x1f/dev/sda9\x1frw')
        self.assertEqual(result[0]['mount_options'], ['rw', 'relatime'])
        self.assertEqual(result[0]['fs_type'], 'tmpfs')
        self.assertEqual(result[0]['mount_source'], 'tmpfs')
        self.assertEqual(result[0]['super_options'], ['rw', 'inode64'])
        self.assertEqual(result[1]['mount_point'], '/tmp/a\xa0b')
        self.assertEqual(result[1]['mount_source'], '/dev/sda1\xa0ro,nosuid')
        self.assertEqual(result[1]['super_options'], ['rw', 'inode64'])

    def test_proc_pid_mountinfo_vt_in_field(self):
        """
        Test '/proc/<pid>/mountinfo' with vertical tabs in the root and mount point
        """
        self.assertEqual(jc.parsers.proc_pid_mountinfo.parse(self.f_in['proc_pid_mountinfo_vt_in_field'], quiet=True),
                                                             self.f_json['proc_pid_mountinfo_vt_in_field'])

    def test_proc_pid_mountinfo_vt_ff_cr_in_field(self):
        """
        Test 'proc_pid_mountinfo' splits fields on spaces only: VT, FF and CR stay in the field
        """
        for char in ('\x0b', '\x0c', '\r'):
            extra = char + char.join(['ro,nosuid,nodev,noexec', '-', 'ext4', '/dev/sda1', 'ro'])
            data = (
                '450 432 0:51 / /tmp/backup' + extra + ' rw,relatime - tmpfs tmpfs rw,inode64\n'
                '451 432 0:52 / /tmp/scratch' + char + 'x rw,relatime shared:1 - tmpfs tmpfs rw,inode64\n'
                '452 432 0:50 /x' + char + '/home' + extra + ' /tmp/bind rw,relatime - tmpfs tmpfs rw,inode64\n'
                '453 432 0:53 / /mnt rw,relatime - fuse.x' + char + '/dev/sda1' + char + 'ro /dev/sdb1' + char + 'ro,nosuid rw,user_id=0\n'
                '454 432 0:54 / /ov rw,relatime - overlay overlay rw,lowerdir=/lo' + char + 'wer,upperdir=/up\n'
            )
            result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
            self.assertEqual([x['mount_id'] for x in result], [450, 451, 452, 453, 454])
            self.assertEqual([x['mount_point'] for x in result],
                             ['/tmp/backup' + extra, '/tmp/scratch' + char + 'x', '/tmp/bind', '/mnt', '/ov'])
            self.assertEqual(result[2]['root'], '/x' + char + '/home' + extra)
            for entry in result[:3]:
                self.assertEqual(entry['mount_options'], ['rw', 'relatime'])
                self.assertEqual(entry['fs_type'], 'tmpfs')
                self.assertEqual(entry['mount_source'], 'tmpfs')
                self.assertEqual(entry['super_options'], ['rw', 'inode64'])
            self.assertEqual(result[1]['optional_fields'], {'shared': 1})
            self.assertEqual(result[3]['fs_type'], 'fuse.x' + char + '/dev/sda1' + char + 'ro')
            self.assertEqual(result[3]['mount_source'], '/dev/sdb1' + char + 'ro,nosuid')
            self.assertEqual(result[3]['super_options'], ['rw'])
            self.assertEqual(result[4]['super_options_fields'],
                             {'lowerdir': '/lo' + char + 'wer', 'upperdir': '/up'})

    def test_proc_pid_mountinfo_empty_source(self):
        """
        Test '/proc/<pid>/mountinfo' with lines that have an empty mount source
        """
        self.assertEqual(jc.parsers.proc_pid_mountinfo.parse(self.f_in['proc_pid_mountinfo_empty_source'], quiet=True),
                                                             self.f_json['proc_pid_mountinfo_empty_source'])


    def test_proc_pid_mountinfo_text_super_option_values(self):
        """
        Test '/proc/<pid>/mountinfo' with text values in super options
        """
        data = (
            '448 432 0:55 / /a rw,relatime - proc proc rw,hidepid=invisible\n'
            '453 432 0:58 / /m rw,relatime - overlay ov ro,lowerdir=/x/l1:/x/l2,upperdir=/x/u,opt=a=b,size=4096k,mode=755\n'
        )
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['super_options'], ['rw'])
        self.assertEqual(result[0]['super_options_fields'], {'hidepid': 'invisible'})
        self.assertEqual(result[1]['super_options'], ['ro'])
        self.assertEqual(result[1]['super_options_fields'],
                         {'lowerdir': '/x/l1:/x/l2', 'upperdir': '/x/u', 'opt': 'a=b', 'size': 4096, 'mode': 755})

    def test_proc_pid_mountinfo_selinux_context(self):
        """
        Test '/proc/<pid>/mountinfo' with SELinux labels that have a comma and are in quotes
        """
        self.assertEqual(jc.parsers.proc_pid_mountinfo.parse(self.f_in['proc_pid_mountinfo_selinux_context'], quiet=True),
                                                             self.f_json['proc_pid_mountinfo_selinux_context'])

        data = (
            '613 600 0:61 / /a rw - tmpfs shm rw,context="u:r:t:s0:c12,c34",size=64k\n'
            '614 600 0:62 / /b rw - tmpfs shm rw,context="u:r:t:s0:c12,c99",size=64k\n'
            '615 600 0:63 / /c rw - overlay o rw,upperdir=/a"b,ro,workdir=/c"d,xcontext="e,f"\n'
        )
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['super_options'], ['rw'])
        self.assertEqual(result[0]['super_options_fields'], {'context': 'u:r:t:s0:c12,c34', 'size': 64})
        self.assertEqual(result[1]['super_options'], ['rw'])
        self.assertEqual(result[1]['super_options_fields'], {'context': 'u:r:t:s0:c12,c99', 'size': 64})

        # a quote in any other option is not special
        self.assertEqual(result[2]['super_options'], ['rw', 'ro', 'f"'])
        self.assertEqual(result[2]['super_options_fields'], {'upperdir': '/a"b', 'workdir': '/c"d', 'xcontext': '"e'})

        raw = jc.parsers.proc_pid_mountinfo.parse(data, raw=True, quiet=True)
        self.assertEqual(raw[0]['super_options'], 'rw,context="u:r:t:s0:c12,c34",size=64k')

    def test_proc_pid_mountinfo_unusual_optional_fields(self):
        """
        Test '/proc/<pid>/mountinfo' with optional fields that are not numbers
        """
        data = '448 432 0:55 / /a rw,relatime shared:1 master:2 foo:bar:baz - proc proc rw\n'
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['optional_fields'], {'shared': 1, 'master': 2, 'foo': 'bar:baz'})
        self.assertEqual(result[0]['fs_type'], 'proc')

    def test_proc_pid_mountinfo_unbindable_with_other_fields(self):
        """
        Test '/proc/<pid>/mountinfo' with unbindable next to other optional fields
        """
        data = ('64 69 8:2 / /x rw master:1 unbindable - ext4 /dev/sda2 rw\n'
                '65 69 8:3 / /y rw unbindable - ext4 /dev/sda3 rw\n')
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['optional_fields'], {'master': 1, 'unbindable': 0})
        self.assertEqual(result[1]['optional_fields'], {'unbindable': 0})

    def test_proc_pid_mountinfo_octal_escapes(self):
        """
        Test '/proc/<pid>/mountinfo' with octal escapes in paths, source and options
        """
        data = (
            '36 35 98:0 /my\\040dir /mnt/a\\040b\\011c rw,noatime master:1 - ext3 /dev/my\\040disk rw,data=ord\\054ered,x\\075y=a\\075b\\134c\n'
            '37 35 98:0 / /mnt/d\\134040e rw shared:2 - fuse.my\\040fs src rw\n'
        )
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['root'], '/my dir')
        self.assertEqual(result[0]['mount_point'], '/mnt/a b\tc')
        self.assertEqual(result[0]['mount_source'], '/dev/my disk')
        self.assertEqual(result[0]['super_options'], ['rw'])
        self.assertEqual(result[0]['super_options_fields'], {'data': 'ord,ered', 'x=y': 'a=b\\c'})
        self.assertEqual(result[1]['mount_point'], '/mnt/d\\040e')
        self.assertEqual(result[1]['fs_type'], 'fuse.my fs')
        self.assertEqual(result[1]['mount_source'], 'src')

        raw = jc.parsers.proc_pid_mountinfo.parse(data, raw=True, quiet=True)
        self.assertEqual(raw[0]['mount_point'], '/mnt/a b\tc')
        self.assertEqual(raw[0]['super_options'], 'rw,data=ord\\054ered,x\\075y=a\\075b\\134c')

    def test_proc_pid_mountinfo_repeated_super_options(self):
        """
        Test '/proc/<pid>/mountinfo' with overlay mounts that repeat the lowerdir+ option
        """
        result = jc.parsers.proc_pid_mountinfo.parse(self.f_in['proc_pid_mountinfo_overlay_lowerdir_plus'], quiet=True)
        self.assertEqual(result, self.f_json['proc_pid_mountinfo_overlay_lowerdir_plus'])
        self.assertEqual(result[1]['super_options_fields'], {'lowerdir+': '/mnt/layers/base', 'redirect_dir': 'on'})
        self.assertEqual(result[1]['super_options_repeated'],
                         {'lowerdir+': ['/mnt/layers/top', '/mnt/layers/mid', '/mnt/layers/base']})
        self.assertEqual(result[2]['super_options_repeated'],
                         {'lowerdir+': ['/mnt/layers/mid', '/mnt/layers/base']})
        self.assertNotIn('super_options_repeated', result[0])
        self.assertNotIn('super_options_repeated', result[3])

        # repeated values are converted like super_options_fields values
        data = '448 432 0:55 / /a rw - tmpfs t rw,size=4k,mode=755,size=8k\n'
        result = jc.parsers.proc_pid_mountinfo.parse(data, quiet=True)
        self.assertEqual(result[0]['super_options_fields'], {'size': 8, 'mode': 755})
        self.assertEqual(result[0]['super_options_repeated'], {'size': [4, 8]})


if __name__ == '__main__':
    unittest.main()
