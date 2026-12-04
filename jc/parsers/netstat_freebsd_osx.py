r"""jc - JSON Convert FreeBSD and OSX netstat Parser"""
import re

# complete header lines of the routing and interface tables. Matching the
# whole header keeps a row whose first word is `Name` or `Destination` (for
# example a route to a host with that name) from being read as a header.
_ROUTE_HEADER_RE = re.compile(r'Destination\s+Gateway\s+Flags\s')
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


def _is_counter(value):
    """True for a value that can only come from a counter column (`-` or digits)."""
    return value == '-' or value.isdigit()


def normalize_headers(header):
    header = header.lower()
    header = header.replace('local address', 'local_address')
    header = header.replace('foreign address', 'foreign_address')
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


def parse_item(headers, entry, kind, flags):
    has_socket, has_0win, has_state = flags
    entry = entry.split(maxsplit=len(headers) - 1)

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
                'G': 'GATEWAY',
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
    routing_table = False
    interface_table = False

    for line in cleandata:

        if line.startswith('Active Internet'):
            network = True
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Active Multipath Internet connections'):
            network = False
            multipath = True
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Active LOCAL (UNIX) domain sockets') or line.startswith('Active UNIX domain sockets'):
            network = False
            multipath = False
            socket = True
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Registered kernel control modules'):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = True
            active_kernel_event = False
            active_kernel_control = False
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
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Routing tables'):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            routing_table = True
            interface_table = False
            continue

        if _INTERFACE_HEADER_RE.match(line):
            network = False
            multipath = False
            socket = False
            reg_kernel_control = False
            active_kernel_event = False
            active_kernel_control = False
            routing_table = False
            interface_table = True
            # don't continue since there is no real header row for this table

        # get headers
        if network and (line.startswith('Socket ') or line.startswith('Proto ') or line.startswith('Tcpcb ')):
            header_text = normalize_headers(line)
            headers = header_text.split()
            flags = header_flags(headers)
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
        if network:
            raw_output.append(parse_item(headers, line, 'network', flags))
            continue

        if multipath:
            # not implemented
            continue

        if socket:
            raw_output.append(parse_item(headers, line, 'socket', flags))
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

    return parse_post(raw_output)
