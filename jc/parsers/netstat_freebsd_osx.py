r"""jc - JSON Convert FreeBSD and OSX netstat Parser"""
import re

# complete header lines of the routing and interface tables. Matching the
# whole header keeps a row whose first word is `Name` or `Destination` (for
# example a route to a host with that name) from being read as a header.
# `netstat -rl` on current versions of macOS adds the RT_IFA column. Only its
# plain header is read, not the one with the metric columns of `-rll`, since
# those rows can have an empty Expire column in front of the metrics.
_ROUTE_HEADER_RE = re.compile(r'Destination\s+Gateway\s+(?:Flags\s|RT_IFA\s+Flags\s.*\sExpire\s*$)')
_INTERFACE_HEADER_RE = re.compile(r'Name\s+Mtu\s+Network\s+Address\s')
_TRANSPORT_SUFFIX_RE = re.compile(r'(tcp|udp|sctp)(46|4|6)')

# service names in the FreeBSD and OSX services files that contain a dot
# themselves. Without `-n` the port is printed as its service name, so the
# last dot of `address.port` is not always the one in front of the port.
# `z39.5` is what is left of `z39.50` when netstat cuts a full column.
_DOTTED_SERVICES = ('z39.50', 'z39.5')

# protocols that netstat prints no state (and no -T counters) for: only tcp
# and sctp sockets have one. netstat cuts the name to three characters before
# the address family suffix: udp, icm (icmp), igm (igmp), ip (raw ip),
# div (divert) and pim.
_NO_STATE_PROTOS = ('udp', 'icm', 'igm', 'ip', 'div', 'pim')

# a row of the UNIX domain socket table: the address, the socket type (cut to
# six characters), Recv-Q, Send-Q and the four hex columns up to Nextref.
# netstat prints the path of a socket as it is and a path can contain
# newlines, so a line of this table that is not a row is a part of the path
# of the row before it, also when it is the text of a section title or of a
# header.
_SOCKET_ROW_RE = re.compile(
    r' *[0-9a-f]+ +(?:stream|dgram|seqpac|rdm|raw) +[0-9]+ +[0-9]+'
    r' +[0-9a-f]+ +[0-9a-f]+ +[0-9a-f]+ +[0-9a-f]+(?: |$)'
)

# the process:pid column that netstat -v prints on macOS. The process name can
# contain spaces, and it is empty when the process is gone, so the end of the
# column is found by the columns after it: the socket state, the options and
# the generation count (zero-padded hex).
_PROCESS_PID_RE = re.compile(
    r'(.*?:[0-9]+) +(?=[0-9a-f]{5,} +[0-9a-f]{8} +[0-9a-f]{16} )'
)

# the sections that netstat prints after the UNIX domain sockets on macOS.
# On FreeBSD the UNIX domain sockets are the last section.
# a row of the Internet connections table: the protocol, Recv-Q, Send-Q and
# the two addresses. macOS prints the title and the header of the Multipath
# connections in the middle of the Internet table, after the protocols of the
# IPv4 list, so the rows of the raw IPv6 sockets (icm6, ip6) follow them. The
# rows of the Multipath table itself have a `/` in the first column
# (`mptcp/00`, `tcp4/01`) or start with a bracket.
_INTERNET_ROW_RE = re.compile(r'[a-z]+[0-9]* +[0-9]+ +[0-9]+ +\S+ +\S')

_KERNEL_TITLES = (
    'Registered kernel control modules',
    'Active kernel event sockets',
    'Active kernel control sockets',
    'Active pfkey sockets',
    'Active routing sockets'
)


def _is_counter(value):
    """True for a value that can only come from a counter column (`-` or digits)."""
    return value == '-' or value.isdigit()


def normalize_headers(header):
    header = header.lower()
    header = header.replace('local address', 'local_address')
    header = header.replace('foreign address', 'foreign_address')
    # -v on macOS adds a second state column with the state flags of the socket
    if '(state)' in header:
        header = re.sub(r'\bstate\b(?!\))', 'so_state', header)
    header = header.replace('(state)', 'state')
    header = header.replace('inode', 'unix_inode')
    header = header.replace('flags', 'unix_flags')
    header = header.replace('-', '_')

    return header


def normalize_route_headers(header):
    header = header.lower()
    header = header.replace('flags', 'route_flags')
    header = header.replace('refs', 'route_refs')
    header = header.replace('netif', 'iface')
    header = header.replace('-', '_')

    return header


def normalize_interface_headers(header):
    header = header.lower()
    header = header.replace('name', 'iface')
    header = header.replace('-', '_')

    return header


def header_flags(headers):
    """Check the header once for the columns that change how rows are parsed."""
    return 'socket' in headers, '0_win' in headers, 'state' in headers


def _is_socket_row(line, row_width):
    """True for a row of the UNIX domain socket table, see _SOCKET_ROW_RE."""
    row = _SOCKET_ROW_RE.match(line)
    return bool(row) and len(row.group(0).rstrip(' ')) >= row_width


def _socket_row_width(cleandata):
    """
    The width of a UNIX domain socket row up to the end of the Nextref
    column, from the header of the table. netstat pads the columns to the
    header width, and a value wider than its column makes the row longer.
    """
    for line in cleandata:
        if line.startswith('Address ') and 'Nextref' in line:
            return line.index('Nextref') + len('Nextref')

    return 0


def split_columns(headers, line, blank_columns):
    """
    Split a row at the spaces, but keep the process name in one piece. Its
    column is found by counting the columns before it, since the name can also
    start with a number. `blank_columns` is how many of those are blank.
    """
    if 'process:pid' in headers:
        before = headers.index('process:pid') - blank_columns
        entry = line.split(maxsplit=before)
        process = _PROCESS_PID_RE.match(entry[-1]) if len(entry) > before else None

        if process:
            # only the last column can contain spaces, e.g. the path of a UNIX socket
            rest = entry[-1][process.end():].split(maxsplit=max(len(headers) - blank_columns - before - 2, 0))
            return entry[:-1] + [process.group(1)] + rest

    return line.split(maxsplit=len(headers) - 1)


def count_blank_columns(headers, line, kind, has_state):
    """Count the columns that netstat leaves blank before process:pid."""
    # pfkey and routing sockets have no addresses
    if kind in ('Active pfkey socket', 'Active routing socket'):
        return 2

    # udp, icmp, raw ip... rows have no state. The protocol is not the first
    # column when -A is also used
    if kind == 'network' and has_state and 'proto' in headers:
        proto_index = headers.index('proto')
        columns = line.split(maxsplit=proto_index + 1)
        if len(columns) > proto_index and columns[proto_index].startswith(_NO_STATE_PROTOS):
            return 1

    return 0


def parse_item(headers, entry, kind, flags):
    has_socket, has_0win, has_state = flags
    entry = split_columns(headers, entry, count_blank_columns(headers, entry, kind, has_state))

    # only the protocol column says whether this is a row with no state: other
    # columns (for example a peer host name) can contain the text `udp`
    proto_has_no_state = False
    if 'proto' in headers:
        proto_index = headers.index('proto')
        proto_has_no_state = proto_index < len(entry) and entry[proto_index].startswith(_NO_STATE_PROTOS)

    # fixup udp, icmp, raw ip... records with no state field entry. There is
    # nothing to fix up when the header has no state column (FreeBSD -x, -T)
    if kind == 'network' and has_state and entry[0].startswith(_NO_STATE_PROTOS):
        entry.insert(5, None)

    if kind == 'network' and has_socket and proto_has_no_state:
        entry.insert(7, None)

    # fixup pfkey and routing sockets, which have no addresses
    if kind in ('Active pfkey socket', 'Active routing socket'):
        entry[3:3] = [None, None]

    # fixup -T output on FreeBSD: the three blank columns follow the protocol
    # column, which is not the first column when -A is also used
    if kind == 'network' and has_0win and proto_has_no_state:
        entry[proto_index + 1:proto_index + 1] = ['', '', '']

    # fixup interface records with no address field entry. The Address column
    # is empty on <Link#> rows, and the number of columns is not fixed:
    # `netstat -i` on OSX has 9, `netstat -ib` on OSX has 11, and
    # `netstat -ib` on FreeBSD has 12. Compare against the header width instead
    # of a hardcoded count so the counters after the empty column do not shift
    # into the wrong keys. Only insert when the value sitting where the address
    # belongs is a counter value: a row that has lost a different column (an
    # empty Coll, for example) still has its address in place, and inserting
    # there would push the address out of its key.
    if kind == 'interface' and 'address' in headers and len(entry) == len(headers) - 1:
        address_index = headers.index('address')
        if address_index < len(entry) and _is_counter(entry[address_index]):
            entry.insert(address_index, None)

    output_line = dict(zip(headers, entry))
    output_line['kind'] = kind

    return output_line


def split_address_port(value):
    """Split `address.port` at the dot in front of the port."""
    for service in _DOTTED_SERVICES:
        if value.endswith('.' + service):
            return [value[:-len(service) - 1], service]

    return value.rsplit('.', maxsplit=1)


def parse_post(raw_data):
    for entry in raw_data:
        # fixup name field in Registered kernel control module
        if 'name' in entry:
            if entry['name']:
                entry['name'] = entry['name'].strip()

        # create network and transport protocol fields
        if 'local_address' in entry:
            if entry['local_address']:
                ladd_lport = split_address_port(entry['local_address'])
                ladd = ladd_lport[0]
                lport = ladd_lport[1]
                entry['local_address'] = ladd
                entry['local_port'] = lport

        if 'foreign_address' in entry:
            if entry['foreign_address']:
                fadd_fport = split_address_port(entry['foreign_address'])
                fadd = fadd_fport[0]
                fport = fadd_fport[1]
                entry['foreign_address'] = fadd
                entry['foreign_port'] = fport

        if 'proto' in entry and 'kind' in entry:
            if entry['kind'] == 'network':
                if entry['proto'].startswith('icm'):
                    entry['transport_protocol'] = 'icmp'
                else:
                    # remove the address family suffix (4, 6 or 46) only
                    # from tcp, udp and sctp
                    suffixed = _TRANSPORT_SUFFIX_RE.fullmatch(entry['proto'])
                    if suffixed:
                        entry['transport_protocol'] = suffixed.group(1)
                    else:
                        entry['transport_protocol'] = entry['proto']

                if '6' in entry['proto']:
                    entry['network_protocol'] = 'ipv6'
                else:
                    entry['network_protocol'] = 'ipv4'

        # add route_flags_pretty field
        if 'route_flags' in entry:
            flag_map = {
                '1': 'PROTO1',
                '2': 'PROTO2',
                '3': 'PROTO3',
                'B': 'BLACKHOLE',
                'b': 'BROADCAST',
                'C': 'CLONING',
                'c': 'PRCLONING',
                'D': 'DYNAMIC',
                'd': 'DONE',
                'G': 'GATEWAY',
                'g': 'GLOBAL',
                'H': 'HOST',
                'I': 'IFSCOPE',
                'i': 'IFREF',
                'L': 'LLINFO',
                'M': 'MODIFIED',
                'm': 'MULTICAST',
                'R': 'REJECT',
                'r': 'ROUTER',
                'S': 'STATIC',
                'U': 'UP',
                'W': 'WASCLONED',
                'X': 'XRESOLVE',
                'Y': 'PROXY',
            }

            pretty_flags = []

            for flag in entry['route_flags']:
                if flag in flag_map:
                    pretty_flags.append(flag_map[flag])

            entry['route_flags_pretty'] = pretty_flags

        # strip whitespace from beginning and end of all string values
        for item in entry:
            if isinstance(entry[item], str):
                entry[item] = entry[item].strip()

    return raw_data


def parse(cleandata):
    """
    Main text parsing function for OSX netstat

    Parameters:

        cleandata:   (string)  text data to parse

    Returns:

        List of Dictionaries. Raw structured data.
    """
    raw_output = []
    network = False
    multipath = False
    socket = False
    reg_kernel_control = False
    active_kernel_event = False
    active_kernel_control = False
    # the kind of the records in the pfkey and routing socket sections
    address_family = None
    routing_table = False
    interface_table = False
    # the header of the Internet connections table, for its rows that are
    # printed after the Multipath title
    network_headers = None
    network_flags = None
    # the lines that follow a socket row and belong to its path. None until
    # the first socket row is read. A path is joined once, after the loop.
    socket_path = None
    socket_paths = []
    row_width = _socket_row_width(cleandata)
    socket_rows = set(i for i, text in enumerate(cleandata) if _is_socket_row(text, row_width))
    last_socket_row = max(socket_rows) if socket_rows else -1
    # netstat prints a title once: a line with the text of a title is in a
    # path, and not the title, when the same text follows again later
    kernel_titles = {title: i for i, text in enumerate(cleandata)
                     for title in _KERNEL_TITLES if text.startswith(title)}
    next_titles = ()

    for index, line in enumerate(cleandata):

        # a line after a socket row that is not a row itself is a part of the
        # path of that row. Only after the last row of the table can it be
        # the title of the next section.
        if socket and socket_path is not None and index not in socket_rows \
           and (index < last_socket_row or index not in next_titles):
            socket_path.append(line)
            continue

        # the sections that are only read while `socket_path is None` do not
        # start after a socket row: netstat prints them before the socket
        # table, and the socket table once
        if socket_path is None and line.startswith('Active Internet'):
            network = True
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            address_family = None
            routing_table = False
            interface_table = False
            continue

        if socket_path is None and line.startswith('Active Multipath Internet connections'):
            network = False
            multipath = True
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            address_family = None
            routing_table = False
            interface_table = False
            continue

        if socket_path is None \
           and (line.startswith('Active LOCAL (UNIX) domain sockets') or line.startswith('Active UNIX domain sockets')):
            network = False
            multipath = False
            socket = True
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            address_family = None
            routing_table = False
            interface_table = False
            # only macOS prints sections after this one
            next_titles = kernel_titles.values() if line.startswith('Active LOCAL') else ()
            continue

        if line.startswith('Registered kernel control modules'):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = True
            active_kernel_event = False
            active_kernel_control = False
            address_family = None
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Active kernel event sockets'):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = True
            active_kernel_control = False
            address_family = None
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Active kernel control sockets'):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = True
            address_family = None
            routing_table = False
            interface_table = False
            continue

        if socket_path is None and line.startswith('Routing tables'):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            address_family = None
            routing_table = True
            interface_table = False
            continue

        if socket_path is None and _INTERFACE_HEADER_RE.match(line):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            address_family = None
            routing_table = False
            interface_table = True
            # don't continue since there is no real header row for this table

        if line.startswith(('Active pfkey sockets', 'Active routing sockets')):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            address_family = line.strip()[:-1]
            routing_table = False
            interface_table = False
            continue

        # get headers
        if address_family and line.startswith('Proto '):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        if network and (line.startswith('Socket ') or line.startswith('Proto ') or line.startswith('Tcpcb ')):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            network_headers = headers
            network_flags = flags
            continue

        if socket and line.startswith('Address '):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        if reg_kernel_control and (line.startswith('id ') or line.startswith('kctlref ')):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        if active_kernel_event and (line.startswith('Proto ') or line.startswith('             pcb ')):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        if active_kernel_control and (line.startswith('Proto ') or line.startswith('             pcb ')):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        if routing_table and _ROUTE_HEADER_RE.match(line):
            header_text = normalize_route_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        if interface_table and _INTERFACE_HEADER_RE.match(line):
            header_text = normalize_interface_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
            continue

        # get items
        if address_family:
            raw_output.append(parse_item(headers, line, address_family, flags))
            continue

        if network:
            raw_output.append(parse_item(headers, line, 'network', flags))
            continue

        if multipath:
            # the Multipath connections are not implemented. Only the rows of
            # the Internet table that follow its header are read.
            if network_headers and _INTERNET_ROW_RE.match(line):
                raw_output.append(parse_item(network_headers, line, 'network', network_flags))
            continue

        if socket:
            raw_output.append(parse_item(headers, line, 'socket', flags))
            if index in socket_rows:
                socket_path = []
                socket_paths.append((raw_output[-1], headers[-1], socket_path))
            continue

        if reg_kernel_control:
            raw_output.append(parse_item(headers, line, 'Registered kernel control module', flags))
            continue

        if active_kernel_event:
            raw_output.append(parse_item(headers, line, 'Active kernel event socket', flags))
            continue

        if active_kernel_control:
            raw_output.append(parse_item(headers, line, 'Active kernel control socket', flags))
            continue

        if routing_table and not (line.startswith('Internet:') or line.startswith('Internet6:')):
            raw_output.append(parse_item(headers, line, 'route', flags))
            continue

        if interface_table:
            # with -a the multicast groups of each address are listed on
            # indented lines below it. An interface row always starts with
            # the interface name in the first column.
            if line.startswith(' '):
                continue

            raw_output.append(parse_item(headers, line, 'interface', flags))
            continue

    # add the other lines of a socket path to its first line
    for entry, path_key, path_lines in socket_paths:
        if path_lines:
            entry[path_key] = '\n'.join([entry.get(path_key, '')] + path_lines)

    return parse_post(raw_output)
