r"""jc - JSON Convert `ip addr` command output parser

Parses output from `ip addr` (`ip a`, `ip address`), including `-4`, `-6`,
`-s`, `-s -s`, `-o`, and `-br` output formats.

Usage (cli):

    $ ip addr | jc --ip-addr
    $ ip -s addr | jc --ip-addr
    $ ip -br addr | jc --ip-addr

or

    $ jc ip addr
    $ jc ip a

Usage (module):

    import jc
    result = jc.parse('ip_addr', ip_addr_command_output)

Schema:

    [
      {
        "ifindex":                integer,      # [0]
        "ifname":                 string,
        "link":                   string,       # [1]
        "flags": [                              # [0]
                                  string
        ],
        "mtu":                    integer,      # [0]
        "qdisc":                  string,       # [0]
        "master":                 string,       # [1]
        "state":                  string,
        "mode":                   string,       # [1]
        "group":                  string,       # [1]
        "qlen":                   integer,      # [1]
        "link_type":              string,       # [0]
        "address":                string,       # [1]
        "broadcast":              string,       # [1]
        "peer":                   string,       # [1]
        "permaddr":               string,       # [1]
        "link_netns":             string,       # [1]
        "link_netnsid":           integer,      # [1]
        "alias":                  string,       # [1]
        "altnames": [                           # [1]
                                  string
        ],
        "addr_info": [
          {
            "family":             string,
            "local":              string,
            "prefixlen":          integer,
            "peer":               string,       # [1]
            "peer_prefixlen":     integer,      # [1]
            "broadcast":          string,       # [1]
            "anycast":            string,       # [1]
            "scope":              string,       # [0]
            "metric":             integer,      # [1]
            "protocol":           string,       # [1]
            "flags": [                          # [1]
                                  string
            ],
            "label":              string,       # [1]
            "valid_lft":          string,       # [0]
            "valid_lft_sec":      integer/null, # [2]
            "preferred_lft":      string,       # [0]
            "preferred_lft_sec":  integer/null  # [2]
          }
        ],
        "rx_bytes":               integer,      # [3]
        "rx_packets":             integer,      # [3]
        "rx_errors":              integer,      # [3]
        "rx_dropped":             integer,      # [3]
        "rx_missed":              integer,      # [3]
        "rx_overrun":             integer,      # [3]
        "rx_mcast":               integer,      # [3]
        "tx_bytes":               integer,      # [3]
        "tx_packets":             integer,      # [3]
        "tx_errors":              integer,      # [3]
        "tx_dropped":             integer,      # [3]
        "tx_carrier":             integer,      # [3]
        "tx_collsns":             integer       # [3]
      }
    ]

    [0] omitted in brief (`-br`) or one-line (`-o`) output when not printed
    [1] present only when reported for the interface or address
    [2] integer seconds when lifetime ends in `sec`, null when `forever`
    [3] present only with `-s` (and `rx_errors_*`/`tx_errors_*` with `-s -s`)

Examples:

    $ ip addr show dev lo | jc --ip-addr -p
    [
      {
        "ifindex": 1,
        "ifname": "lo",
        "flags": [
          "LOOPBACK",
          "UP",
          "LOWER_UP"
        ],
        "mtu": 65536,
        "qdisc": "noqueue",
        "state": "UNKNOWN",
        "group": "default",
        "qlen": 1000,
        "link_type": "loopback",
        "address": "00:00:00:00:00:00",
        "broadcast": "00:00:00:00:00:00",
        "addr_info": [
          {
            "family": "inet",
            "local": "127.0.0.1",
            "prefixlen": 8,
            "scope": "host",
            "label": "lo",
            "valid_lft": "forever",
            "preferred_lft": "forever",
            "valid_lft_sec": null,
            "preferred_lft_sec": null
          },
          {
            "family": "inet6",
            "local": "::1",
            "prefixlen": 128,
            "scope": "host",
            "flags": [
              "noprefixroute"
            ],
            "valid_lft": "forever",
            "preferred_lft": "forever",
            "valid_lft_sec": null,
            "preferred_lft_sec": null
          }
        ]
      }
    ]

    $ ip addr show dev lo | jc --ip-addr -p -r
    [
      {
        "ifindex": "1",
        "ifname": "lo",
        "flags": [
          "LOOPBACK",
          "UP",
          "LOWER_UP"
        ],
        "mtu": "65536",
        "qdisc": "noqueue",
        "state": "UNKNOWN",
        "group": "default",
        "qlen": "1000",
        "link_type": "loopback",
        "address": "00:00:00:00:00:00",
        "broadcast": "00:00:00:00:00:00",
        "addr_info": [
          {
            "family": "inet",
            "local": "127.0.0.1",
            "prefixlen": "8",
            "scope": "host",
            "label": "lo",
            "valid_lft": "forever",
            "preferred_lft": "forever"
          },
          {
            "family": "inet6",
            "local": "::1",
            "prefixlen": "128",
            "scope": "host",
            "flags": [
              "noprefixroute"
            ],
            "valid_lft": "forever",
            "preferred_lft": "forever"
          }
        ]
      }
    ]
"""
import re
from typing import Dict, List, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`ip addr` command parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['linux']
    magic_commands = ['ip a', 'ip addr', 'ip address']
    tags = ['command']


__version__ = info.version


_IFACE_HEADER_RE = re.compile(
    r'^(\d+): (.+?): <([^>]*)>(?:[ \t]+(.*))?$',
    re.ASCII
)
_ONELINE_ADDR_RE = re.compile(
    r'^(\d+):[ \t]+([^ \t:]+)[ \t]+(inet6?)[ \t]+(.*)$',
    re.ASCII
)
_STAT_HEADER_RE = re.compile(
    r'^(RX|TX)( errors)?:[ \t]+(.*)$',
    re.ASCII
)
_ASCII_WS_RE = re.compile(r'[ \t]+', re.ASCII)

_HEADER_KV_KEYS = frozenset({
    'mtu',
    'qdisc',
    'master',
    'state',
    'mode',
    'group',
    'qlen',
    'txqlen',
    'link-netns',
    'link-netnsid',
})

_LINK_KV_MAP = {
    'brd': 'broadcast',
    'peer': 'peer',
    'permaddr': 'permaddr',
    'link-netns': 'link_netns',
    'link-netnsid': 'link_netnsid',
    'promiscuity': 'promiscuity',
    'allmulti': 'allmulti',
    'minmtu': 'minmtu',
    'maxmtu': 'maxmtu',
    'addrgenmode': 'addrgenmode',
}

_ADDR_FLAGS = frozenset({
    'secondary',
    'temporary',
    'nodad',
    'optimistic',
    'dadfailed',
    'home',
    'deprecated',
    'tentative',
    'permanent',
    'mngtmpaddr',
    'noprefixroute',
    'autojoin',
    'stable-privacy',
    'dynamic',
})

_OPERSTATES = frozenset({
    'UP',
    'DOWN',
    'UNKNOWN',
    'LOWERLAYERDOWN',
    'DORMANT',
    'TESTING',
    'NOTPRESENT',
})

_IFACE_INT_FIELDS = (
    'ifindex',
    'mtu',
    'qlen',
    'txqlen',
    'link_netnsid',
    'promiscuity',
    'allmulti',
    'minmtu',
    'maxmtu',
)

_ADDR_INT_FIELDS = (
    'prefixlen',
    'peer_prefixlen',
    'metric',
)


def _split_fields(text: str) -> List[str]:
    stripped = text.strip(' \t')
    if not stripped:
        return []
    return _ASCII_WS_RE.split(stripped)


def _split_ifname(raw_name: str) -> Tuple[str, Optional[str]]:
    if '@' in raw_name:
        name, link = raw_name.split('@', 1)
        return name, link
    return raw_name, None


def _parse_header_tokens(tokens: List[str], entry: Dict) -> None:
    i = 0
    count = len(tokens)
    while i < count:
        tok = tokens[i]
        if tok in _HEADER_KV_KEYS and i + 1 < count:
            key = tok.replace('-', '_')
            entry[key] = tokens[i + 1]
            i += 2
        else:
            i += 1


def _parse_link_line(tokens: List[str], entry: Dict) -> None:
    entry['link_type'] = tokens[0][5:]
    i = 1
    count = len(tokens)
    if i < count and tokens[i] not in _LINK_KV_MAP:
        entry['address'] = tokens[i]
        i += 1
    while i < count:
        tok = tokens[i]
        if tok in _LINK_KV_MAP and i + 1 < count:
            entry[_LINK_KV_MAP[tok]] = tokens[i + 1]
            i += 2
        else:
            i += 1


def _parse_addr_tokens(tokens: List[str]) -> Optional[Dict]:
    if len(tokens) < 2:
        return None

    addr: Dict = {'family': tokens[0]}
    local_tok = tokens[1]
    if '/' in local_tok:
        local, prefixlen = local_tok.split('/', 1)
        addr['local'] = local
        addr['prefixlen'] = prefixlen
    else:
        addr['local'] = local_tok

    flags: List[str] = []
    i = 2
    count = len(tokens)
    while i < count:
        tok = tokens[i]
        if tok == 'peer' and i + 1 < count:
            peer_tok = tokens[i + 1]
            if '/' in peer_tok:
                peer_ip, peer_plen = peer_tok.split('/', 1)
                addr['peer'] = peer_ip
                if 'prefixlen' not in addr:
                    addr['prefixlen'] = peer_plen
                else:
                    addr['peer_prefixlen'] = peer_plen
            else:
                addr['peer'] = peer_tok
            i += 2
        elif tok == 'brd' and i + 1 < count:
            addr['broadcast'] = tokens[i + 1]
            i += 2
        elif tok == 'any' and i + 1 < count:
            addr['anycast'] = tokens[i + 1]
            i += 2
        elif tok == 'scope' and i + 1 < count:
            addr['scope'] = tokens[i + 1]
            i += 2
        elif tok == 'metric' and i + 1 < count:
            addr['metric'] = tokens[i + 1]
            i += 2
        elif tok == 'proto' and i + 1 < count:
            addr['protocol'] = tokens[i + 1]
            i += 2
        elif tok in _ADDR_FLAGS:
            flags.append(tok)
            i += 1
        else:
            addr['label'] = tok
            i += 1

    if flags:
        addr['flags'] = flags

    return addr


def _parse_lft_tokens(tokens: List[str], addr: Dict) -> None:
    i = 0
    count = len(tokens)
    while i + 1 < count:
        tok = tokens[i]
        if tok in ('valid_lft', 'preferred_lft'):
            addr[tok] = tokens[i + 1]
            i += 2
        else:
            i += 1


def _lft_to_seconds(val: str) -> Optional[int]:
    if val == 'forever':
        return None
    if val.endswith('sec'):
        return jc.utils.convert_to_int(val[:-3])
    return jc.utils.convert_to_int(val)


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for item in proc_data:
        for key in _IFACE_INT_FIELDS:
            if key in item:
                converted = jc.utils.convert_to_int(item[key])
                if converted is not None:
                    item[key] = converted

        for key in list(item.keys()):
            if key.startswith(('rx_', 'tx_')):
                converted = jc.utils.convert_to_int(item[key])
                if converted is not None:
                    item[key] = converted

        for addr in item.get('addr_info', []):
            for key in _ADDR_INT_FIELDS:
                if key in addr:
                    converted = jc.utils.convert_to_int(addr[key])
                    if converted is not None:
                        addr[key] = converted

            if 'valid_lft' in addr:
                addr['valid_lft_sec'] = _lft_to_seconds(addr['valid_lft'])
            if 'preferred_lft' in addr:
                addr['preferred_lft_sec'] = _lft_to_seconds(addr['preferred_lft'])

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[JSONDictType]:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: List[Dict] = []

    if not jc.utils.has_data(data):
        return raw_output

    current_iface: Optional[Dict] = None
    current_addr: Optional[Dict] = None
    pending_stats: Optional[Tuple[str, List[str]]] = None
    oneline_ifaces: Dict[Tuple[str, str], Dict] = {}

    for line in jc.utils.splitlines(data):
        if not line.strip(' \t'):
            continue

        # Standard interface header line
        header_match = _IFACE_HEADER_RE.match(line)
        if header_match:
            ifindex, raw_name, flags_str, rest = header_match.groups()
            ifname, link = _split_ifname(raw_name)
            current_iface = {
                'ifindex': ifindex,
                'ifname': ifname,
            }
            if link is not None:
                current_iface['link'] = link
            current_iface['flags'] = [f for f in flags_str.split(',') if f]
            if rest:
                _parse_header_tokens(_split_fields(rest), current_iface)
            raw_output.append(current_iface)
            current_addr = None
            pending_stats = None
            continue

        # One-line (`ip -o addr`) format
        oneline_match = _ONELINE_ADDR_RE.match(line)
        if oneline_match:
            ifindex, raw_name, family, rest = oneline_match.groups()
            ifname, link = _split_ifname(raw_name)
            iface_key = (ifindex, raw_name)
            if iface_key not in oneline_ifaces:
                iface_entry: Dict = {
                    'ifindex': ifindex,
                    'ifname': ifname,
                }
                if link is not None:
                    iface_entry['link'] = link
                iface_entry['addr_info'] = []
                oneline_ifaces[iface_key] = iface_entry
                raw_output.append(iface_entry)
            else:
                iface_entry = oneline_ifaces[iface_key]

            if '\\' in rest:
                addr_part, lft_part = rest.split('\\', 1)
            else:
                addr_part, lft_part = rest, ''

            addr = _parse_addr_tokens([family] + _split_fields(addr_part))
            if addr is not None:
                if lft_part:
                    _parse_lft_tokens(_split_fields(lft_part), addr)
                iface_entry['addr_info'].append(addr)

            current_iface = None
            current_addr = None
            pending_stats = None
            continue

        stripped = line.strip(' \t')

        # Inside a standard interface block
        if current_iface is not None:
            if pending_stats is not None:
                prefix, cols = pending_stats
                vals = _split_fields(stripped)
                if len(vals) == len(cols) and not _STAT_HEADER_RE.match(stripped):
                    for col, val in zip(cols, vals):
                        current_iface[f'{prefix}{col}'] = val
                    pending_stats = None
                    continue
                pending_stats = None

            stat_match = _STAT_HEADER_RE.match(stripped)
            if stat_match:
                direction, errors_part, cols_str = stat_match.groups()
                prefix = direction.lower() + ('_errors_' if errors_part else '_')
                cols = [c.lower() for c in _split_fields(cols_str)]
                if cols:
                    pending_stats = (prefix, cols)
                current_addr = None
                continue

            if stripped.startswith('alias '):
                current_iface['alias'] = stripped[6:]
                current_addr = None
                continue

            tokens = _split_fields(stripped)
            if not tokens:
                continue

            first = tokens[0]
            if first.startswith('link/'):
                _parse_link_line(tokens, current_iface)
                current_addr = None
            elif first == 'altname' and len(tokens) >= 2:
                current_iface.setdefault('altnames', []).append(tokens[1])
                current_addr = None
            elif first in ('inet', 'inet6'):
                addr = _parse_addr_tokens(tokens)
                if addr is not None:
                    current_iface.setdefault('addr_info', []).append(addr)
                    current_addr = addr
            elif first in ('valid_lft', 'preferred_lft') and current_addr is not None:
                _parse_lft_tokens(tokens, current_addr)

            continue

        # Brief (`ip -br addr`) format when not inside a standard block
        tokens = _split_fields(stripped)
        if len(tokens) >= 2 and tokens[1] in _OPERSTATES and not tokens[0].endswith(':'):
            ifname, link = _split_ifname(tokens[0])
            entry: Dict = {'ifname': ifname}
            if link is not None:
                entry['link'] = link
            entry['state'] = tokens[1]
            addr_info: List[Dict] = []
            for addr_tok in tokens[2:]:
                family = 'inet6' if ':' in addr_tok else 'inet'
                addr_entry: Dict = {'family': family}
                if '/' in addr_tok:
                    local, prefixlen = addr_tok.split('/', 1)
                    addr_entry['local'] = local
                    addr_entry['prefixlen'] = prefixlen
                else:
                    addr_entry['local'] = addr_tok
                addr_info.append(addr_entry)
            entry['addr_info'] = addr_info
            raw_output.append(entry)

    for item in raw_output:
        item.setdefault('addr_info', [])

    return raw_output if raw else _process(raw_output)
