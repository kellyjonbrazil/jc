import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_version

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_version': (
                'fixtures/linux-proc/version',
                'fixtures/linux-proc/version.json'),
            'proc_version2': (
                'fixtures/linux-proc/version2',
                'fixtures/linux-proc/version2.json'),
            'proc_version3': (
                'fixtures/linux-proc/version3',
                'fixtures/linux-proc/version3.json'),
            'proc_version_long': (
                'fixtures/generic/proc-version-long.out',
                'fixtures/generic/proc-version-long.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_version_nodata(self):
        """
        Test 'proc_version' with no data
        """
        self.assertEqual(jc.parsers.proc_version.parse('', quiet=True), {})

    def test_proc_version(self):
        """
        Test '/proc/version'
        """
        self.assertEqual(jc.parsers.proc_version.parse(self.f_in['proc_version'], quiet=True),
                                                       self.f_json['proc_version'])

    def test_proc_version2(self):
        """
        Test '/proc/version' #2
        """
        self.assertEqual(jc.parsers.proc_version.parse(self.f_in['proc_version2'], quiet=True),
                                                       self.f_json['proc_version2'])

    def test_proc_version3(self):
        """
        Test '/proc/version' #3
        """
        self.assertEqual(jc.parsers.proc_version.parse(self.f_in['proc_version3'], quiet=True),
                                                       self.f_json['proc_version3'])

    def test_proc_version_long(self):
        """
        Test '/proc/version' with a long build number and flags
        """
        self.assertEqual(jc.parsers.proc_version.parse(self.f_in['proc_version_long'], quiet=True),
                                                       self.f_json['proc_version_long'])

    def test_proc_version_debian_date(self):
        """
        Test '/proc/version' with the date format Debian uses
        """
        data = 'Linux version 6.1.0-18-amd64 (debian-kernel@lists.debian.org) (gcc-12 (Debian 12.2.0-14) 12.2.0, GNU ld (GNU Binutils for Debian) 2.40) #1 SMP PREEMPT_DYNAMIC Debian 6.1.76-1 (2024-02-01)\n'
        self.assertEqual(jc.parsers.proc_version.parse(data, quiet=True), {
            'version': '6.1.0-18-amd64',
            'email': 'debian-kernel@lists.debian.org',
            'gcc': 'gcc-12 (Debian 12.2.0-14) 12.2.0, GNU ld (GNU Binutils for Debian) 2.40',
            'build': '#1',
            'flags': 'SMP PREEMPT_DYNAMIC Debian 6.1.76-1',
            'date': '2024-02-01'
        })

    def test_proc_version_prefixed_compiler(self):
        """
        Test '/proc/version' when the compiler name has a target prefix, as on Ubuntu
        """
        data = 'Linux version 6.8.0-90-generic (buildd@lcy02-amd64-026) (x86_64-linux-gnu-gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04) 13.3.0, GNU ld (GNU Binutils for Ubuntu) 2.42) #91-Ubuntu SMP PREEMPT_DYNAMIC Tue Nov 18 14:14:30 UTC 2025\n'
        self.assertEqual(jc.parsers.proc_version.parse(data, quiet=True), {
            'version': '6.8.0-90-generic',
            'email': 'buildd@lcy02-amd64-026',
            'gcc': 'x86_64-linux-gnu-gcc-13 (Ubuntu 13.3.0-6ubuntu2~24.04) 13.3.0, GNU ld (GNU Binutils for Ubuntu) 2.42',
            'build': '#91-Ubuntu',
            'flags': 'SMP PREEMPT_DYNAMIC',
            'date': 'Tue Nov 18 14:14:30 UTC 2025'
        })

    def test_proc_version_debian13_arm64(self):
        """
        Test '/proc/version' of a Debian 13 arm64 kernel
        """
        data = 'Linux version 6.12.111+deb13-arm64 (debian-kernel@lists.debian.org) (aarch64-linux-gnu-gcc-14 (Debian 14.2.0-19) 14.2.0, GNU ld (GNU Binutils for Debian) 2.44) #1 SMP Debian 6.12.111-1 (2026-09-28)\n'
        self.assertEqual(jc.parsers.proc_version.parse(data, quiet=True), {
            'version': '6.12.111+deb13-arm64',
            'email': 'debian-kernel@lists.debian.org',
            'gcc': 'aarch64-linux-gnu-gcc-14 (Debian 14.2.0-19) 14.2.0, GNU ld (GNU Binutils for Debian) 2.44',
            'build': '#1',
            'flags': 'SMP Debian 6.12.111-1',
            'date': '2026-09-28'
        })

    def test_proc_version_clang(self):
        """
        Test '/proc/version' of a kernel built with clang
        """
        data = 'Linux version 7.3.9-1-cachyos (linux-cachyos@cachyos) (clang version 23.1.7, LLD 23.1.7) #1 SMP PREEMPT_DYNAMIC Wed, 16 Dec 2026 13:00:43 +0000\n'
        self.assertEqual(jc.parsers.proc_version.parse(data, quiet=True), {
            'version': '7.3.9-1-cachyos',
            'email': 'linux-cachyos@cachyos',
            'gcc': 'clang version 23.1.7, LLD 23.1.7',
            'build': '#1',
            'flags': 'SMP PREEMPT_DYNAMIC',
            'date': 'Wed, 16 Dec 2026 13:00:43 +0000'
        })

    def test_proc_version_alpine_date(self):
        """
        Test '/proc/version' with the date format Alpine uses
        """
        data = 'Linux version 6.12.58-0-lts (buildozer@build-3-22-x86_64) (gcc (Alpine 14.2.0) 14.2.0, GNU ld (GNU Binutils) 2.44) #1-Alpine SMP PREEMPT_DYNAMIC 2025-11-17 10:33:57\n'
        self.assertEqual(jc.parsers.proc_version.parse(data, quiet=True), {
            'version': '6.12.58-0-lts',
            'email': 'buildozer@build-3-22-x86_64',
            'gcc': 'gcc (Alpine 14.2.0) 14.2.0, GNU ld (GNU Binutils) 2.44',
            'build': '#1-Alpine',
            'flags': 'SMP PREEMPT_DYNAMIC',
            'date': '2025-11-17 10:33:57'
        })

    def test_proc_version_proxmox_date(self):
        """
        Test '/proc/version' with the date format Proxmox uses
        """
        data = 'Linux version 7.3.9-1-pve (build@proxmox) (gcc (Debian 14.2.0-19) 14.2.0, GNU ld (GNU Binutils for Debian) 2.44) #1 SMP PREEMPT_DYNAMIC PMX 7.3.9-1 (2026-12-14T22:18Z)\n'
        self.assertEqual(jc.parsers.proc_version.parse(data, quiet=True), {
            'version': '7.3.9-1-pve',
            'email': 'build@proxmox',
            'gcc': 'gcc (Debian 14.2.0-19) 14.2.0, GNU ld (GNU Binutils for Debian) 2.44',
            'build': '#1',
            'flags': 'SMP PREEMPT_DYNAMIC PMX 7.3.9-1',
            'date': '2026-12-14T22:18Z'
        })


if __name__ == '__main__':
    unittest.main()
