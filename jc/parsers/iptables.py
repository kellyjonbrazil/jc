r"""jc - JSON Convert `iptables` command output parser

Supports `-vLnx` and `--line-numbers` for all tables.

> Note: Only the `-L` (list) output is supported. The rule specifications
> of `iptables -S` and `iptables-save` give an error.

Usage (cli):

    $ sudo iptables -L -t nat | jc --iptables

or

    $ jc iptables -L -t nat

Usage (module):

    import jc
    result = jc.parse('iptables', iptables_command_output)

Schema:

    [
      {
        "chain":                string,
        "default_policy":       string,
        "default_packets":      integer,
        "default_bytes":        integer,
        "rules": [
          {
            "num"               integer,
            "pkts":             integer,
            "bytes":            integer,  # converted based on suffix
            "target":           string,   # Null if blank
            "prot":             string,
            "opt":              string,   # "--" or blank = Null
            "in":               string,
            "out":              string,
            "source":           string,
            "destination":      string,
            "options":          string
          }
        ]
      }
    ]

Examples:

    $ sudo iptables --line-numbers -v -L -t nat | jc --iptables -p
    [
      {
        "chain": "PREROUTING",
        "default_policy": "DROP",
        "default_packets": 0,
        "default_bytes": 0,
        "rules": [
          {
            "num": 1,
            "pkts": 2183,
            "bytes": 186000,
            "target": "PREROUTING_direct",
            "prot": "all",
            "opt": null,
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere"
          },
          {
            "num": 2,
            "pkts": 2183,
            "bytes": 186000,
            "target": "PREROUTING_ZONES_SOURCE",
            "prot": "all",
            "opt": null,
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere"
          },
          {
            "num": 3,
            "pkts": 2183,
            "bytes": 186000,
            "target": "PREROUTING_ZONES",
            "prot": "all",
            "opt": null,
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere"
          },
          {
            "num": 4,
            "pkts": 0,
            "bytes": 0,
            "target": "DOCKER",
            "prot": "all",
            "opt": null,
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere",
            "options": "ADDRTYPE match dst-type LOCAL"
          }
        ]
      },
      ...
    ]

    $ sudo iptables --line-numbers -v -L -t nat | jc --iptables -p -r
    [
      {
        "chain": "PREROUTING",
        "default_policy": "DROP",
        "default_packets": "0",
        "default_bytes": "0",
        "rules": [
          {
            "num": "1",
            "pkts": "2183",
            "bytes": "186K",
            "target": "PREROUTING_direct",
            "prot": "all",
            "opt": "--",
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere"
          },
          {
            "num": "2",
            "pkts": "2183",
            "bytes": "186K",
            "target": "PREROUTING_ZONES_SOURCE",
            "prot": "all",
            "opt": "--",
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere"
          },
          {
            "num": "3",
            "pkts": "2183",
            "bytes": "186K",
            "target": "PREROUTING_ZONES",
            "prot": "all",
            "opt": "--",
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere"
          },
          {
            "num": "4",
            "pkts": "0",
            "bytes": "0",
            "target": "DOCKER",
            "prot": "all",
            "opt": "--",
            "in": "any",
            "out": "any",
            "source": "anywhere",
            "destination": "anywhere",
            "options": "ADDRTYPE match dst-type LOCAL"
          }
        ]
      },
      ...
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.17'
    description = '`iptables` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['iptables']
    tags = ['command']


__version__ = info.version

# a chain heading: 'Chain NAME (policy ...)' or 'Chain NAME (N references)'
_CHAIN_RE = re.compile(r'Chain \S+ \(')

_HEADER_WORDS = {
    'num', 'pkts', 'bytes', 'target', 'prot', 'opt', 'in', 'out', 'source',
    'destination'
}

chain_pkt_byte_pattern = re.compile(
    r'''
        \s\(policy\s
        (?P<policy_name>[^\s)]+)
        (?:
            \s
            (?P<packets>\S+)
            \spackets,\s
            (?P<bytes>\S+)
            \sbytes
        )?
        \)
    ''', re.VERBOSE
)

def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    for entry in proc_data:

        if 'default_packets' in entry:
            entry['default_packets'] = jc.utils.convert_size_to_int(entry['default_packets'])

        if 'default_bytes' in entry:
            entry['default_bytes'] = jc.utils.convert_size_to_int(entry['default_bytes'])

        for rule in entry['rules']:
            if 'num' in rule:
                rule['num'] = jc.utils.convert_to_int(rule['num'])

            if 'pkts' in rule:
                rule['pkts'] = jc.utils.convert_size_to_int(rule['pkts'])

            if 'bytes' in rule:
                rule['bytes'] = jc.utils.convert_size_to_int(rule['bytes'])

            if 'opt' in rule:
                if rule['opt'] in ('--', ''):
                    rule['opt'] = None

            if 'target' in rule:
                if rule['target'] == '':
                    rule['target'] = None

    return proc_data


def _is_header(line):
    # the full column header line, e.g. 'target prot opt source destination'
    # or ' pkts bytes target prot opt in out source destination'. A rule's
    # opt column is never the word 'opt'.
    words = line.split()
    return (
        'target' in words
        and 'prot' in words
        and 'opt' in words
        and words[-2:] == ['source', 'destination']
        and all(w in _HEADER_WORDS for w in words)
    )


def parse(data, raw=False, quiet=False):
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

    raw_output = []
    chain = {}
    headers = []

    if jc.utils.has_data(data):

        for line in list(filter(None, jc.utils.splitlines(data))):

            if _CHAIN_RE.match(line):
                if chain:
                    raw_output.append(chain)

                chain = {}
                headers = []

                parsed_line = line.split()

                chain['chain'] = parsed_line[1]

                stats_match = re.search(chain_pkt_byte_pattern, line)
                if stats_match:
                    stats = stats_match.groupdict()
                    chain['default_policy'] = stats['policy_name']

                    # the counters are only printed with -v
                    if stats['packets'] is not None:
                        chain['default_packets'] = stats['packets']
                        chain['default_bytes'] = stats['bytes']

                chain['rules'] = []

                continue

            elif _is_header(line):

                headers = [h for h in ' '.join(line.lower().strip().split()).split() if h]
                headers.append("options")

                continue

            else:
                # sometimes the "target" column is blank. Stuff in a dummy character
                opt_values = {'--', '-f', '!f'}
                line_split = line.split()
                blank_target = False
                t_idx = headers.index('target') if 'target' in headers else -1

                if t_idx == 0:                                    # standard output
                    if line.startswith(' '):
                        line = '\u2063' + line
                        blank_target = True

                elif t_idx > 0:                                   # verbose and/or line numbers
                    # the opt check fails if "opt" is blank too, but then the
                    # padding of the blank "target" column is still there
                    wide_gap = r' *(?:[^ ]+ +){%d}[^ ]+ {10}' % (t_idx - 1)
                    if (len(line_split) > t_idx + 1 and line_split[t_idx + 1] in opt_values) \
                            or re.match(wide_gap, line):
                        first_section = line_split[:t_idx]
                        second_section = line_split[t_idx:]
                        line = ' '.join(first_section) + ' \u2063 ' + ' '.join(second_section)
                        blank_target = True

                rule = line.split(maxsplit=len(headers) - 1)

                # ip6tables before 1.8.9 leaves the "opt" column blank
                o_idx = headers.index('opt') if 'opt' in headers else -1
                if 0 <= o_idx < len(rule) and rule[o_idx] not in opt_values:
                    rule = line.split(maxsplit=len(headers) - 2)
                    rule.insert(o_idx, '')

                temp_rule = dict(zip(headers, rule))
                if temp_rule:
                    if blank_target:
                        temp_rule['target'] = ''
                    chain['rules'].append(temp_rule)

        if chain:
            raw_output.append(chain)

        if not raw_output:
            raise ParseError('No chain found. Only the `iptables -L` output is supported, not `iptables -S` or `iptables-save`.')

    return raw_output if raw else _process(raw_output)
