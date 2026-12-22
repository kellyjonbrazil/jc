r"""jc - JSON Convert `conntrack` command output parser

Parses the `conntrack -L` connection table and the `conntrack -E` event log.
Each line becomes one item: tuple fields keep the names conntrack prints,
prefixed with `orig_` or `reply_`, bracket flags go in `status`, and the
footnotes below mark the fields that depend on the protocol or an output
option.

The `expect`, `dying`, and `unconfirmed` tables and the `-o xml` and `-o save`
output formats are not supported.

Usage (cli):

    $ conntrack -L | jc --conntrack
    $ timeout 10 conntrack -E | jc --conntrack

or

    $ jc conntrack -L

Usage (module):

    import jc
    result = jc.parse('conntrack', conntrack_command_output)

Schema:

    [
      {
        "event":             string/null,   # [0]
        "event_timestamp":   float/null,    # [1]
        "family":            string/null,   # [2]
        "family_number":     integer/null,  # [2]
        "protocol":          string,
        "protocol_number":   integer,
        "timeout":           integer/null,  # [3]
        "state":             string/null,   # [4]
        "status": [
                             string
        ],
        "orig_src":          string,
        "orig_dst":          string,
        "orig_sport":        integer,       # [5]
        "orig_dport":        integer,       # [5]
        "orig_srckey":       integer,       # [6]
        "orig_dstkey":       integer,       # [6]
        "orig_type":         integer,       # [7]
        "orig_code":         integer,       # [7]
        "orig_id":           integer,       # [7]
        "orig_packets":      integer,       # [8]
        "orig_bytes":        integer,       # [8]
        "orig_zone":         integer,       # [9]
        "reply_src":         string,
        "reply_dst":         string,
        "reply_sport":       integer,       # [5]
        "reply_dport":       integer,       # [5]
        "reply_srckey":      integer,       # [6]
        "reply_dstkey":      integer,       # [6]
        "reply_type":        integer,       # [7]
        "reply_code":        integer,       # [7]
        "reply_id":          integer,       # [7]
        "reply_packets":     integer,       # [8]
        "reply_bytes":       integer,       # [8]
        "reply_zone":        integer,       # [9]
        "mark":              integer,
        "use":               integer,
        "zone":              integer,       # [9]
        "secctx":            string,        # [10]
        "secmark":           string,        # [11]
        "helper":            string,        # [12]
        "labels":            string,        # [13]
        "delta_time":        integer,       # [14]
        "start":             string,        # [14]
        "start_epoch":       integer,       # [14]
        "stop":              string,        # [14]
        "stop_epoch":        integer,       # [14]
        "id":                integer,       # [15]
        "portid":            integer,       # [16]
        "progname":          string         # [16]
      }
    ]

    [0] null on `-L` lines, which have no event name; `NEW`, `UPDATE`, or
        `DESTROY` on `-E` lines
    [1] only with `-o timestamp`
    [2] only with `-o extended`; `family` is the layer 3 protocol name and
        `family_number` its number
    [3] null when conntrack does not print it, e.g. on `[DESTROY]` lines
    [4] null for protocols without a state, such as UDP and ICMP
    [5] only for TCP, UDP, UDPLite, SCTP, and DCCP
    [6] only for GRE; converted from hexadecimal
    [7] only for ICMP and ICMPv6
    [8] only with the `net.netfilter.nf_conntrack_acct` sysctl
    [9] `zone` is the flow-wide zone; `orig_zone`/`reply_zone` are the
        per-tuple `zone-orig=`/`zone-reply=` fields, which conntrack prints
        when the zone applies to a single direction
    [10] only when the kernel provides a security context (SELinux)
    [11] only when an SELinux secmark is set
    [12] only when a conntrack helper is attached
    [13] only with `-o labels` and a configured label map
    [14] `delta_time` only with the `net.netfilter.nf_conntrack_timestamp`
         sysctl; `start`/`stop` and their `_epoch` fields additionally
         require `-o ktimestamp`; `_epoch` is a naive local timestamp
    [15] only with `-o id`
    [16] only with `-o userspace` on `-E` events

Examples:

    $ conntrack -L | jc --conntrack -p
    [
      {
        "event": null,
        "event_timestamp": null,
        "family": null,
        "family_number": null,
        "protocol": "tcp",
        "protocol_number": 6,
        "timeout": 115,
        "state": "TIME_WAIT",
        "status": [
          "ASSURED"
        ],
        "orig_src": "10.42.0.18",
        "orig_dst": "192.168.67.80",
        "orig_sport": 34884,
        "orig_dport": 9000,
        "reply_src": "192.168.67.80",
        "reply_dst": "192.168.114.132",
        "reply_sport": 9000,
        "reply_dport": 65479,
        "mark": 0,
        "use": 1
      }
    ]
"""
import re
from typing import Dict, List, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`conntrack` command parser'
    author = 'Tung Lam'
    author_email = '53996158+tunglambk@users.noreply.github.com'
    compatible = ['linux']
    tags = ['command']
    magic_commands = ['conntrack']


__version__ = info.version

# event names printed by `conntrack -E`
_events = ('NEW', 'UPDATE', 'DESTROY')

# conntrack prints the reply tuple with the same field names as the original
# tuple, so the second `src` marks the start of the reply direction
_first_tuple_key = 'src'

# a per-tuple zone is printed inside the tuple it belongs to, as `zone-orig=` /
# `zone-reply=`, rather than as the trailing `zone=` field
_tuple_zone_keys = {'zone_orig': 'orig_zone', 'zone_reply': 'reply_zone'}

# fields that are always numeric when conntrack prints them. Everything else
# in a tuple (addresses, security contexts, labels, ...) stays a string.
_int_keys = {
    'family_number', 'protocol_number', 'timeout',
    'sport', 'dport', 'type', 'code', 'id',
    'packets', 'bytes', 'mark', 'use', 'portid', 'zone', 'delta_time'
}

# `-o ktimestamp` prints these as ctime() strings, which is format hint 1000
_date_keys = {'start', 'stop'}

# GRE is the one protocol whose tuple fields conntrack prints in hex
# (`srckey=0x%x`), which convert_to_int() would read as a decimal
_hex_keys = {'srckey', 'dstkey'}

# `-o ktimestamp` prints `[start=...]`/`[stop=...]` as ctime() strings, so a
# bracketed token can contain spaces and a line cannot be split on whitespace.
# Brackets do not nest, so the search for the closing bracket stops at the next
# opening one instead of rescanning the rest of the line for each `[`
_token_re = re.compile(r'\[[^\[\]]*\]|\S+')

# conntrack writes a trailing `N flow entries have been shown.` summary to
# stderr, which lands in the data with `2>&1` or in saved output. It is not a
# tuple, so remove it rather than warning about it. stdout is block buffered
# in a pipe or file and stderr is not, so the summary is not always on a line
# of its own: it can land in the middle of a tuple's line. Removing only the
# summary and its own newline gives back the text conntrack wrote to stdout.
_summary_re = re.compile(
    r'conntrack v\S+ \(conntrack-tools\): '
    r'[0-9]+ flow (?:entries|events) have been shown\.(?:\r?\n|$)'
)


def _convert_hex(value: str) -> Optional[int]:
    """Convert a hex value such as GRE's `srckey=0x1a2b` to an integer."""
    try:
        return int(value, 16)
    except (TypeError, ValueError):
        return jc.utils.convert_to_int(value)


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for entry in proc_data:
        for key, value in entry.copy().items():
            if key == 'status':
                continue

            if key == 'event_timestamp':
                entry[key] = jc.utils.convert_to_float(value)
                continue

            base_key = key

            for prefix in ('orig_', 'reply_'):
                if key.startswith(prefix):
                    base_key = key[len(prefix):]
                    break

            if base_key in _date_keys:
                dt = jc.utils.timestamp(value, format_hint=(1000,))
                entry[key + '_epoch'] = dt.naive
                continue

            if base_key in _hex_keys:
                entry[key] = _convert_hex(value)
                continue

            if base_key in _int_keys:
                entry[key] = jc.utils.convert_to_int(value)

    return proc_data


def _parse_line(line: str) -> Optional[Dict]:
    """
    Parse a single `conntrack -L` or `conntrack -E` line. Returns `None` if
    the line is not a conntrack tuple.
    """
    # `-o userspace` ends an event with `progname=<name>`, where the name is
    # the process's comm printed unquoted, so it can contain spaces, brackets
    # and `=`. Take everything after the first ` progname=` as the name.
    progname = None
    prog_idx = line.find(' progname=')

    if prog_idx != -1:
        progname = line[prog_idx + len(' progname='):]
        line = line[:prog_idx]

    tokens = _token_re.findall(line)

    if not tokens:
        return None

    event = None
    event_timestamp = None

    # `-E` lines start with the event name; `-o timestamp` puts the event
    # time in front of it
    if tokens[0].startswith('[') and tokens[0].endswith(']'):
        first = tokens[0][1:-1].strip()
        tokens = tokens[1:]

        if first in _events:
            event = first
        else:
            try:
                float(first)
            except ValueError:
                return None

            event_timestamp = first

            if tokens and tokens[0].startswith('[') and tokens[0].endswith(']'):
                event = tokens[0][1:-1].strip()
                tokens = tokens[1:]
            else:
                return None

            if event not in _events:
                return None

    if len(tokens) < 2:
        return None

    protocol = tokens[0]

    if protocol.startswith('[') or '=' in protocol or protocol[0].isdigit():
        return None

    if not tokens[1].isdigit():
        return None

    protocol_number = tokens[1]
    idx = 2
    family = None
    family_number = None

    # `-o extended` prints the address family and its number before the
    # protocol, e.g. `ipv4 2 tcp 6 120 ...`. A TCP state is alphabetic too,
    # but the token after it is the first tuple field rather than a number.
    if (idx + 1 < len(tokens)
            and tokens[idx][0].isalpha()
            and '=' not in tokens[idx]
            and not tokens[idx].startswith('[')
            and tokens[idx + 1].isdigit()):
        family = protocol
        family_number = protocol_number
        protocol = tokens[idx]
        protocol_number = tokens[idx + 1]
        idx += 2

    timeout = None

    if idx < len(tokens) and tokens[idx].isdigit():
        timeout = tokens[idx]
        idx += 1

    state = None

    if idx < len(tokens) and '=' not in tokens[idx] and not tokens[idx].startswith('['):
        state = tokens[idx]
        idx += 1

    status: List[str] = []
    fields: List[Tuple[str, str]] = []

    for token in tokens[idx:]:
        if token.startswith('[') and token.endswith(']'):
            inner = token[1:-1]

            # `-o ktimestamp` prints [start=...] and [stop=...]; every other
            # bracketed token is a status flag
            if '=' in inner:
                key, value = inner.split('=', 1)
                fields.append((key.replace('-', '_'), value))
            else:
                status.append(inner)

        elif '=' in token:
            key, value = token.split('=', 1)
            fields.append((key.replace('-', '_'), value))
        else:
            return None

    if progname is not None:
        fields.append(('progname', progname))

    # a per-tuple zone sits inside the tuple it belongs to, so pull it out
    # before the reply tuple is compared with the original
    tuple_zones: Dict[str, str] = {}
    tuple_fields: List[Tuple[str, str]] = []

    for key, value in fields:
        if key in _tuple_zone_keys:
            tuple_zones.setdefault(key, value)
        else:
            tuple_fields.append((key, value))

    fields = tuple_fields

    if not fields or fields[0][0] != _first_tuple_key:
        return None

    keys = [key for key, _ in fields]

    try:
        reply_start = keys.index(_first_tuple_key, 1)
    except ValueError:
        return None

    orig = fields[:reply_start]
    reply = fields[reply_start:reply_start + len(orig)]
    extra = fields[reply_start + len(orig):]

    # the reply tuple mirrors the original tuple's fields, so a different
    # sequence means the line was truncated or is not a conntrack tuple
    if [key for key, _ in reply] != keys[:len(orig)]:
        return None

    entry: Dict = {
        'event': event,
        'event_timestamp': event_timestamp,
        'family': family,
        'family_number': family_number,
        'protocol': protocol,
        'protocol_number': protocol_number,
        'timeout': timeout,
        'state': state,
        'status': status
    }

    entry.update({f'orig_{key}': value for key, value in orig})
    if 'zone_orig' in tuple_zones:
        entry['orig_zone'] = tuple_zones['zone_orig']
    entry.update({f'reply_{key}': value for key, value in reply})
    if 'zone_reply' in tuple_zones:
        entry['reply_zone'] = tuple_zones['zone_reply']

    # a trailing field never replaces a field that is already set
    for key, value in extra:
        entry.setdefault(key, value)

    return entry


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

    if jc.utils.has_data(data):
        for line in jc.utils.splitlines(_summary_re.sub('', data)):
            entry = _parse_line(line)

            if entry is not None:
                raw_output.append(entry)
            elif line.strip() and not quiet:
                jc.utils.warning_message([f'Unparsable line found: {line}'])

    return raw_output if raw else _process(raw_output)
