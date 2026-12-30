import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.ss

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ss-sudo-a.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ss_sudo_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ss-sudo-a.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ss_sudo_a = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ss-sudo-tulpen.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ss_sudo_tulpen = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-wide.out'), 'r', encoding='utf-8') as f:
        ss_wide = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/ss-sudo-tulnpe.out'), 'r', encoding='utf-8') as f:
        debian_12_ss_sudo_tulnpe = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-users-edge-cases.out'), 'r', encoding='utf-8') as f:
        ss_users_edge_cases = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-padded-opts.out'), 'r', encoding='utf-8') as f:
        ss_padded_opts = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-users-unclosed.out'), 'r', encoding='utf-8') as f:
        ss_users_unclosed = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-cgroup-spaces.out'), 'r', encoding='utf-8') as f:
        ss_cgroup_spaces = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ss-sudo-a.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ss_sudo_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ss-sudo-a.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ss_sudo_a_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ss-sudo-tulpen.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ss_sudo_tulpen_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-wide.json'), 'r', encoding='utf-8') as f:
        ss_wide_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/ss-sudo-tulnpe.json'), 'r', encoding='utf-8') as f:
        debian_12_ss_sudo_tulnpe_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-users-edge-cases.json'), 'r', encoding='utf-8') as f:
        ss_users_edge_cases_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-padded-opts.json'), 'r', encoding='utf-8') as f:
        ss_padded_opts_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-users-unclosed.json'), 'r', encoding='utf-8') as f:
        ss_users_unclosed_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-cgroup-spaces.json'), 'r', encoding='utf-8') as f:
        ss_cgroup_spaces_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-service-port-names.out'), 'r', encoding='utf-8') as f:
        generic_ss_service_port_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-service-port-names.json'), 'r', encoding='utf-8') as f:
        generic_ss_service_port_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-port-process-header.out'), 'r', encoding='utf-8') as f:
        generic_ss_port_process_header = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-port-process-header.json'), 'r', encoding='utf-8') as f:
        generic_ss_port_process_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-unix-name-spaces.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_unix_name_spaces = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-unix-name-spaces.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_unix_name_spaces_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-unix-name-trailing-space.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_unix_name_trailing_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-unix-name-trailing-space.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_unix_name_trailing_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-full-columns.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_full_columns = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-full-columns.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_full_columns_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-detail-lines.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_detail_lines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-detail-lines.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_detail_lines_json = json.loads(f.read())

    def test_ss_no_netid_column(self):
        """
        Test 'ss -tln', which leaves out the Netid column
        """
        data = (
            'State  Recv-Q Send-Q Local Address:Port  Peer Address:Port\n'
            'LISTEN 0      4096         0.0.0.0:22         0.0.0.0:*   \n'
        )
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True), [{
            'state': 'LISTEN', 'recv_q': 0, 'send_q': 4096,
            'local_address': '0.0.0.0', 'local_port': '22', 'peer_address': '0.0.0.0',
            'peer_port': '*', 'local_port_num': 22
        }])

    def test_ss_no_netid_column_unix(self):
        """
        Test 'ss -A unix_stream -a', which also leaves out the Netid column
        """
        data = (
            'State  Recv-Q Send-Q        Local Address:Port     Peer Address:Port    \n'
            'LISTEN 0      4096   /run/systemd/private 20472               * 0       \n'
        )
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True), [{
            'state': 'LISTEN', 'recv_q': 0, 'send_q': 4096, 'local_port': '20472',
            'peer_address': '*', 'peer_port': '0', 'path': '/run/systemd/private',
            'local_port_num': 20472, 'peer_port_num': 0
        }])

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-netlink-connected.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_netlink_connected = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-netlink-connected.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_netlink_connected_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-address-port-netids.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_address_port_netids = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-address-port-netids.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_address_port_netids_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-nl-sctp-captured.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_nl_sctp_captured = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-nl-sctp-captured.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_nl_sctp_captured_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-unix-name-users.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_unix_name_users = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-unix-name-users.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_unix_name_users_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-sctp-assoc-captured.out'), 'r', encoding='utf-8') as f:
        generic_ss_linux_sctp_assoc_captured = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ss-linux-sctp-assoc-captured.json'), 'r', encoding='utf-8') as f:
        generic_ss_linux_sctp_assoc_captured_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ss-xlp-unix-names.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ss_xlp_unix_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ss-xlp-unix-names.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ss_xlp_unix_names_json = json.loads(f.read())

    def test_ss_nodata(self):
        """
        Test 'ss' with no data
        """
        self.assertEqual(jc.parsers.ss.parse('', quiet=True), [])

    def test_ss_sudo_a_centos_7_7(self):
        """
        Test 'sudo ss -a' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ss.parse(self.centos_7_7_ss_sudo_a, quiet=True), self.centos_7_7_ss_sudo_a_json)

    def test_ss_sudo_a_ubuntu_18_4(self):
        """
        Test 'sudo ss -a' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ss.parse(self.ubuntu_18_4_ss_sudo_a, quiet=True), self.ubuntu_18_4_ss_sudo_a_json)

    def test_ss_sudo_tulpen_ubuntu_18_4(self):
        """
        Test 'sudo ss -tulpen' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ss.parse(self.ubuntu_18_4_ss_sudo_tulpen, quiet=True), self.ubuntu_18_4_ss_sudo_tulpen_json)

    def test_ss_wide(self):
        """
        Test 'sudo ss' with wide format and lots of options
        """
        self.assertEqual(jc.parsers.ss.parse(self.ss_wide, quiet=True), self.ss_wide_json)

    def test_ss_sudo_tulnpe_debian_12(self):
        """
        Test 'sudo ss -tulnpe' on Debian 12 with awkward process names

        Three listeners whose command names exercise the users: parsing:
        one plain, one containing a space and a colon, and one containing a
        parenthesis. Before the fix the space/colon name raised SyntaxError
        from ast.literal_eval and the parenthesis was silently rewritten to a
        bracket, so 'svc(1' was reported as 'svc[1'.
        """
        self.assertEqual(jc.parsers.ss.parse(self.debian_12_ss_sudo_tulnpe, quiet=True), self.debian_12_ss_sudo_tulnpe_json)

    def test_ss_users_edge_cases(self):
        """
        Test 'ss' users: parsing edge cases beyond the debian-12 fixture:

        - a process name that is itself wrapped in parens ('(sd-pam)', a
          real systemd user-session process name)
        - two users: records sharing one users:() block, both containing a
          space and a colon ('nginx: worker process', a real nginx name)
        - users: combined with timer: in the same opts field, and a process
          name containing balanced parens ('app(prod)')
        """
        self.assertEqual(jc.parsers.ss.parse(self.ss_users_edge_cases, quiet=True), self.ss_users_edge_cases_json)

    def test_ss_padded_opts(self):
        """
        Test 'ss' where the options region itself contains runs of two or more
        spaces, which newer iproute2 emits to align the users: column.

        The first two rows are the same socket with one space and with five;
        they must parse identically apart from ino and sk.
        """
        self.assertEqual(jc.parsers.ss.parse(self.ss_padded_opts, quiet=True), self.ss_padded_opts_json)

    def test_ss_padded_opts_matches_unpadded(self):
        """
        Padding is alignment, not data: widening the gap before ino: must not
        change how the row is parsed.
        """
        rows = jc.parsers.ss.parse(self.ss_padded_opts, quiet=True)
        unpadded, padded = rows[0]['opts'], rows[1]['opts']
        self.assertEqual(unpadded['process_id']['3241']['user'],
                         padded['process_id']['3242']['user'])
        self.assertEqual(unpadded['cgroup'], padded['cgroup'])
        self.assertEqual(sorted(unpadded), sorted(padded))

    def test_ss_users_unclosed(self):
        """
        Test 'ss' rows whose users: block is never closed, or holds a long
        run of '("' after its last complete record
        """
        self.assertEqual(jc.parsers.ss.parse(self.ss_users_unclosed, quiet=True), self.ss_users_unclosed_json)

    def test_ss_users_records(self):
        """
        Test 'ss' users: records: several records in one block, names that
        contain '("' or 'users:((', and a block that is only closed by '))'
        followed by a space or the end of the row
        """
        header = 'Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess\n'
        row = 'tcp   LISTEN 0      5            0.0.0.0:19001      0.0.0.0:*    '
        cases = {
            'users:(("a",pid=1,fd=2),("b",pid=3,fd=4))':
                {'1': {'user': 'a', 'file_descriptor': '2'},
                 '3': {'user': 'b', 'file_descriptor': '4'}},
            'users:(("("x",pid=7,fd=8),("users:((",pid=9,fd=10))':
                {'7': {'user': '("x', 'file_descriptor': '8'},
                 '9': {'user': 'users:((', 'file_descriptor': '10'}},
            'users:(("a))b",pid=11,fd=12)) ino:1':
                {'11': {'user': 'a))b', 'file_descriptor': '12'}}
        }

        for users, expected in cases.items():
            with self.subTest(users):
                opts = jc.parsers.ss.parse(header + row + users + '\n', quiet=True)[0]['opts']
                self.assertEqual(opts['process_id'], expected)


    def test_ss_cgroup_spaces(self):
        """
        Test 'ss -tulnpe' with cgroup paths that contain spaces and text in
        the form of other fields
        """
        self.assertEqual(jc.parsers.ss.parse(self.ss_cgroup_spaces, quiet=True), self.ss_cgroup_spaces_json)

    def test_ss_cgroup_fields_in_path(self):
        """
        Test 'ss -e' where the cgroup path contains uid:, ino: and users:
        text. The values ss printed for the socket are kept.
        """
        rows = jc.parsers.ss.parse(self.ss_cgroup_spaces, quiet=True)

        opts = rows[3]['opts']
        self.assertEqual(opts['uid_number'], '1000')
        self.assertEqual(opts['inode_number'], '2415307')
        self.assertEqual(opts['cgroup'], '/user.slice/user-1000.slice/user@1000.service/app.slice/my app uid:0 ino:30488 cgroup:/system.slice/ssh.service')

        opts = rows[4]['opts']
        self.assertNotIn('process_id', opts)
        self.assertEqual(opts['inode_number'], '2415308')
        self.assertEqual(opts['cgroup'], '/user.slice/user-1000.slice/user@1000.service/app.slice/web users:(("sshd",pid=1161,fd=3)) timer:x')

        # the key renames do not change the path
        self.assertEqual(rows[1]['opts']['cgroup'], '/system.slice/squid.service')

    def test_ss_cgroup_trailing_tokens(self):
        """
        Test 'ss -e' with the tokens printed after the cgroup path: v6only,
        fwmark, the shutdown markers, and the one-line (-O) details after the
        marker, which are not options
        """
        header = 'Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess\n'
        row = 'tcp   LISTEN 0      5               [::]:19003         [::]:*    uid:1000 ino:5 sk:a006 '
        cases = {
            'cgroup:/a b <->': {'cgroup': '/a b'},
            'cgroup:/a b -->': {'cgroup': '/a b'},
            'cgroup:/a b <--': {'cgroup': '/a b'},
            'cgroup:/a b ---': {'cgroup': '/a b'},
            'cgroup:/a b v6only:1 <->': {'cgroup': '/a b', 'v6only': '1'},
            'cgroup:/a b fwmark:0x1f v6only:0 <->': {'cgroup': '/a b', 'fwmark': '0x1f', 'v6only': '0'},
            'cgroup:/a <-> uid:0 <->': {'cgroup': '/a <-> uid:0'},
            'cgroup:/a <-> uid:0': {'cgroup': '/a <-> uid:0'},
            'cgroup:/a b <-> skmem:(r0,rb131072) ts sack cubic wscale:7,7':
                {'cgroup': '/a b'}
        }

        for opts_text, expected in cases.items():
            with self.subTest(opts_text):
                opts = jc.parsers.ss.parse(header + row + opts_text + '\n', quiet=True)[0]['opts']
                expected.update({'uid_number': '1000', 'inode_number': '5', 'cookie': 'a006'})
                self.assertEqual(opts, expected)

    def test_ss_service_port_names(self):
        """
        Test 'ss' with service names that contain digits as ports
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_service_port_names, quiet=True), self.generic_ss_service_port_names_json)

    def test_ss_port_process_header(self):
        """
        Test 'ss' with a 'Port Process' header written with a space
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_port_process_header, quiet=True), self.generic_ss_port_process_header_json)


    def test_ss_unix_name_spaces(self):
        """
        Test 'ss -a' with netlink and unix socket names that contain spaces
        before ordinary unix socket rows
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_unix_name_spaces, quiet=True), self.generic_ss_linux_unix_name_spaces_json)

    def test_ss_unix_name_spaces_unaligned(self):
        """
        Test 'ss -a' on Centos 7.7 with an added unix socket row whose name
        contains a space: the other records do not change
        """
        lines = self.centos_7_7_ss_sudo_a.splitlines()
        first_unix = next(i for i, line in enumerate(lines) if line.startswith('u_'))
        lines.insert(first_unix, 'u_str  LISTEN     0      128    /tmp/a b 99999                  * 0')
        result = jc.parsers.ss.parse('\n'.join(lines), quiet=True)
        added = result.pop(first_unix - 1)
        self.assertEqual(result, self.centos_7_7_ss_sudo_a_json)
        self.assertEqual((added['path'], added['local_port'], added['peer_address'], added['peer_port']),
                         ('/tmp/a b', '99999', '*', '0'))

    def test_ss_unix_name_trailing_space(self):
        """
        Test 'ss -xlp' with unix socket names that end with a space or
        contain two spaces: each name is kept as ss printed it
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_unix_name_trailing_space, quiet=True), self.generic_ss_linux_unix_name_trailing_space_json)

        # a tab at the end of a name is kept as well
        data = self.generic_ss_linux_unix_name_trailing_space.replace('X0  48213', 'X0\t 48213')
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True)[1]['path'], '@/tmp/.X11-unix/X0\t')

    def test_ss_unix_name_trailing_space_no_process(self):
        """
        Test 'ss -xl' with unix socket names that end with a space: the rows
        have no process column
        """
        data = ''.join(line.split(' users:')[0] + '\n' for line in self.generic_ss_linux_unix_name_trailing_space.splitlines())
        result = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual([(x['path'], x['local_port'], x['peer_address'], x['peer_port']) for x in result],
                         [('@/tmp/.X11-unix/X0', '21507', '*', '0'),
                          ('@/tmp/.X11-unix/X0 ', '48213', '*', '0'),
                          ('/tmp/a  b ', '48214', '*', '0')])

    def test_ss_unix_name_trailing_space_unaligned(self):
        """
        Test 'ss -a' on Centos 7.7 with added unix socket rows, which do not
        line up with the header: spaces inside of and at the end of a name
        are kept and the other records do not change
        """
        names = ['/tmp/a b', '/tmp/a  b', '/tmp/a b ', '/tmp/a b  ', '/tmp/a b\t']
        lines = self.centos_7_7_ss_sudo_a.splitlines()
        first_unix = next(i for i, line in enumerate(lines) if line.startswith('u_'))
        lines[first_unix:first_unix] = ['u_str  LISTEN     0      128    ' + name + ' 99999                  * 0'
                                        for name in names]
        result = jc.parsers.ss.parse('\n'.join(lines), quiet=True)
        added = result[first_unix - 1:first_unix - 1 + len(names)]
        del result[first_unix - 1:first_unix - 1 + len(names)]
        self.assertEqual(result, self.centos_7_7_ss_sudo_a_json)
        self.assertEqual([(x['path'], x['local_port'], x['peer_address'], x['peer_port']) for x in added],
                         [(name, '99999', '*', '0') for name in names])

    def test_ss_full_columns(self):
        """
        Test 'ss -tuxpe' rows where a full Recv-Q or Port column leaves only
        one space before the next column
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_full_columns, quiet=True), self.generic_ss_linux_full_columns_json)

    def test_ss_timer_empty_time(self):
        """
        Test 'ss -o' with a timer whose expire time is empty
        """
        data = ('Netid State Recv-Q Send-Q Local Address:Port Peer Address:Port Process\n'
                'tcp   ESTAB 0      0         10.0.0.5:22       10.0.0.9:40000 timer:(keepalive,,0) ino:5 sk:5 <->')
        opts = jc.parsers.ss.parse(data, quiet=True)[0]['opts']
        self.assertEqual(opts['timer'], {'timer_name': 'keepalive', 'expire_time': '', 'retrans': '0'})


    def test_ss_netlink_name_with_space(self):
        """
        Test 'ss' netlink rows whose process name has spaces and slashes
        """
        data = ('Netid State  Recv-Q Send-Q        Local Address:Port  Peer Address:Port\n'
                'nl    UNCONN 0      0           rtnl:my proc/123                  *\n'
                'nl    UNCONN 0      0           rtnl:kernel                       *\n'
                'nl    UNCONN 0      0           rtnl:a/b c/1 x/77                 *\n'
                'nl    UNCONN 0      0           rtnl:x  y/5                       *\n'
                'nl    UNCONN 0      0           rtnl:systemd/1                    *\n')
        result = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual([(r['channel'], r.get('pid'), r['peer_address'], r.get('peer_port')) for r in result], [
            ('rtnl:my proc', 123, '*', None),
            ('rtnl:kernel', None, '*', None),
            ('rtnl:a/b c/1 x', 77, '*', None),
            ('rtnl:x  y', 5, '*', None),
            ('rtnl:systemd', 1, '*', None)
        ])

    def test_ss_netlink_connected(self):
        """
        Test 'ss -a' netlink rows of connected sockets, where the peer is
        `<group>:<port id>` instead of `*`
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_netlink_connected, quiet=True), self.generic_ss_linux_netlink_connected_json)

    def test_ss_netlink_connected_name_with_space(self):
        """
        Test 'ss' keeps a netlink process name with spaces and slashes together
        when the socket is connected, so pid and channel are not read from the name
        """
        rows = jc.parsers.ss.parse(self.generic_ss_linux_netlink_connected, quiet=True)
        self.assertEqual([(r['channel'], r.get('pid'), r['peer_address'], r.get('peer_port')) for r in rows], [
            ('rtnl:systemd', 1, '*', None),
            ('rtnl:systemd/1 x', 4242, '0', '0'),
            ('rtnl:systemd/1 x', 4243, '*', None),
            ('rtnl:a/1 0:0 b', 77, '1', '-4097'),
            ('rtnl:a/1 * b', 78, '-2147483648', '12'),
            ('rtnl:tmux: server', 55, '0', '0'),
            ('rtnl:kernel x', 4244, '0', '0'),
            ('rtnl:plain', 9, '0', '0'),
            ('rtnl:kernel', None, '0', '0'),
            ('rtnl:-4097', None, '0', '0')
        ])

    def test_ss_netlink_connected_captured_row(self):
        """
        Test a captured 'ss -a -p -A netlink' row of a connected socket whose
        process name has a space
        """
        data = ('Netid State    Recv-Q Send-Q Local Address:Port                Peer Address:Port Process\n'
                'nl    UNCONN   0      0               rtnl:tmux: srv/3438000              0:0\n')
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True), [{'netid': 'nl', 'state': 'UNCONN', 'recv_q': 0, 'send_q': 0, 'peer_address': '0', 'peer_port': '0', 'pid': 3438000, 'channel': 'rtnl:tmux: srv', 'peer_port_num': 0}])

    def test_ss_unix_percent_in_path(self):
        """
        Test 'ss' unix socket paths with a '%' that is not an interface
        """
        data = ('Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port\n'
                'u_str LISTEN 0      4096   @foo%bar 1234       * 0\n'
                'u_str LISTEN 0      4096   /run/a%b 1235       * 0\n'
                'udp   UNCONN 0      0      127.0.0.53%lo:53    0.0.0.0:*\n')
        result = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual(result[0]['path'], '@foo%bar')
        self.assertNotIn('interface', result[0])
        self.assertEqual(result[1]['path'], '/run/a%b')
        self.assertNotIn('interface', result[1])
        self.assertEqual((result[2]['local_address'], result[2]['interface']), ('127.0.0.53', 'lo'))

    def test_ss_packet_sockets(self):
        """
        Test 'ss -0' and 'ss -0e' with p_raw and p_dgr rows
        """
        data = ('Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n'
                'p_raw UNCONN 0      0               LLDP:ens33                  *        ino:30371 sk:1 cgroup:/system.slice/lldpd.service <->\n'
                'p_dgr UNCONN 0      0            [35020]:wlp2s0                 *        ino:28737 sk:2 cgroup:/system.slice/NetworkManager.service <->\n'
                'p_dgr UNCONN 0      0                 ip:*                      *        ino:28738 sk:3 cgroup:/ <->\n')
        result = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual(result, [
            {'netid': 'p_raw', 'state': 'UNCONN', 'recv_q': 0, 'send_q': 0, 'peer_address': '*',
             'opts': {'inode_number': '30371', 'cookie': '1', 'cgroup': '/system.slice/lldpd.service'},
             'link_layer': 'LLDP', 'interface': 'ens33'},
            {'netid': 'p_dgr', 'state': 'UNCONN', 'recv_q': 0, 'send_q': 0, 'peer_address': '*',
             'opts': {'inode_number': '28737', 'cookie': '2', 'cgroup': '/system.slice/NetworkManager.service'},
             'link_layer': '[35020]', 'interface': 'wlp2s0'},
            {'netid': 'p_dgr', 'state': 'UNCONN', 'recv_q': 0, 'send_q': 0, 'peer_address': '*',
             'opts': {'inode_number': '28738', 'cookie': '3', 'cgroup': '/'},
             'link_layer': 'ip', 'interface': '*'}
        ])

        data = ('Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n'
                'p_dgr UNCONN 0      0            [35020]:wlp2s0                 *\n')
        result = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual(result, [
            {'netid': 'p_dgr', 'state': 'UNCONN', 'recv_q': 0, 'send_q': 0, 'peer_address': '*',
             'link_layer': '[35020]', 'interface': 'wlp2s0'}
        ])

    def test_ss_users_with_contexts_and_threads(self):
        """
        Test 'ss -pZ', 'ss -pz' and 'ss -pT' process records
        """
        data = ('Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n'
                'tcp   LISTEN 0      128          0.0.0.0:22         0.0.0.0:*    users:(("sshd",pid=1023,proc_ctx=system_u:system_r:sshd_t:s0-s0:c0.c1023,fd=3))\n'
                'tcp   LISTEN 0      128          0.0.0.0:23         0.0.0.0:*    users:(("a b",pid=5,proc_ctx=u:r:t:s0:c1,c5,fd=4,sock_ctx=u:r:t:s0),("a b",pid=6,tid=7,fd=8))\n')
        result = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual(result[0]['opts'], {'process_id': {'1023': {'user': 'sshd', 'file_descriptor': '3'}}})
        self.assertEqual(result[0]['local_port'], '22')
        self.assertEqual(result[1]['opts'], {'process_id': {
            '5': {'user': 'a b', 'file_descriptor': '4'},
            '6': {'user': 'a b', 'file_descriptor': '8'}
        }})

    def test_ss_linux_detail_lines(self):
        """
        Test 'ss -a -e -i -m' where indented detail lines follow each socket row
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_detail_lines, quiet=True), self.generic_ss_linux_detail_lines_json)

    def test_ss_tcp_info_fixtures(self):
        """
        Test the internal TCP information and socket memory usage of 'ss -tianemop', 'ss -tiame',
        'ss -tuxapem', and one-line mode ('ss -tianemopO') on Ubuntu 24.04
        """
        for name in ('ss-tianemop', 'ss-tiame', 'ss-tuxapem', 'ss-tianemop-one-line'):
            path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04', name)
            with self.subTest(name=name):
                with open(path + '.out', 'r', encoding='utf-8') as f:
                    data = f.read()
                with open(path + '.json', 'r', encoding='utf-8') as f:
                    self.assertEqual(jc.parsers.ss.parse(data, quiet=True), json.loads(f.read()))

    def test_ss_one_line(self):
        """
        Test that one-line mode ('ss -O') gives the same records as the normal output. It prints a
        space where the normal output has a newline and a tab
        """
        for name in ('ss-tianemop', 'ss-tiame', 'ss-tuxapem'):
            path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04', name)
            with open(path + '.out', 'r', encoding='utf-8') as f:
                data = f.read()
            for raw in (False, True):
                with self.subTest(name=name, raw=raw):
                    self.assertIn('\n\t', data)
                    self.assertEqual(
                        jc.parsers.ss.parse(data.replace('\n\t', ' '), raw=raw, quiet=True),
                        jc.parsers.ss.parse(data, raw=raw, quiet=True)
                    )

    def test_ss_one_line_names(self):
        """
        Test that text in a unix socket name, a process name, or a cgroup path is not read as
        socket details
        """
        header = 'Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n'
        rows = [
            'u_str LISTEN 0      5      /run/a skmem:(r1,rb2) 77777            * 0    \n',
            'u_str LISTEN 0      5      /run/a skmem:(r1,rb2) 77777            * 0     skmem:(r0,rb212992)\n',
            'tcp   LISTEN 0      5          127.0.0.1:5001       0.0.0.0:*     users:(("a rto:9 b",pid=4,fd=3))\n',
            'tcp   LISTEN 0      5          127.0.0.1:5001       0.0.0.0:*     ino:5 sk:1 cgroup:/a rto:9 b <-> reno cwnd:10\n',
        ]
        data = jc.parsers.ss.parse(header + ''.join(rows), quiet=True)
        self.assertEqual([row.get('path') for row in data], ['/run/a skmem:(r1,rb2)'] * 2 + [None] * 2)
        self.assertEqual([row.get('skmem') for row in data], [None, {'rmem_alloc': 0, 'rcv_buf': 212992}, None, None])
        self.assertEqual([row.get('tcp_info') for row in data], [None, None, None, {'flags': [], 'cong_alg': 'reno', 'cwnd': 10}])
        self.assertEqual(data[2]['opts']['process_id'], {'4': {'user': 'a rto:9 b', 'file_descriptor': '3'}})
        self.assertEqual(data[3]['opts']['cgroup'], '/a rto:9 b')

    def test_ss_tcp_info_raw(self):
        """
        Test that the raw output of 'ss -tim' keeps the values as ss prints them
        """
        data = (
            'State Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n'
            'ESTAB 0      0          127.0.0.1:22       127.0.0.1:50000 \n'
            '\t skmem:(r0,rb131072,t0) ts cubic wscale:7,10 rto:1.2e+06 send 71.3Mbps '
            'pacing_rate 143Mbps/1Gbps busy:104ms rwnd_limited:12ms(11.5%) retrans:0/2\n'
        )
        row = jc.parsers.ss.parse(data, raw=True, quiet=True)[0]
        self.assertEqual(row['skmem'], {'rmem_alloc': '0', 'rcv_buf': '131072', 'wmem_alloc': '0'})
        self.assertEqual(row['tcp_info'], {
            'flags': ['ts'], 'cong_alg': 'cubic', 'snd_wscale': '7', 'rcv_wscale': '10', 'rto': '1.2e+06',
            'send': '71.3Mbps', 'pacing_rate': '143Mbps', 'pacing_rate_max': '1Gbps', 'busy': '104',
            'rwnd_limited': '12', 'rwnd_limited_percent': '11.5', 'retrans': '0', 'retrans_total': '2'
        })
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True)[0]['tcp_info'], {
            'flags': ['ts'], 'cong_alg': 'cubic', 'snd_wscale': 7, 'rcv_wscale': 10, 'rto': 1200000.0,
            'send': 71300000, 'pacing_rate': 143000000, 'pacing_rate_max': 1000000000, 'busy': 104,
            'rwnd_limited': 12, 'rwnd_limited_percent': 11.5, 'retrans': 0, 'retrans_total': 2
        })

    def test_ss_tcp_info_other_text(self):
        """
        Test 'ss -i' lines with text that is not TCP information. The lines are
        written after the print functions of ss, not copied from real output
        """
        header = ('Netid State Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n')
        row = 'ESTAB 0      0          127.0.0.1:22       127.0.0.1:50000 \n'
        details = {
            # a word that is not after the start of the line is no algorithm name
            '\t cubic cwnd:10 newword newkey:5 tcp-ulp-tls version: 1.3 rxconf: sw cwnd:3\n':
                {'flags': [], 'cong_alg': 'cubic', 'cwnd': 10},
            '\t tos:0x10 class_id:0 dctcp rto:200 dctcp:(ce_state:0,alpha:1024,ab_ecn:0,ab_tot:0)\n':
                {'flags': [], 'cong_alg': 'dctcp', 'rto': 200.0, 'dctcp_ce_state': 0, 'dctcp_alpha': 1024,
                 'dctcp_ab_ecn': 0, 'dctcp_ab_tot': 0},
            '\t newkey:5 newword\n': None,
            '\t \n': None,
        }
        for detail, expected in details.items():
            with self.subTest(detail=detail):
                self.assertEqual(jc.parsers.ss.parse(header + 'tcp   ' + row + detail, quiet=True)[0].get('tcp_info'), expected)

        # only TCP sockets have TCP information
        self.assertNotIn('tcp_info', jc.parsers.ss.parse(header + 'udp   ' + row + '\t cubic cwnd:10\n', quiet=True)[0])

    def test_ss_linux_detail_lines_not_records(self):
        """
        Test 'ss' gives one record per socket row and ignores the indented detail lines
        """
        rows = jc.parsers.ss.parse(self.generic_ss_linux_detail_lines, quiet=True)
        self.assertEqual([r['netid'] for r in rows], ['p_dgr', 'p_dgr', 'icmp6', 'udp', 'udp', 'tcp', 'tcp'])
        self.assertEqual(rows[1]['interface'], '*')
        self.assertNotIn('peer_port', rows[1])

    def test_ss_address_port_netids(self):
        """
        Test 'ss -lnp' with mptcp, sctp, dccp and v_dgr rows, which are printed as address:port like tcp rows
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_address_port_netids, quiet=True), self.generic_ss_linux_address_port_netids_json)

    def test_ss_address_port_netids_match_tcp(self):
        """
        Test 'ss' gives a mptcp, sctp or dccp row the same fields as a tcp row of the same shape
        """
        header = 'Netid State  Recv-Q Send-Q  Local Address:Port  Peer Address:Port Process\n'
        rows = ('{} LISTEN 0      128     10.0.0.5%eth0:36412      0.0.0.0:*    users:(("amfd",pid=4242,fd=7))\n',
                '{} LISTEN 0      128              [::]:36412         [::]:*    users:(("my amfd",pid=4242,fd=7)) ino:31002 sk:1004 cgroup:/system.slice/amfd.service v6only:1 <->\n')
        for row in rows:
            expected = jc.parsers.ss.parse(header + row.format('tcp  '), quiet=True)[0]
            self.assertEqual(expected['local_port_num'], 36412)
            self.assertEqual(expected['peer_port'], '*')
            self.assertEqual(expected['opts']['process_id']['4242']['file_descriptor'], '7')
            self.assertNotIn('path', expected)

            for netid in ('mptcp', 'sctp', 'dccp'):
                result = jc.parsers.ss.parse(header + row.format(netid.ljust(5)), quiet=True)
                self.assertEqual(result, [dict(expected, netid=netid)])

    def test_ss_nl_sctp_captured(self):
        """
        Test captured 'ss -a -p -A netlink,sctp' output with a connected netlink socket and sctp sockets
        """
        self.assertEqual(jc.parsers.ss.parse(self.generic_ss_linux_nl_sctp_captured, quiet=True), self.generic_ss_linux_nl_sctp_captured_json)
        rows = jc.parsers.ss.parse(self.generic_ss_linux_nl_sctp_captured, quiet=True)
        self.assertEqual([(r.get('local_address'), r.get('local_port'), r['peer_address'], r['peer_port']) for r in rows[1:]], [
            ('127.0.0.1', '40038', '0.0.0.0', '*'),
            ('127.0.0.1', '43828', '127.0.0.1', '40038'),
            ('127.0.0.1', '40038', '127.0.0.1', '43828')
        ])

    def test_ss_xlp_unix_names_centos_7_7(self):
        """
        Test 'ss -xlp' on Centos 7.7 with unix socket names that hold the text
        of the inode, peer and users: columns of another socket
        """
        self.assertEqual(jc.parsers.ss.parse(self.centos_7_7_ss_xlp_unix_names, quiet=True), self.centos_7_7_ss_xlp_unix_names_json)

    def test_ss_unix_name_fixed_columns(self):
        """
        Test 'ss -xlp' with the fixed columns of older versions of ss, where
        a long name overflows its column: text of the name at the header's
        columns is not read as the inode, peer and owner of the socket
        """
        rows = jc.parsers.ss.parse(self.centos_7_7_ss_xlp_unix_names, quiet=True)
        self.assertEqual((rows[0]['path'], rows[0]['local_port'], list(rows[0]['opts']['process_id'])),
                         ('public/pickup', '22610', ['1203']))
        self.assertEqual((rows[1]['path'], rows[1]['local_port'], list(rows[1]['opts']['process_id'])),
                         ('public/pickup 22610' + ' ' * 27 + '* 0 users:(("master",pid=1203,fd=17))', '31337', ['4242']))
        self.assertEqual((rows[2]['path'], rows[2]['local_port'], list(rows[2]['opts']['process_id'])),
                         ('public/pickup 22610 * 0 users:(("master",pid=1203,fd=17),(', '31338', ['4243']))

        # the same columns with wider addresses, as printed to a terminal
        data = ('Netid  State      Recv-Q Send-Q                Local Address:Port                                 Peer Address:Port                \n'
                'u_str  LISTEN     0      100                   public/pickup 22610                                           * 0                    \n'
                'u_str  LISTEN     0      100                   public/pickup 22610                                           * 0 x 31337                                           * 0                    \n')
        rows = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual((rows[0]['path'], rows[0]['local_port']), ('public/pickup', '22610'))
        self.assertEqual((rows[1]['path'], rows[1]['local_port']), ('public/pickup 22610' + ' ' * 43 + '* 0 x', '31337'))

    def test_ss_unix_name_sized_columns(self):
        """
        Test 'ss -a' where each column is as wide as its longest value: the
        rows are split at the header's columns, also when the 'Process'
        column follows a 'State' column that is as wide as in older versions
        """
        cases = (
            ('Netid State  Recv-Q Send-Q        Local Address:Port Peer Address:Port\n'
             'u_str LISTEN 0      4096   /run/systemd/private 8966            * 0\n'
             'u_str LISTEN 0      4096              /run/a  b 111             * 0\n'),
            ('Netid State      Recv-Q Send-Q Local Address:Port Peer Address:Port Process\n'
             'tcp   FIN-WAIT-1 0      0           10.0.0.5:22       10.0.0.9:51234 users:(("sshd",pid=812,fd=4))\n'
             'u_str LISTEN     0      4096       /run/a  b 111             * 0     users:(("a",pid=1,fd=2))\n')
        )
        for data in cases:
            with self.subTest(data):
                row = jc.parsers.ss.parse(data, quiet=True)[-1]
                self.assertEqual((row['path'], row['local_port'], row['peer_address'], row['peer_port']),
                                 ('/run/a  b', '111', '*', '0'))


    def test_ss_unix_name_users_block(self):
        """
        Test 'ss -xlp' with unix socket names that contain 'users:((': the
        inode, peer and process are the ones after the name
        """
        rows = jc.parsers.ss.parse(self.generic_ss_linux_unix_name_users, quiet=True)
        self.assertEqual(rows, self.generic_ss_linux_unix_name_users_json)
        self.assertEqual([(r['path'], r['local_port'], list(r['opts']['process_id'])) for r in rows], [
            ('/tmp/.X11-unix/X0', '23817', ['977']),
            ('/tmp/.X11-unix/X0 23817 * 0 users:(', '41233', ['4241']),
            ('/tmp/.X11-unix/X0 23817 * 0 users:(("Xorg",pid=977,fd=5),', '41234', ['4242']),
            ('/tmp/users:((/agent.sock', '41235', ['4243']),
            ('@/run/x users:((', '41236', ['4244']),
            ('/tmp/users:((b c))', '41237', ['4245'])
        ])

        # without -p
        data = ('Netid State  Recv-Q Send-Q        Local Address:Port Peer Address:Port\n'
                'u_str LISTEN 0      4096     /tmp/users:((b c)) 41237            * 0\n')
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True)[0]['path'], '/tmp/users:((b c))')

        # a process name that looks like the inode columns
        data = ('Netid  State      Recv-Q Send-Q Local Address:Port                 Peer Address:Port                \n'
                'u_str  LISTEN     0      100    /tmp/a 31337                 * 0                     users:((" 1 * 2 users:((",pid=7,fd=3))\n')
        row = jc.parsers.ss.parse(data, quiet=True)[0]
        self.assertEqual((row['path'], row['local_port'], row['opts']['process_id']),
                         ('/tmp/a', '31337', {'7': {'user': ' 1 * 2 users:((', 'file_descriptor': '3'}}))


    def test_ss_sctp_assoc_captured(self):
        """
        Test 'ss -a -p -A netlink,sctp' where each SCTP association is printed below its socket with an empty Netid column and '`- ' before the state
        """
        rows = jc.parsers.ss.parse(self.generic_ss_linux_sctp_assoc_captured, quiet=True)
        self.assertEqual(rows, self.generic_ss_linux_sctp_assoc_captured_json)
        self.assertEqual([(r['netid'], r['state'], r.get('local_address'), r.get('local_port'), r.get('interface'), r['peer_address'], r['peer_port']) for r in rows[1:]], [
            ('sctp', 'LISTEN', '127.0.0.1', '40038', None, '0.0.0.0', '*'),
            ('sctp', 'ESTAB', '127.0.0.1', '43828', None, '127.0.0.1', '40038'),
            ('sctp', 'ESTAB', '127.0.0.1', '43828', 'lo', '127.0.0.1', '40038'),
            ('sctp', 'ESTAB', '127.0.0.1', '40038', None, '127.0.0.1', '43828'),
            ('sctp', 'ESTAB', '127.0.0.1', '40038', 'lo', '127.0.0.1', '43828')
        ])

    def test_ss_sctp_assoc_no_netid(self):
        """
        Test 'ss -a -S', which leaves out the Netid column, so the '`- ' marker of an SCTP association starts the row
        """
        data = ('State    Recv-Q Send-Q Local Address:Port   Peer Address:Port Process\n'
                'LISTEN   0      1         127.0.0.1:40038        0.0.0.0:*\n'
                'ESTAB    0      0         127.0.0.1:54337      127.0.0.1:40038\n'
                '`- ESTAB 0      0      127.0.0.1%lo:54337      127.0.0.1:40038\n')
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True)[2], {
            'state': 'ESTAB', 'recv_q': 0, 'send_q': 0, 'local_address': '127.0.0.1', 'local_port': '54337',
            'peer_address': '127.0.0.1', 'peer_port': '40038', 'interface': 'lo',
            'local_port_num': 54337, 'peer_port_num': 40038
        })

    def test_ss_sctp_assoc_detail_lines(self):
        """
        Test 'ss -a -e -i' where SCTP association rows are followed by indented detail lines
        """
        data = ('Netid State    Recv-Q Send-Q Local Address:Port   Peer Address:Port Process\n'
                'sctp  LISTEN   0      5           10.0.0.5:36412       0.0.0.0:*     ino:5 sk:1 <->\n'
                '\t locals:10.0.0.5\n'
                '      `- ESTAB 0      0           10.0.0.5:36412   203.0.113.9:41000 ino:5 sk:2 <->\n'
                '\t locals:10.0.0.5 peers:203.0.113.9\n')
        rows = jc.parsers.ss.parse(data, quiet=True)
        self.assertEqual([(r['netid'], r['state'], r['peer_address'], r['peer_port'], r['opts']['cookie']) for r in rows],
                         [('sctp', 'LISTEN', '0.0.0.0', '*', '1'), ('sctp', 'ESTAB', '203.0.113.9', '41000', '2')])

    def test_ss_raw_socket_unknown_protocol(self):
        """
        Test 'ss -anp' with a raw ICMP socket, which has '???' as its Netid
        """
        data = ('Netid State      Recv-Q Send-Q        Local Address:Port    Peer Address:Port   Process                                                     \n'
                '???   UNCONN     0      0                   0.0.0.0:1            0.0.0.0:*       users:(("my prog",pid=15,fd=15),("helper",pid=13,fd=15))\n')
        expected = [{
            'netid': '???', 'state': 'UNCONN', 'recv_q': 0, 'send_q': 0,
            'local_address': '0.0.0.0', 'local_port': '1', 'peer_address': '0.0.0.0', 'peer_port': '*',
            'opts': {'process_id': {'15': {'user': 'my prog', 'file_descriptor': '15'},
                                    '13': {'user': 'helper', 'file_descriptor': '15'}}},
            'local_port_num': 1
        }]
        self.assertEqual(jc.parsers.ss.parse(data, quiet=True), expected)

    def test_ss_no_header(self):
        """
        Test 'ss -tanH' and 'ss -s' output, which are not supported. Should raise ParseError
        """
        for data in (
            'LISTEN     0      5      127.0.0.1:8080    0.0.0.0:*    \n',
            'Total: 14\nTCP:   65 (estab 3, closed 60, orphaned 0, timewait 2)\n'
        ):
            with self.subTest(data=data):
                self.assertRaises(ParseError, jc.parsers.ss.parse, data, quiet=True)


if __name__ == '__main__':
    unittest.main()
