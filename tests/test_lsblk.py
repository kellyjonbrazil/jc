import os
import json
import unittest
import jc.parsers.lsblk
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsblk.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsblk = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsblk.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsblk = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsblk-allcols.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsblk_allcols = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsblk-allcols.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsblk_allcols = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsblk.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsblk_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsblk.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsblk_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsblk-allcols.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsblk_allcols_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/lsblk-allcols.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_lsblk_allcols_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-invisible-separator.out'), 'r', encoding='utf-8') as f:
        generic_lsblk_invisible_separator = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-invisible-separator.json'), 'r', encoding='utf-8') as f:
        generic_lsblk_invisible_separator_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-wide-chars.out'), 'r', encoding='utf-8') as f:
        generic_lsblk_wide_chars = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-wide-chars.json'), 'r', encoding='utf-8') as f:
        generic_lsblk_wide_chars_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-zero-width.out'), 'r', encoding='utf-8') as f:
        generic_lsblk_zero_width = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-zero-width.json'), 'r', encoding='utf-8') as f:
        generic_lsblk_zero_width_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-wcwidth.out'), 'r', encoding='utf-8') as f:
        generic_lsblk_wcwidth = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsblk-wcwidth.json'), 'r', encoding='utf-8') as f:
        generic_lsblk_wcwidth_json = json.loads(f.read())


    def test_lsblk_nodata(self):
        """
        Test 'lsblk' with no data
        """
        self.assertEqual(jc.parsers.lsblk.parse('', quiet=True), [])

    def test_lsblk_centos_7_7(self):
        """
        Test 'lsblk' on Centos 7.7
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.centos_7_7_lsblk, quiet=True), self.centos_7_7_lsblk_json)

    def test_lsblk_ubuntu_18_4(self):
        """
        Test 'lsblk' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.ubuntu_18_4_lsblk, quiet=True), self.ubuntu_18_4_lsblk_json)

    def test_lsblk_allcols_centos_7_7(self):
        """
        Test 'lsblk -o +KNAME,FSTYPE,LABEL,UUID,PARTLABEL,PARTUUID,RA,MODEL,SERIAL,STATE,OWNER,GROUP,MODE,ALIGNMENT,MIN-IO,OPT-IO,PHY-SEC,LOG-SEC,ROTA,SCHED,RQ-SIZE,DISC-ALN,DISC-GRAN,DISC-MAX,DISC-ZERO,WSAME,WWN,RAND,PKNAME,HCTL,TRAN,REV,VENDOR' on Centos 7.7
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.centos_7_7_lsblk_allcols, quiet=True), self.centos_7_7_lsblk_allcols_json)

    def test_lsblk_allcols_ubuntu_18_4(self):
        """
        Test 'lsblk -o +KNAME,FSTYPE,LABEL,UUID,PARTLABEL,PARTUUID,RA,MODEL,SERIAL,STATE,OWNER,GROUP,MODE,ALIGNMENT,MIN-IO,OPT-IO,PHY-SEC,LOG-SEC,ROTA,SCHED,RQ-SIZE,DISC-ALN,DISC-GRAN,DISC-MAX,DISC-ZERO,WSAME,WWN,RAND,PKNAME,HCTL,TRAN,REV,VENDOR' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.ubuntu_18_4_lsblk_allcols, quiet=True), self.ubuntu_18_4_lsblk_allcols_json)

    def test_lsblk_multiple_mountpoints(self):
        """
        Test 'lsblk' with multiple mountpoints
        """
        data = '''NAME                 MAJ:MIN RM          SIZE RO TYPE MOUNTPOINTS
sda                    8:0    0 5368709120000  0 disk
|-sda1                 8:1    0       1048576  0 part
|-sda2                 8:2    0    1073741824  0 part /boot
|-sda3                 8:3    0    1073741824  0 part /boot/efi
`-sda4                 8:4    0   51536461824  0 part
  |-almalinux-root   253:0    0   36075208704  0 lvm  /
  |-almalinux-docker 253:1    0    1073741824  0 lvm  /opt/docker
  |-almalinux-home   253:2    0    5368709120  0 lvm  /home
  `-almalinux-opt    253:3    0    9017753600  0 lvm  /var/lib/kafka
                                                      /opt
sr0                   11:0    1    1073741312  0 rom'''
        expected = [{"name":"sda","maj_min":"8:0","rm":False,"size":"5368709120000","ro":False,"type":"disk","mountpoints":[],"size_bytes":5368709120000},{"name":"sda1","maj_min":"8:1","rm":False,"size":"1048576","ro":False,"type":"part","mountpoints":[],"size_bytes":1048576},{"name":"sda2","maj_min":"8:2","rm":False,"size":"1073741824","ro":False,"type":"part","mountpoints":["/boot"],"size_bytes":1073741824},{"name":"sda3","maj_min":"8:3","rm":False,"size":"1073741824","ro":False,"type":"part","mountpoints":["/boot/efi"],"size_bytes":1073741824},{"name":"sda4","maj_min":"8:4","rm":False,"size":"51536461824","ro":False,"type":"part","mountpoints":[],"size_bytes":51536461824},{"name":"almalinux-root","maj_min":"253:0","rm":False,"size":"36075208704","ro":False,"type":"lvm","mountpoints":["/"],"size_bytes":36075208704},{"name":"almalinux-docker","maj_min":"253:1","rm":False,"size":"1073741824","ro":False,"type":"lvm","mountpoints":["/opt/docker"],"size_bytes":1073741824},{"name":"almalinux-home","maj_min":"253:2","rm":False,"size":"5368709120","ro":False,"type":"lvm","mountpoints":["/home"],"size_bytes":5368709120},{"name":"almalinux-opt","maj_min":"253:3","rm":False,"size":"9017753600","ro":False,"type":"lvm","mountpoints":["/var/lib/kafka","/opt"],"size_bytes":9017753600},{"name":"sr0","maj_min":"11:0","rm":True,"size":"1073741312","ro":False,"type":"rom","mountpoints":[],"size_bytes":1073741312}]
        self.assertEqual(jc.parsers.lsblk.parse(data, quiet=True), expected)

    def test_lsblk_invisible_separator(self):
        """
        Test 'lsblk' with a U+2063 invisible separator in a label
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.generic_lsblk_invisible_separator, quiet=True), self.generic_lsblk_invisible_separator_json)

    def test_lsblk_wide_chars(self):
        """
        Test 'lsblk' with wide, combining and zero-width characters in labels
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.generic_lsblk_wide_chars, quiet=True), self.generic_lsblk_wide_chars_json)

    def test_lsblk_zero_width(self):
        """
        Test 'lsblk' with a zero-width space at the end of a full-width label
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.generic_lsblk_zero_width, quiet=True), self.generic_lsblk_zero_width_json)

    def test_lsblk_wcwidth(self):
        """
        Test 'lsblk' with labels that hold nonspacing and enclosing marks with combining class 0, Hangul Jamo, symbols that glibc counts as wide and a soft hyphen
        """
        self.assertEqual(jc.parsers.lsblk.parse(self.generic_lsblk_wcwidth, quiet=True), self.generic_lsblk_wcwidth_json)

    def test_lsblk_tree_multiple_mountpoints_non_last(self):
        """
        Test 'lsblk' with ASCII and Unicode tree output where devices that are not last have several mountpoints
        """
        data = (
            'NAME      MAJ:MIN RM SIZE RO TYPE MOUNTPOINTS\n'
            'sda         8:0    0  20G  0 disk\n'
            '|-sda1      8:1    0   1G  0 part /boot\n'
            '|                                 /boot2\n'
            '|-sda2      8:2    0   1G  0 part\n'
            '| |-vg-a  253:0    0   1G  0 lvm  /a\n'
            '| |                               /b\n'
            '| `-vg-b  253:1    0   1G  0 lvm  /c\n'
            '`-sda3      8:3    0   1G  0 part /x\n'
        )
        unicode_data = data.replace('|-', '\u251c\u2500').replace('`-', '\u2514\u2500').replace('|', '\u2502')
        expected = [
            ('sda', []),
            ('sda1', ['/boot', '/boot2']),
            ('sda2', []),
            ('vg-a', ['/a', '/b']),
            ('vg-b', ['/c']),
            ('sda3', ['/x'])
        ]

        for text in (data, unicode_data):
            result = jc.parsers.lsblk.parse(text, quiet=True)
            self.assertEqual([(d['name'], d['mountpoints']) for d in result], expected)

    def test_lsblk_orphan_continuation_line(self):
        """
        Test 'lsblk' with a mountpoint continuation line before any device
        """
        data = (
            'NAME MAJ:MIN RM SIZE RO TYPE MOUNTPOINTS\n'
            '|                           /orphan\n'
            'sda    8:0    0  20G  0 disk /x\n'
        )
        result = jc.parsers.lsblk.parse(data, quiet=True)
        self.assertEqual([(d['name'], d['mountpoints']) for d in result], [('sda', ['/x'])])


    def test_lsblk_missing_header(self):
        """
        Test lsblk output whose header line is missing, and text that is not
        lsblk output: a ParseError is raised instead of returning no rows
        """
        for data in ['sda      8:0   0  20G  0 disk\nsda1     8:1   0  10G  0 part\n', 'hello world\nfoo bar\n']:
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.lsblk.parse(data, quiet=True)

    def test_lsblk_o_without_name_column(self):
        """
        Test 'lsblk -o SIZE,TYPE,MOUNTPOINTS' (util-linux 2.41), which has no
        NAME column, and a device with two mount points, where the second one
        is printed on its own line
        """
        data = (
            '  SIZE TYPE MOUNTPOINTS\n'
            '931.5G disk \n'
            '  600M part /boot/efi\n'
            '    2G part /boot\n'
            '928.9G part \n'
            '  7.7G disk [SWAP]\n'
            '   15G lvm  /\n'
        )
        result = jc.parsers.lsblk.parse(data, quiet=True)
        self.assertEqual(
            [(x['size'], x['type'], x['mountpoints']) for x in result],
            [('931.5G', 'disk', []), ('600M', 'part', ['/boot/efi']), ('2G', 'part', ['/boot']),
             ('928.9G', 'part', []), ('7.7G', 'disk', ['[SWAP]']), ('15G', 'lvm', ['/'])]
        )

        data = '  SIZE TYPE MOUNTPOINTS\n928.9G part /home\n            /\n  7.7G disk [SWAP]\n'
        result = jc.parsers.lsblk.parse(data, quiet=True)
        self.assertEqual([x['mountpoints'] for x in result], [['/home', '/'], ['[SWAP]']])

    def test_lsblk_blank_size_columns(self):
        """
        Test 'lsblk -O' on Ubuntu 18.04, where size columns can be blank for some partitions
        """
        data = (
            'NAME     SIZE TYPE DISC-ALN DISC-GRAN DISC-MAX DISC-ZERO\n'
            'sda    931.5G disk        0        4K       2G         0\n'
            '`-sda1   600M part        0                            0\n'
        )
        result = jc.parsers.lsblk.parse(data, quiet=True)
        self.assertEqual([(x['name'], x['size_bytes'], x['disc_gran'], x['disc_gran_bytes']) for x in result],
                         [('sda', 1000190509056, '4K', 4096), ('sda1', 629145600, None, None)])

    def test_lsblk_r(self):
        """
        Test 'lsblk -r' and 'lsblk -rf' on Ubuntu 24.04 (util-linux 2.39.3), which don't
        align the columns and print the spaces and newlines of a value as escapes
        """
        data = (
            'NAME MAJ:MIN RM SIZE RO TYPE MOUNTPOINTS\n'
            'loop0 7:0 0 64M 0 loop /tmp/mntb\\x0a/tmp/mnt\\x20a\n'
            'zram0 253:0 0 0B 0 disk \n'
            'vda 254:0 0 256G 0 disk /\n'
        )
        expected = [
            {'name': 'loop0', 'maj_min': '7:0', 'rm': False, 'size': '64M', 'size_bytes': 67108864, 'ro': False,
             'type': 'loop', 'mountpoints': ['/tmp/mntb', '/tmp/mnt a']},
            {'name': 'zram0', 'maj_min': '253:0', 'rm': False, 'size': '0B', 'size_bytes': 0, 'ro': False,
             'type': 'disk', 'mountpoints': []},
            {'name': 'vda', 'maj_min': '254:0', 'rm': False, 'size': '256G', 'size_bytes': 274877906944, 'ro': False,
             'type': 'disk', 'mountpoints': ['/']},
        ]
        self.assertEqual(jc.parsers.lsblk.parse(data, quiet=True), expected)

        data = (
            'NAME FSTYPE FSVER LABEL UUID FSAVAIL FSUSE% MOUNTPOINTS\n'
            'loop0     51.5M 0% /tmp/mntb\\x0a/tmp/mnt\\x20a\n'
            'vda     40.2G 11% /\n'
        )
        blank = {'fstype': None, 'fsver': None, 'label': None, 'uuid': None}
        expected = [
            {'name': 'loop0', **blank, 'fsavail': '51.5M', 'fsuse%': '0%', 'mountpoints': ['/tmp/mntb', '/tmp/mnt a']},
            {'name': 'vda', **blank, 'fsavail': '40.2G', 'fsuse%': '11%', 'mountpoints': ['/']},
        ]
        self.assertEqual(jc.parsers.lsblk.parse(data, quiet=True), expected)

    def test_lsblk_r_escapes(self):
        """
        Test the escapes of 'lsblk -r' for the spaces, backslashes, and UTF-8 bytes of a label
        """
        data = 'NAME LABEL MOUNTPOINT\nloop0 my\\x20\\xc3\\xa9\\x5cvol /tmp/mnt\\x20a\nloop1  \n'
        result = jc.parsers.lsblk.parse(data, quiet=True)
        self.assertEqual(result, [{'name': 'loop0', 'label': 'my \u00e9\\vol', 'mountpoint': '/tmp/mnt a'},
                                  {'name': 'loop1', 'label': None, 'mountpoint': None}])


if __name__ == '__main__':
    unittest.main()
