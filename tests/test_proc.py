import os
import unittest
import unittest.mock
import json
from typing import Dict
import jc.parsers.proc
import jc.parsers.proc_locks
import jc.parsers.proc_net_ipv6_route
import jc.parsers.proc_net_tcp
import jc.parsers.proc_net_udp
import jc.parsers.proc_pid_fdinfo
import jc.parsers.proc_pid_maps
import jc.parsers.proc_pid_mountinfo
import jc.parsers.proc_pid_numa_maps
import jc.parsers.proc_pid_smaps
import jc.parsers.proc_version
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    """
    These tests replicate the individual /proc file module tests, but the purpose
    is different. These tests ensure the file signature matching engine in the
    /proc parser module sends the user input to the correct parser.

    Signature match regex can be order dependent, so these tests make sure we
    don't break anything when adding/removing/re-ordering the signature regexes.
    """
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_buddyinfo': (
                'fixtures/linux-proc/buddyinfo',
                'fixtures/linux-proc/buddyinfo.json'),
            'proc_consoles': (
                'fixtures/linux-proc/consoles',
                'fixtures/linux-proc/consoles.json'),
            'proc_consoles2': (
                'fixtures/linux-proc/consoles2',
                'fixtures/linux-proc/consoles2.json'),
            'proc_consoles_nbcon': (
                'fixtures/linux-proc/consoles_nbcon',
                'fixtures/linux-proc/consoles_nbcon.json'),
            'proc_cpuinfo': (
                'fixtures/linux-proc/cpuinfo',
                'fixtures/linux-proc/cpuinfo.json'),
            'proc_cpuinfo2': (
                'fixtures/linux-proc/cpuinfo2',
                'fixtures/linux-proc/cpuinfo2.json'),
            'proc_cpuinfo_empty_bugs': (
                'fixtures/linux-proc/cpuinfo_empty_bugs',
                'fixtures/linux-proc/cpuinfo_empty_bugs.json'),
            'proc_crypto': (
                'fixtures/linux-proc/crypto',
                'fixtures/linux-proc/crypto.json'),
            'proc_devices': (
                'fixtures/linux-proc/devices',
                'fixtures/linux-proc/devices.json'),
            'proc_diskstats': (
                'fixtures/linux-proc/diskstats',
                'fixtures/linux-proc/diskstats.json'),
            'proc_filesystems': (
                'fixtures/linux-proc/filesystems',
                'fixtures/linux-proc/filesystems.json'),
            'proc_interrupts': (
                'fixtures/linux-proc/interrupts',
                'fixtures/linux-proc/interrupts.json'),
            'proc_iomem': (
                'fixtures/linux-proc/iomem',
                'fixtures/linux-proc/iomem.json'),
            'proc_ioports': (
                'fixtures/linux-proc/ioports',
                'fixtures/linux-proc/ioports.json'),
            'proc_ioports_no_pci': (
                'fixtures/linux-proc/ioports_no_pci',
                'fixtures/linux-proc/ioports_no_pci.json'),
            'proc_loadavg': (
                'fixtures/linux-proc/loadavg',
                'fixtures/linux-proc/loadavg.json'),
            'proc_locks': (
                'fixtures/linux-proc/locks',
                'fixtures/linux-proc/locks.json'),
            'proc_locks_blocked': (
                'fixtures/linux-proc/locks_blocked',
                'fixtures/linux-proc/locks_blocked.json'),
            'proc_locks_lease': (
                'fixtures/linux-proc/locks_lease',
                'fixtures/linux-proc/locks_lease.json'),
            'proc_meminfo': (
                'fixtures/linux-proc/meminfo',
                'fixtures/linux-proc/meminfo.json'),
            'proc_modules': (
                'fixtures/linux-proc/modules',
                'fixtures/linux-proc/modules.json'),
            'proc_mtrr': (
                'fixtures/linux-proc/mtrr',
                'fixtures/linux-proc/mtrr.json'),
            'proc_pagetypeinfo': (
                'fixtures/linux-proc/pagetypeinfo',
                'fixtures/linux-proc/pagetypeinfo.json'),
            'proc_partitions': (
                'fixtures/linux-proc/partitions',
                'fixtures/linux-proc/partitions.json'),
            'proc_slabinfo': (
                'fixtures/linux-proc/slabinfo',
                'fixtures/linux-proc/slabinfo.json'),
            'proc_slabinfo_colon_in_name': (
                'fixtures/linux-proc/slabinfo_colon_in_name',
                'fixtures/linux-proc/slabinfo_colon_in_name.json'),
            'proc_softirqs': (
                'fixtures/linux-proc/softirqs',
                'fixtures/linux-proc/softirqs.json'),
            'proc_stat': (
                'fixtures/linux-proc/stat',
                'fixtures/linux-proc/stat.json'),
            'proc_stat2': (
                'fixtures/linux-proc/stat2',
                'fixtures/linux-proc/stat2.json'),
            'proc_swaps': (
                'fixtures/linux-proc/swaps',
                'fixtures/linux-proc/swaps.json'),
            'proc_uptime': (
                'fixtures/linux-proc/uptime',
                'fixtures/linux-proc/uptime.json'),
            'proc_version': (
                'fixtures/linux-proc/version',
                'fixtures/linux-proc/version.json'),
            'proc_version2': (
                'fixtures/linux-proc/version2',
                'fixtures/linux-proc/version2.json'),
            'proc_version3': (
                'fixtures/linux-proc/version3',
                'fixtures/linux-proc/version3.json'),
            'proc_vmallocinfo': (
                'fixtures/linux-proc/vmallocinfo',
                'fixtures/linux-proc/vmallocinfo.json'),
            'proc_vmstat': (
                'fixtures/linux-proc/vmstat',
                'fixtures/linux-proc/vmstat.json'),
            'proc_zoneinfo': (
                'fixtures/linux-proc/zoneinfo',
                'fixtures/linux-proc/zoneinfo.json'),
            'proc_zoneinfo2': (
                'fixtures/linux-proc/zoneinfo2',
                'fixtures/linux-proc/zoneinfo2.json'),

            'proc_driver_rtc': (
                'fixtures/linux-proc/driver_rtc',
                'fixtures/linux-proc/driver_rtc.json'),

            'proc_net_arp': (
                'fixtures/linux-proc/net_arp',
                'fixtures/linux-proc/net_arp.json'),
            'proc_net_dev_mcast': (
                'fixtures/linux-proc/net_dev_mcast',
                'fixtures/linux-proc/net_dev_mcast.json'),
            'proc_net_dev': (
                'fixtures/linux-proc/net_dev',
                'fixtures/linux-proc/net_dev.json'),
            'proc_net_if_inet6': (
                'fixtures/linux-proc/net_if_inet6',
                'fixtures/linux-proc/net_if_inet6.json'),
            'proc_net_if_inet6_hex_prefix': (
                'fixtures/linux-proc/net_if_inet6_hex_prefix',
                'fixtures/linux-proc/net_if_inet6_hex_prefix.json'),
            'proc_net_igmp': (
                'fixtures/linux-proc/net_igmp',
                'fixtures/linux-proc/net_igmp.json'),
            'proc_net_igmp_more': (
                'fixtures/linux-proc/net_igmp_more',
                'fixtures/linux-proc/net_igmp_more.json'),
            'proc_net_igmp_long_name': (
                'fixtures/linux-proc/net_igmp_long_name',
                'fixtures/linux-proc/net_igmp_long_name.json'),
            'proc_net_igmp6': (
                'fixtures/linux-proc/net_igmp6',
                'fixtures/linux-proc/net_igmp6.json'),
            'proc_net_ipv6_route': (
                'fixtures/linux-proc/net_ipv6_route',
                'fixtures/linux-proc/net_ipv6_route.json'),
            'proc_net_ipv6_route_hex_prefix': (
                'fixtures/linux-proc/net_ipv6_route_hex_prefix',
                'fixtures/linux-proc/net_ipv6_route_hex_prefix.json'),
            'proc_net_netlink': (
                'fixtures/linux-proc/net_netlink',
                'fixtures/linux-proc/net_netlink.json'),
            'proc_net_netstat': (
                'fixtures/linux-proc/net_netstat',
                'fixtures/linux-proc/net_netstat.json'),
            'proc_net_packet': (
                'fixtures/linux-proc/net_packet',
                'fixtures/linux-proc/net_packet.json'),
            'proc_net_packet2': (
                'fixtures/linux-proc/net_packet2',
                'fixtures/linux-proc/net_packet2.json'),
            'proc_net_protocols': (
                'fixtures/linux-proc/net_protocols',
                'fixtures/linux-proc/net_protocols.json'),
            'proc_net_protocols2': (
                'fixtures/linux-proc/net_protocols2',
                'fixtures/linux-proc/net_protocols2.json'),
            'proc_net_route': (
                'fixtures/linux-proc/net_route',
                'fixtures/linux-proc/net_route.json'),
            'proc_net_tcp': (
                'fixtures/linux-proc/net_tcp',
                'fixtures/linux-proc/net_tcp.json'),
            'proc_net_tcp6': (
                'fixtures/linux-proc/net_tcp6',
                'fixtures/linux-proc/net_tcp6.json'),
            'proc_net_udp': (
                'fixtures/linux-proc/net_udp',
                'fixtures/linux-proc/net_udp.json'),
            'proc_net_udp6': (
                'fixtures/linux-proc/net_udp6',
                'fixtures/linux-proc/net_udp6.json'),
            'proc_net_unix': (
                'fixtures/linux-proc/net_unix',
                'fixtures/linux-proc/net_unix.json'),
            'proc_net_wireless': (
                'fixtures/linux-proc/net_wireless',
                'fixtures/linux-proc/net_wireless.json'),

            'proc_pid_fdinfo': (
                'fixtures/linux-proc/pid_fdinfo',
                'fixtures/linux-proc/pid_fdinfo.json'),
            'proc_pid_fdinfo_dma': (
                'fixtures/linux-proc/pid_fdinfo_dma',
                'fixtures/linux-proc/pid_fdinfo_dma.json'),
            'proc_pid_fdinfo_epoll': (
                'fixtures/linux-proc/pid_fdinfo_epoll',
                'fixtures/linux-proc/pid_fdinfo_epoll.json'),
            'proc_pid_fdinfo_fanotify': (
                'fixtures/linux-proc/pid_fdinfo_fanotify',
                'fixtures/linux-proc/pid_fdinfo_fanotify.json'),
            'proc_pid_fdinfo_inotify': (
                'fixtures/linux-proc/pid_fdinfo_inotify',
                'fixtures/linux-proc/pid_fdinfo_inotify.json'),
            'proc_pid_fdinfo_timerfd': (
                'fixtures/linux-proc/pid_fdinfo_timerfd',
                'fixtures/linux-proc/pid_fdinfo_timerfd.json'),
            'proc_pid_io': (
                'fixtures/linux-proc/pid_io',
                'fixtures/linux-proc/pid_io.json'),
            'proc_pid_maps': (
                'fixtures/linux-proc/pid_maps',
                'fixtures/linux-proc/pid_maps.json'),
            'proc_pid_maps_non_pie': (
                'fixtures/linux-proc/pid_maps_non_pie',
                'fixtures/linux-proc/pid_maps_non_pie.json'),
            'proc_pid_mountinfo': (
                'fixtures/linux-proc/pid_mountinfo',
                'fixtures/linux-proc/pid_mountinfo.json'),
            'proc_pid_numa_maps': (
                'fixtures/linux-proc/pid_numa_maps',
                'fixtures/linux-proc/pid_numa_maps.json'),
            'proc_pid_numa_maps_bind': (
                'fixtures/linux-proc/pid_numa_maps_bind',
                'fixtures/linux-proc/pid_numa_maps_bind.json'),
            'proc_pid_smaps': (
                'fixtures/linux-proc/pid_smaps',
                'fixtures/linux-proc/pid_smaps.json'),
            'proc_pid_smaps_non_pie': (
                'fixtures/linux-proc/pid_smaps_non_pie',
                'fixtures/linux-proc/pid_smaps_non_pie.json'),
            'proc_pid_smaps_rollup': (
                'fixtures/linux-proc/pid_smaps_rollup',
                'fixtures/linux-proc/pid_smaps_rollup.json'),
            'proc_pid_stat': (
                'fixtures/linux-proc/pid_stat',
                'fixtures/linux-proc/pid_stat.json'),
            'pid_stat_signed_fields': (
                'fixtures/linux-proc/pid_stat_signed_fields',
                'fixtures/linux-proc/pid_stat_signed_fields.json'),
            'pid_stat_w_space_and_nl_in_comm': (
                'fixtures/linux-proc/pid_stat_w_space_and_nl_in_comm',
                'fixtures/linux-proc/pid_stat_w_space_and_nl_in_comm.json'),
            'proc_pid_stat_hack': (
                'fixtures/linux-proc/pid_stat_hack',
                'fixtures/linux-proc/pid_stat_hack.json'),
            'proc_pid_statm': (
                'fixtures/linux-proc/pid_statm',
                'fixtures/linux-proc/pid_statm.json'),
            'proc_pid_status': (
                'fixtures/linux-proc/pid_status',
                'fixtures/linux-proc/pid_status.json'),
            'proc_pid_status_empty_name': (
                'fixtures/linux-proc/pid_status_empty_name',
                'fixtures/linux-proc/pid_status_empty_name.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_nodata(self):
        """
        Test proc parser with no data
        """
        self.assertRaises(ParseError, jc.parsers.proc.parse, '', quiet=True)

    def test_proc_file_signature_detection(self):
        """
        Test proc parser file signature detection
        """
        for in_, expected in zip(self.f_in.keys(), self.f_json.keys()):
            self.assertEqual(jc.parsers.proc.parse(self.f_in[in_], quiet=True),
                                                   self.f_json[expected])

    def test_proc_file_signature_detection_crlf(self):
        """
        Test proc parser file signature detection with CRLF line endings
        """
        for name, data in self.f_in.items():
            # this fixture deliberately contains a newline inside the comm field
            if name == 'pid_stat_w_space_and_nl_in_comm':
                continue

            crlf_data = data.replace('\r\n', '\n').replace('\n', '\r\n')
            self.assertEqual(jc.parsers.proc.parse(crlf_data, quiet=True),
                             jc.parsers.proc.parse(data, quiet=True),
                             f'CRLF input was not detected as {name}')

    def test_proc_file_signature_detection_long_fields(self):
        """
        Test proc parser file signature detection on files with a long field
        """
        fixtures = {
            'fixtures/generic/proc-pid-fdinfo-long-epoll.out': jc.parsers.proc_pid_fdinfo,
            'fixtures/generic/proc-pid-mountinfo-long-optional.out': jc.parsers.proc_pid_mountinfo,
            'fixtures/generic/proc-version-long.out': jc.parsers.proc_version
        }

        for filepath, parser in fixtures.items():
            with open(os.path.join(THIS_DIR, filepath), 'r', encoding='utf-8') as f:
                data = f.read()
            self.assertEqual(jc.parsers.proc.parse(data, quiet=True), parser.parse(data, quiet=True))


    def test_proc_file_signature_detection_net_tcp_udp_header_only(self):
        """
        Test proc parser file signature detection on tcp and udp files with only a header line
        """
        fixtures = {
            'proc_net_tcp': jc.parsers.proc_net_tcp,
            'proc_net_tcp6': jc.parsers.proc_net_tcp,
            'proc_net_udp': jc.parsers.proc_net_udp,
            'proc_net_udp6': jc.parsers.proc_net_udp
        }

        for name, parser in fixtures.items():
            header = self.f_in[name].split('\n', 1)[0]
            for data in (header, header + '\n'):
                with unittest.mock.patch.object(parser, 'parse', return_value=['matched']) as mock_parse:
                    self.assertEqual(jc.parsers.proc.parse(data, quiet=True), ['matched'])
                    mock_parse.assert_called_once()


    def test_proc_file_signature_detection_first_line_variants(self):
        """
        Test proc parser file signature detection on first lines that the file's own parser accepts
        """
        zeros = '0' * 32
        first_lines = {
            jc.parsers.proc_locks: (
                '1: DELEG  ACTIVE    READ 131 00:30:141102 0 EOF\n',
                '1: LEASE  BREAKING  UNLCK 131 00:30:141102 0 EOF\n'),
            jc.parsers.proc_net_ipv6_route: (
                zeros + ' 00 ' + zeros + ' 00 ' + zeros + ' ffffffff 00000001 00000000 00200200 loopback0\n',),
            jc.parsers.proc_pid_maps: (
                '55bc68a22000-55bc68a24000 r--p 00000000 103:02 134714                    /usr/bin/sleep\n',),
            jc.parsers.proc_pid_numa_maps: (
                '55bc68a22000 prefer:0 file=/usr/bin/sleep mapped=2 N0=2 kernelpagesize_kB=4\n',
                '55bc68a22000 interleave:0-1 file=/usr/bin/sleep mapped=2 N0=2 kernelpagesize_kB=4\n',
                '55bc68a22000 weighted interleave:0-1 file=/usr/bin/sleep mapped=2 N0=2 kernelpagesize_kB=4\n',
                '55bc68a22000 local file=/usr/bin/sleep mapped=2 N0=2 kernelpagesize_kB=4\n'),
            jc.parsers.proc_pid_smaps: (
                '100000000000-100000001000 rw-p 00000000 00:00 0 \nSize:                  4 kB\n',
                '55bc68a22000-55bc68a24000 r--p 00000000 103:02 134714                    /usr/bin/sleep\nSize:                  8 kB\n')
        }

        for parser, lines in first_lines.items():
            for data in lines:
                with unittest.mock.patch.object(parser, 'parse', return_value=['matched']) as mock_parse:
                    self.assertEqual(jc.parsers.proc.parse(data, quiet=True), ['matched'])
                    mock_parse.assert_called_once()


if __name__ == '__main__':
    unittest.main()
