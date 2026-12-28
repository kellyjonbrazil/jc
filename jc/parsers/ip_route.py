r"""jc - JSON Convert `ip route` command output parser

Usage (cli):

    $ ip route | jc --ip-route

or

    $ jc ip-route

Usage (module):

    import jc
    result = jc.parse('ip_route', ip_route_command_output)

Schema:

    [
      {
        "type":          string,      # [0]
        "ip":            string,
        "via":           string,
        "dev":           string,
        "metric":        integer,
        "proto":         string,
        "scope":         string,
        "src":           string,
        "table":         string,
        "pref":          string,
        "mtu":           integer,
        "status":        string,
        "nexthops": [                 # [1]
          {
            "via":       string,
            "dev":       string,
            "weight":    integer,
            "status":    string
          }
        ]
      }
    ]

    [0] route type (e.g. blackhole, unreachable, local) when ip shows
        one. Absent for unicast routes.
    [1] next hops of a multipath route

Examples:

    $ ip route  | jc --ip-route -p
    [
      {
        "ip": "10.0.2.0/24",
        "dev": "enp0s3",
        "proto": "kernel",
        "scope": "link",
        "src": "10.0.2.15",
        "metric": 100
      }
    ]
"""
from typing import Dict, List

import jc.utils


class info:
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = '`ip route` command parser'
    author = 'Julian Jackson'
    author_email = 'jackson.julian55@yahoo.com'
    compatible = ['linux']
    magic_commands = ['ip route']
    tags = ['command']


__version__ = info.version


# route types ip prints in front of the destination
_ROUTE_TYPES = frozenset((
    'unspec', 'unicast', 'local', 'broadcast', 'anycast', 'multicast',
    'blackhole', 'unreachable', 'prohibit', 'throw', 'nat', 'xresolve'
))

# keywords whose value is kept ('weight' only in a next hop)
_FIELDS = frozenset((
    'via', 'dev', 'metric', 'proto', 'scope', 'src', 'table', 'pref',
    'status', 'weight'
))

# address families ip can print between 'via' and the address
_VIA_FAMILIES = frozenset(('inet', 'inet6', 'mpls', 'bridge', 'link'))

# other keywords ip prints before a value, with the number of value words
_SKIP_KEYWORDS = {
    'from': 1, 'nhid': 1, 'as': 2, 'tos': 1, 'iif': 1, 'realm': 1,
    'realms': 1, 'mark': 1, 'uid': 1, 'expires': 1, 'error': 1, 'users': 1,
    'used': 1, 'age': 1, 'ipid': 1, 'ts': 1, 'tsage': 1, 'ttl-propogate': 1
}

# route metrics, printed as '<name> [lock] <value>'. Only the mtu is kept
_METRICS = frozenset((
    'mtu', 'window', 'rtt', 'rttvar', 'ssthresh', 'cwnd', 'advmss',
    'reordering', 'hoplimit', 'initcwnd', 'features', 'rto_min', 'initrwnd',
    'quickack', 'congctl', 'fastopen_no_cookie'
))

# words that follow the variable-length 'encap' options
_ENCAP_END = frozenset(('via', 'dev', 'proto', 'scope', 'metric'))


def parse(data, raw=False, quiet=False):
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Json objects if data is processed and Raw data if raw = true.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    items: List[Dict] = []

    if not jc.utils.has_data(data):
        return items

    for line in jc.utils.splitlines(data):
        words = [word for word in line.replace('\t', ' ').split(' ') if word]
        if not words:
            continue

        i = 0
        if line[0] in ' \t' and words[0] == 'cache' and items:
            # more details of the route above, printed by `ip route get`
            route = items[-1]
            i = 1
        elif line[0] in ' \t' and words[0] == 'nexthop':
            # next hop of the multipath route on the line above
            if not items:
                items.append({})
            route = items[-1]
        else:
            route = {}
            items.append(route)
            if words[0] in _ROUTE_TYPES and len(words) > 1:
                route['type'] = words[0]
                i = 1
            route['ip'] = words[i]
            i += 1

        target = route
        while i < len(words):
            word = words[i]
            i += 1

            if word == 'nexthop':
                target = {}
                route.setdefault('nexthops', []).append(target)

            elif word in _FIELDS:
                if word == 'via' and i + 1 < len(words) and words[i] in _VIA_FAMILIES:
                    i += 1
                if i >= len(words):
                    break
                value = words[i]
                i += 1
                if word == 'weight' and target is route:
                    continue
                if word in ('metric', 'weight') and not raw:
                    value = jc.utils.convert_to_int(value)
                target[word] = value

            elif word == 'linkdown':
                target['status'] = 'linkdown'

            elif word == 'encap':
                while i < len(words) and words[i] not in _ENCAP_END:
                    i += 1

            elif word in _METRICS:
                if i < len(words) and words[i] == 'lock':
                    i += 1
                if word == 'mtu' and i < len(words):
                    route['mtu'] = words[i] if raw else jc.utils.convert_to_int(words[i])
                i += 1

            elif word in _SKIP_KEYWORDS:
                i += _SKIP_KEYWORDS[word]

    return items
