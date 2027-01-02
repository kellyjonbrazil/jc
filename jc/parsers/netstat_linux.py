r"""jc - JSON Convert Linux netstat Parser"""
import string
import re


def normalize_headers(header):
    header = header.lower()
    header = header.replace('local address', 'local_address')
    header = header.replace('foreign address', 'foreign_address')
    # keep the width so column positions still line up with the data rows
    header = header.replace('pid/program name', 'program_name    ')
    header = header.replace('security context', 'security_context')
    header = header.replace('i-node', ' inode')
    header = header.replace('-', '_')

    return header


def normalize_route_headers(header):
    header = header.lower()
    # the IPv6 routing table has other names for the same columns
    if ' next hop ' in header:
        header = header.replace(' next hop ', ' gateway ')
        header = header.replace(' flag ', ' flags ')
        header = header.replace(' met ', ' metric ')
        header = re.sub(r' if\s*$', ' iface', header)
    header = header.replace('flags', 'route_flags')
    header = header.replace('ref', 'route_refs')
    header = header.replace('-', '_')

    return header


def normalize_interface_headers(header):
    header = header.lower()
    header = header.replace('-', '_')

    return header


NETWORK_HEADERS = ['proto', 'recv_q', 'send_q', 'local_address', 'foreign_address', 'state']
NETWORK_OPTIONAL = ['user', 'inode', 'program_name', 'timer']
SOCKET_HEADERS = ['proto', 'refcnt', 'flags', 'type', 'state', 'inode']
SOCKET_OPTIONAL = ['program_name']
ROUTE_HEADERS = ['destination', 'gateway', 'genmask', 'route_flags']
ROUTE_IPV6_HEADERS = ['destination', 'gateway', 'route_flags', 'metric', 'route_refs', 'use', 'iface']
ROUTE_OPTIONAL = ['metric', 'route_refs', 'use', 'mss', 'window', 'irtt', 'iface']
INTERFACE_HEADERS = ['iface', 'mtu', 'rx_ok', 'rx_err', 'rx_drp', 'rx_ovr', 'tx_ok', 'tx_err', 'tx_drp', 'tx_ovr']
INTERFACE_OPTIONAL = ['flg']


def is_header(headers, required, optional, last=None):
    """
    Check that the normalized header words are a full header line: the
    required columns first, then only known optional columns (each once),
    and the last column, if given, at the end.
    """
    if headers[:len(required)] != required:
        return False

    rest = headers[len(required):]
    if last:
        if not rest or rest[-1] != last:
            return False
        rest = rest[:-1]

    return len(set(rest)) == len(rest) and all(word in optional or word.endswith('_context') for word in rest)


def is_network_header(headers):
    return is_header(headers, NETWORK_HEADERS, NETWORK_OPTIONAL)


def is_socket_header(headers):
    return is_header(headers, SOCKET_HEADERS, SOCKET_OPTIONAL, last='path')


def is_route_header(headers):
    return headers == ROUTE_IPV6_HEADERS or ('iface' in headers and is_header(headers, ROUTE_HEADERS, ROUTE_OPTIONAL))


def is_interface_header(headers):
    # net-tools 1.60 prints a Met column between MTU and RX-OK
    if headers[2:3] == ['met']:
        headers = headers[:2] + headers[3:]

    return is_header(headers, INTERFACE_HEADERS, INTERFACE_OPTIONAL)


# the start of each section title and of the header line that follows it
SECTION_TITLES = {
    'Active Internet connections (': 'Proto',
    'Active UNIX domain sockets (': 'Proto',
    'Active Bluetooth connections (': 'Proto',
    'Kernel IP routing table': 'Destination ',
    'Kernel IPv6 routing table': 'Destination ',
    'Kernel Interface table': 'Iface '
}


def is_title(line, next_line):
    """
    Check that the line is a section title: it starts with the full title
    text and the header line of its section follows it. A row can start
    with title text too (for example after a newline in a program name),
    but no header line follows it.
    """
    return any(line.startswith(title) and next_line.startswith(header_start)
               for title, header_start in SECTION_TITLES.items())


def network_columns(headers):
    """
    Find the columns after PID/Program name once, not for every row. Returns
    the number of columns up to and including the program name, and the word
    positions of the columns after it, where the program name is word 0.
    Those columns have a fixed number of words: a timer (-o) is two, e.g.
    "off (0.00/0/0)", and a security context (-Z) is one.
    """
    num_columns = len(headers)
    if 'program_name' in headers:
        num_columns = headers.index('program_name') + 1

    tail_words = []
    start = 1
    for header in headers[num_columns:]:
        stop = start + (2 if header == 'timer' else 1)
        tail_words.append((start, stop))
        start = stop

    return num_columns, tail_words


def parse_network(headers, entry, has_user, columns):
    num_columns, tail_words = columns

    LIST_OF_STATES = [
        "ESTABLISHED", "SYN_SENT", "SYN_RECV", "FIN_WAIT1", "FIN_WAIT2",
        "TIME_WAIT", "CLOSED", "CLOSE_WAIT", "LAST_ACK", "LISTEN", "CLOSING",
        "UNKNOWN"
    ]

    # split entry based on presence of value in "State" column. The first five
    # columns never contain whitespace, so the state, if present, is the sixth
    # word. The PID/Program name column is free text and is not searched.
    words = entry.split(maxsplit=8)
    contains_state = len(words) > 5 and words[5] in LIST_OF_STATES

    # raw sockets always have a state: netstat prints the number of the socket
    # state (7, or 1 after connect()), so it is not looked up in the list
    if len(words) > 5 and words[0] in ('raw', 'raw6'):
        contains_state = True

    # with the "User" and "Inode" columns (-e) the sixth word of a row without a
    # state is the user, so also require the numeric inode in the eighth word
    if contains_state and has_user:
        contains_state = len(words) > 7 and words[7].isdigit()

    # The PID/Program name column is free text and can contain blanks, so it
    # is the last column that is split from the left
    split_modifier = 1 if contains_state else 2
    entry = entry.split(maxsplit=num_columns - split_modifier)

    # Count words in header
    # if len of line is one less than len of header, then insert None in field 5
    if len(entry) == num_columns - 1:
        entry.insert(5, None)

    # The columns after the program name (security context, timer) are split
    # from the right. If the row does not end with all of them, nothing is
    # taken from the program name.
    if tail_words and len(entry) == num_columns:
        num_words = tail_words[-1][1]
        tail = entry[-1].rsplit(maxsplit=num_words - 1)
        if len(tail) == num_words:
            entry[-1:] = [tail[0]] + [' '.join(tail[start:stop]) for start, stop in tail_words]

    output_line = dict(zip(headers, entry))
    output_line['kind'] = 'network'

    return output_line


PROGRAM_NAME_COLUMN_RE = re.compile(r'program_name\s+')


def socket_columns(header_text):
    """Find the column positions in the header once, not for every row."""
    # get the column # of first letter of "state"
    state_col = header_text.find('state')
    # get the program name column area. It ends where the next column starts:
    # the path, or the security context with -Z
    pn_start = -1
    pn_end = -1
    pn_column = PROGRAM_NAME_COLUMN_RE.search(header_text)
    if pn_column:
        pn_start = pn_column.start()
        pn_end = pn_column.end() - 1

    return state_col, pn_start, pn_end


FLAGS_RE = re.compile(r'^([^ \t]+[ \t]+[^ \t]+[ \t]+)(\[[^\]]*\])')
# what follows the flags: the type, the state, which is blank or a word without
# digits, and the numeric inode with the blanks behind it
INODE_RE = re.compile(r'[ \t]+[^ \t]+[ \t]+(?:([^ \t0-9]+)[ \t]+)?[0-9]+(?:[ \t]+|$)')


def parse_socket(headers, entry, columns):
    state_col, pn_start, pn_end = columns
    row = None

    # Only the Flags column (the third) is bracketed and has blanks in it.
    # Replace the brackets there, keeping the length so the column positions
    # still match. Brackets in the program name and path are left alone.
    m = FLAGS_RE.match(entry)
    if m:
        flags = m.group(2)
        if flags[1:-1].strip(' ') == '':
            flags = '-' * len(flags)
        else:
            flags = ' ' + flags[1:-1] + ' '
        entry = m.group(1) + flags + entry[m.end():]
        row = INODE_RE.match(entry, m.end())

    # find program_name column area and substitute whitespace with \u2063 there
    old_pn = ''
    new_pn = ''
    if pn_start >= 0:
        # A refcnt or inode that is wider than its column moves the rest of
        # the row to the right of the header, so take the start of the column
        # from the row: it is never blank and follows the inode.
        if row:
            pn_end += row.end() - pn_start
            pn_start = row.end()

        # The column is padded to its width in bytes, so it has fewer
        # characters than the header if the name has multibyte characters.
        pn_bytes = entry[pn_start:pn_end].encode('utf-8', 'replace')[:pn_end - pn_start]
        pn_end = pn_start + len(pn_bytes.decode('utf-8', 'ignore'))

        # the padding after the name stays a separator
        old_pn = entry[pn_start:pn_end].rstrip(' ')
        new_pn = re.sub(r'\s', '\u2063', old_pn)
        entry = entry[:pn_start] + new_pn + entry[pn_start + len(old_pn):]

    # check to see if state column is populated. Choose the split count
    # before splitting so the spare split does not land inside the path.
    # The header position is only used for a row that was not recognized.
    if row:
        has_state = row.group(1) is not None
    else:
        has_state = entry[state_col] not in string.whitespace
    entry_list = entry.split(maxsplit=len(headers) - (1 if has_state else 2))
    if not has_state:
        entry_list.insert(4, None)

    output_line = dict(zip(headers, entry_list))
    output_line['kind'] = 'socket'

    # fix program_name field to restore the original column text
    if 'program_name' in output_line:
        if output_line['program_name']:
            old_d_pn = output_line['program_name']
            new_d_pn = old_d_pn.replace(new_pn, old_pn).replace('\u2063', ' ')
            output_line['program_name'] = new_d_pn

    return output_line


def parse_route(headers, entry):
    entry = entry.split(maxsplit=len(headers) - 1)
    output_line = dict(zip(headers, entry))
    output_line['kind'] = 'route'

    return output_line


def parse_interface(headers, entry):
    entry = entry.split(maxsplit=len(headers) - 1)
    output_line = dict(zip(headers, entry))
    output_line['kind'] = 'interface'

    return output_line


def parse_post(raw_data):
    # clean up trailing whitespace on each item in each entry
    # flags --- = null
    # program_name - = null
    # split pid and program name and ip addresses and ports
    # create network and transport protocol fields

    for entry in raw_data:
        for item in entry:
            try:
                entry[item] = entry[item].rstrip()
            except (AttributeError):
                # skips trying to rstrip Null entries
                pass

        if 'flags' in entry:
            if entry['flags'] == '---':
                entry['flags'] = None

        if 'program_name' in entry:
            entry['program_name'] = entry['program_name'].strip()
            if entry['program_name'] == '-':
                entry['program_name'] = None

            if entry['program_name']:
                pid = entry['program_name'].split('/', maxsplit=1)[0]
                name = entry['program_name'].split('/', maxsplit=1)[1]
                entry['pid'] = pid
                entry['program_name'] = name

        if 'local_address' in entry:
            if entry['local_address']:
                ladd = entry['local_address'].rsplit(':', maxsplit=1)[0]
                lport = entry['local_address'].rsplit(':', maxsplit=1)[1]
                entry['local_address'] = ladd
                entry['local_port'] = lport

        if 'foreign_address' in entry:
            if entry['foreign_address']:
                fadd = entry['foreign_address'].rsplit(':', maxsplit=1)[0]
                fport = entry['foreign_address'].rsplit(':', maxsplit=1)[1]
                entry['foreign_address'] = fadd
                entry['foreign_port'] = fport

        if 'proto' in entry and 'kind' in entry:
            if entry['kind'] == 'network':
                if 'tcp' in entry['proto']:
                    entry['transport_protocol'] = 'tcp'
                elif 'udp' in entry['proto']:
                    entry['transport_protocol'] = 'udp'
                else:
                    entry['transport_protocol'] = None

                if '6' in entry['proto']:
                    entry['network_protocol'] = 'ipv6'
                else:
                    entry['network_protocol'] = 'ipv4'

        # add route_flags_pretty
        # Flag mapping from https://www.man7.org/linux/man-pages/man8/route.8.html
        if 'route_flags' in entry:
            flag_map = {
                'U': 'UP',
                'H': 'HOST',
                'G': 'GATEWAY',
                'R': 'REINSTATE',
                'D': 'DYNAMIC',
                'M': 'MODIFIED',
                'A': 'ADDRCONF',
                'C': 'CACHE',
                '!': 'REJECT'
            }

            pretty_flags = []

            for flag in entry['route_flags']:
                if flag in flag_map:
                    pretty_flags.append(flag_map[flag])

            entry['route_flags_pretty'] = pretty_flags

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
    socket = False
    bluetooth = False
    routing_table = False
    interface_table = False
    headers = None
    has_user = False
    columns = None
    net_columns = None

    for line_num, line in enumerate(cleandata):

        # each section needs its own full header line
        if line.startswith(('Active Internet', 'Active UNIX', 'Active Bluetooth',
                            'Kernel IP routing table', 'Kernel IPv6 routing table',
                            'Kernel Interface table')):
            # title text that is not a section title is skipped and the
            # section in use is kept
            next_line = cleandata[line_num + 1] if line_num + 1 < len(cleandata) else ''
            if not is_title(line, next_line):
                continue

            headers = None

        if line.startswith('Active Internet'):
            network = True
            socket = False
            bluetooth = False
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Active UNIX'):
            network = False
            socket = True
            bluetooth = False
            routing_table = False
            interface_table = False
            continue

        if line.startswith('Active Bluetooth'):
            network = False
            socket = False
            bluetooth = True
            routing_table = False
            interface_table = False
            continue

        if line.startswith(('Kernel IP routing table', 'Kernel IPv6 routing table')):
            network = False
            socket = False
            bluetooth = False
            routing_table = True
            interface_table = False
            continue

        if line.startswith('Kernel Interface table'):
            network = False
            socket = False
            bluetooth = False
            routing_table = False
            interface_table = True
            continue

        # get headers. Each section only takes its own header line: the first
        # column of the routing and interface tables is a name, so a line that
        # starts with a header word of another section is a row there.
        if (network or socket) and line.startswith('Proto'):
            header_text = normalize_headers(line)
            new_headers = header_text.split()

            # only a full header line starts a new section header
            if not (is_network_header(new_headers) if network else is_socket_header(new_headers)):
                continue

            headers = new_headers
            has_user = 'user' in headers
            columns = socket_columns(header_text)
            net_columns = network_columns(headers)
            continue

        if routing_table and line.startswith('Destination '):
            header_text = normalize_route_headers(line)
            new_headers = header_text.split()

            # any other line is a row: a route to a host named Destination
            if is_route_header(new_headers):
                headers = new_headers
                has_user = 'user' in headers
                columns = socket_columns(header_text)
                net_columns = network_columns(headers)
                continue

        if interface_table and line.startswith('Iface '):
            header_text = normalize_interface_headers(line)
            new_headers = header_text.split()

            # any other line is a row: an interface named Iface
            if is_interface_header(new_headers):
                headers = new_headers
                has_user = 'user' in headers
                columns = socket_columns(header_text)
                net_columns = network_columns(headers)
                continue

        # rows before any full header line are skipped
        if headers is None:
            continue

        # parse items
        if network:
            raw_output.append(parse_network(headers, line, has_user, net_columns))
            continue

        if socket:
            raw_output.append(parse_socket(headers, line, columns))
            continue

        if bluetooth:
            # not implemented
            continue

        if routing_table:
            raw_output.append(parse_route(headers, line))
            continue

        if interface_table:
            raw_output.append(parse_interface(headers, line))
            continue

    return parse_post(raw_output)
