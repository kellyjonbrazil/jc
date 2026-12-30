r"""jc - JSON Convert `traceroute` command output parser

Supports `traceroute` and `traceroute6` output.

> Note: On some operating systems you will need to redirect `STDERR` to
> `STDOUT` for destination info since the header line is sent to
> `STDERR`. A warning message will be printed to `STDERR` if the
> header row is not found.
>
> e.g. `$ traceroute 8.8.8.8 2>&1 | jc --traceroute`

Usage (cli):

    $ traceroute 1.2.3.4 | jc --traceroute

or

    $ jc traceroute 1.2.3.4

Usage (module):

    import jc
    result = jc.parse('traceroute', traceroute_command_output)

Schema:

    {
      "destination_ip":         string,
      "destination_name":       string,
      "max_hops":               integer,
      "data_bytes":             integer,
      "hops": [
        {
          "hop":                integer,
          "probes": [
            {
              "annotation":     string,
              "asn":            integer,
              "ip":             string,
              "name":           string,
              "rtt":            float
            }
          ]
        }
      ]
    }

Examples:

    $ traceroute google.com | jc --traceroute -p
    {
      "destination_ip": "216.58.194.46",
      "destination_name": "google.com",
      "max_hops": 64,
      "data_bytes": 50,
      "hops": [
        {
          "hop": 1,
          "probes": [
            {
              "annotation": null,
              "asn": null,
              "ip": "216.230.231.141",
              "name": "216-230-231-141.static.houston.tx.oplink.net",
              "rtt": 198.574
            },
            {
              "annotation": null,
              "asn": null,
              "ip": "216.230.231.141",
              "name": "216-230-231-141.static.houston.tx.oplink.net",
              "rtt": null
            },
            {
              "annotation": null,
              "asn": null,
              "ip": "216.230.231.141",
              "name": "216-230-231-141.static.houston.tx.oplink.net",
              "rtt": 198.65
            }
          ]
        },
        ...
      ]
    }

    $ traceroute google.com  | jc --traceroute -p -r
    {
      "destination_ip": "216.58.194.46",
      "destination_name": "google.com",
      "max_hops": "64",
      "data_bytes": "50",
      "hops": [
        {
          "hop": "1",
          "probes": [
            {
              "annotation": null,
              "asn": null,
              "ip": "216.230.231.141",
              "name": "216-230-231-141.static.houston.tx.oplink.net",
              "rtt": "198.574"
            },
            {
              "annotation": null,
              "asn": null,
              "ip": "216.230.231.141",
              "name": "216-230-231-141.static.houston.tx.oplink.net",
              "rtt": null
            },
            {
              "annotation": null,
              "asn": null,
              "ip": "216.230.231.141",
              "name": "216-230-231-141.static.houston.tx.oplink.net",
              "rtt": "198.650"
            }
          ]
        },
        ...
      ]
    }
"""
import re
import ipaddress
from decimal import Decimal
import jc.utils
from copy import deepcopy
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.13'
    description = '`traceroute` and `traceroute6` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Using the trparse library by Luis Benitez at https://github.com/lbenitez000/trparse'
    compatible = ['linux', 'darwin', 'freebsd']
    magic_commands = ['traceroute', 'traceroute6']
    tags = ['command']


__version__ = info.version


'''
Copyright (C) 2015 Luis Benitez

Parses the output of a traceroute execution into an AST (Abstract Syntax Tree).

The MIT License (MIT)

Copyright (c) 2014 Luis Benitez

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''

# The lookbehinds keep a search from restarting at every offset of a long run of
# the characters a pattern begins with. The RTT is `\d+(?:\.\d+)?` so that a
# run of digits can only be read one way.
# RE_PROBE_IPV6_ONLY also takes the `::` at the end of an address and the
# dotted quad of an IPv4-mapped address.
RE_HEADER = re.compile(r'traceroute6? to (\S+)\s+\((\d+\.\d+\.\d+\.\d+|[0-9a-fA-F:]+)\)')
RE_HEADER_HOPS_BYTES = re.compile(r'(?<!\d)(\d+) hops max, (\d+) byte packets')
RE_PROBE_NAME_IP = re.compile(r'(?<!\S)(\S+)\s+\((\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}|[0-9a-fA-F:]+)\)+')
RE_PROBE_IP_ONLY = re.compile(r'(?<!\S)(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\s+([^\(])')
RE_PROBE_IPV6_ONLY = re.compile(r'(?<!\S)(([a-fA-F0-9]*:)+[a-fA-F0-9]+(?:::|(?:\.\d{1,3}){3})?|[a-fA-F0-9]+::)')
# A host name with no address after it: `traceroute6` on macOS and FreeBSD
# prints only the name of a hop unless `-n` or `-l` is used. The name is
# always followed by the RTT of the probe that was answered.
RE_PROBE_NAME_ONLY = re.compile(r'(?<!\S)[A-Za-z0-9_][A-Za-z0-9_.-]*(?=\s+\d+(?:\.\d+)?\s+ms(?!\S))')
RE_PROBE_BSD_IPV6 = re.compile(r'\b(?:[A-Fa-f0-9]{1,4}:){7}[A-Fa-f0-9]{1,4}\b')
# A hop number is right-aligned at the start of the line. A line indented by four
# or more spaces continues the previous hop, even if its first word is a number
# (a host name can be all digits).
RE_HOP = re.compile(r'^(?: {0,3}(\d+))?\s+(.+)$')
RE_PROBE_ASN = re.compile(r'\[AS(\d+)\]')
RE_PROBE_RTT_ANNOTATION = re.compile(r'(?:(?<!\d)(\d+(?:\.\d+)?)\s+ms|(?<!\s)(\s+\*\s+))\s*(!\S*)?')


class _Traceroute(object):
    def __init__(self, dest_name, dest_ip, max_hops=None, data_bytes=None):
        self.dest_name = dest_name
        self.dest_ip = dest_ip
        self.max_hops = max_hops
        self.data_bytes = data_bytes
        self.hops = []

    def add_hop(self, hop):
        self.hops.append(hop)

    def __str__(self):
        text = "Traceroute for %s (%s)\n\n" % (self.dest_name, self.dest_ip)
        for hop in self.hops:
            text += str(hop)
        return text


class _Hop(object):
    def __init__(self, idx):
        self.idx = idx  # Hop count, starting at 1 (usually)
        self.probes = []  # Series of Probe instances

    def add_probe(self, probe):
        """Adds a Probe instance to this hop's results."""
        if self.probes:
            probe_last = self.probes[-1]
            if not probe.ip and not probe.name:
                probe.ip = probe_last.ip
                probe.name = probe_last.name
        self.probes.append(probe)

    def __str__(self):
        text = "{:>3d} ".format(self.idx)
        text_len = len(text)
        for n, probe in enumerate(self.probes):
            text_probe = str(probe)
            if n:
                text += (text_len * " ") + text_probe
            else:
                text += text_probe
        text += "\n"
        return text


class _Probe(object):
    def __init__(self, name=None, ip=None, asn=None, rtt=None, annotation=None):
        self.name = name
        self.ip = ip
        self.asn = asn  # Autonomous System number
        self.rtt = rtt  # RTT in ms
        self.annotation = annotation  # Annotation, such as !H, !N, !X, etc

    def __str__(self):
        text = ""
        if self.asn is not None:
            text += "[AS{:d}] ".format(self.asn)
        if self.rtt:
            text += "{:s} ({:s}) {:1.3f} ms".format(self.name, self.ip, self.rtt)
        else:
            text = "*"
        if self.annotation:
            text += " {:s}".format(self.annotation)
        text += "\n"
        return text


def _is_address(text: str):
    """True for an IPv4 or IPv6 address (with or without a zone)."""
    try:
        ipaddress.ip_address(text.split('%')[0])
        return True
    except ValueError:
        return False


def _get_name_only_matches(hop_string: str, matches: list):
    """
    Find the host names that are printed without an address. A name is the
    first word of the line or follows a probe result or an AS number, is
    not an address and is not read by another pattern. `matches` are the
    matches of the other patterns in the order of their start.
    """
    name_matches = []
    index = 0
    covered_end = 0
    result_start, result_end = 0, 0

    for match in RE_PROBE_NAME_ONLY.finditer(hop_string):
        start = match.start(0)

        while index < len(matches) and matches[index][0].start(0) <= start:
            other, other_type = matches[index]
            covered_end = max(covered_end, other.end(0))
            if other_type in ("RTT", "ASN"):
                result_start, result_end = other.start(0), other.end(0)
            index += 1

        if start < covered_end or _is_address(match.group(0)):
            continue

        before_end = start
        while before_end > 0 and hop_string[before_end - 1].isspace():
            before_end -= 1

        if before_end == 0 or hop_string[before_end - 1] == '*' \
           or result_start < before_end <= result_end:
            name_matches.append((match, "NAME_ONLY"))

    return name_matches


def _get_probes(hop_string: str):
    probes = []
    probe_asn_match = [ (match, "ASN") for match in RE_PROBE_ASN.finditer(hop_string)]
    probe_name_ip_match = [(match, "NAME_IP") for match in RE_PROBE_NAME_IP.finditer(hop_string)]
    probe_ip_only_match = [(match, "IP_ONLY") for match in RE_PROBE_IP_ONLY.finditer(hop_string)]
    probe_bsd_ipv6_match = [(match, "IP_IPV6") for match in RE_PROBE_BSD_IPV6.finditer(hop_string)]
    probe_ipv6_only_match = [(match, "IP_IPV6_ONLY") for match in RE_PROBE_IPV6_ONLY.finditer(hop_string)]
    probe_rtt_annotations = [(match, "RTT") for match in  RE_PROBE_RTT_ANNOTATION.finditer(hop_string)]

    # The patterns are searched independently, so the same text can match more
    # than one of them. NAME_IP is first so it sorts ahead of a match that
    # starts at the same position.
    matches = sorted(probe_name_ip_match + probe_asn_match + probe_ip_only_match + probe_bsd_ipv6_match + probe_ipv6_only_match + probe_rtt_annotations, key=lambda x: x[0].start(0))
    # A name with no address sorts behind the other matches that start at the same position
    matches = sorted(matches + _get_name_only_matches(hop_string, matches), key=lambda x: x[0].start(0))
    probe, is_last_match_rtt = _Probe(), False
    name_ip_end = 0
    for match, match_type in matches:
        # Text inside a `name (ip)` pair is the name or the ip and nothing else
        if match.start(0) < name_ip_end:
            continue

        if match_type == "ASN":
            probe.asn = int(match.group(1))
        elif match_type == "NAME_IP":
            probe.name = match.group(1)
            probe.ip = match.group(2)
            name_ip_end = match.end(0)
        # A probe has one address. Later text that looks like an address (e.g.
        # the rest of the same address or an ICMP extension) does not replace it.
        elif match_type == "IP_ONLY":
            probe.ip = probe.ip or match.group(1)
        elif match_type == "IP_IPV6":
            probe.ip = probe.ip or match.group(0)
        elif match_type == "IP_IPV6_ONLY":
            probe.ip = probe.ip or match.group(1)
        # A name with no address (`traceroute6` on macOS). The address stays empty.
        elif match_type == "NAME_ONLY":
            if not probe.ip and not probe.name:
                probe.name = match.group(0)
        elif match_type == "RTT":
            if match.groups()[0]:
                probe_rtt = Decimal(match.groups()[0])
            elif match.groups()[1]:
                probe_rtt = None
            else:
                message = f"Expected probe RTT or *. Got: '{match.group(0)}'"
                raise ParseError(message)

            # If the last match is a RTT, then copy all probe values and replace RTT field
            if is_last_match_rtt:
                probe = deepcopy(last_probe)  # type: ignore
            # Set RTT values
            probe.rtt = probe_rtt
            probe.annotation = match.groups()[2] or None
            # RTT is the last value shown for a hop
            if any([probe.ip, probe.asn, probe.annotation, probe.rtt, probe.name]):
                probes.append(probe)
            last_probe = probe
            probe = _Probe()

        if match_type == "RTT":
            is_last_match_rtt = True
        else:
            is_last_match_rtt = False

    return probes


def _loads(data: str, quiet: bool):
    lines = []

    # remove any warning lines
    for data_line in jc.utils.splitlines(data):
        if 'traceroute: Warning: ' not in data_line and 'traceroute6: Warning: ' not in data_line:
            lines.append(data_line)
        else:
            continue

    if not lines:
        raise ParseError('Could not find any traceroute data.')

    # check if header row exists, otherwise add a dummy header
    if not lines[0].startswith('traceroute to ') and not lines[0].startswith('traceroute6 to '):
        lines[:0] = ['traceroute to <<_>>  (<<_>>), ? hops max, ? byte packets']

        # print warning to STDERR
        if not quiet:
            jc.utils.warning_message(['No header row found. For destination info redirect STDERR to STDOUT'])

    # Get headers
    match_dest = RE_HEADER.search(lines[0])
    dest_name, dest_ip = None, None
    if match_dest:
        dest_name = match_dest.group(1)
        dest_ip = match_dest.group(2)

    m = RE_HEADER_HOPS_BYTES.search(lines[0])
    max_hops = None
    data_bytes = None
    if m:
        max_hops = m.group(1)
        data_bytes = m.group(2)

    # The Traceroute node is the root of the tree
    traceroute = _Traceroute(dest_name, dest_ip, max_hops, data_bytes)

    # Parse the remaining lines, they should be only hops/probes
    hop = None
    for line in lines[1:]:
        # Skip empty lines
        if not line:
            continue

        hop_match = RE_HOP.match(line)

        # Skip lines that are not a hop/probe line; otherwise hop_string would
        # be referenced before assignment.
        if not hop_match:
            continue

        if hop_match.group(1):
            hop_index = int(hop_match.group(1))
        else:
            hop_index = None

        if hop_index is not None:
            hop = _Hop(hop_index)
            traceroute.add_hop(hop)

        hop_string = hop_match.group(2)

        # A probe line before the first numbered hop has no hop to attach to.
        if hop is None:
            continue

        probes = _get_probes(hop_string)
        for probe in probes:
            hop.add_probe(probe)

    return traceroute


def _serialize_hop(hop: _Hop):
    hop_obj = {}
    hop_obj['hop'] = str(hop.idx)
    probe_list = []

    if hop.probes:
        for probe in hop.probes:
            probe_obj = {
                'annotation': probe.annotation,
                'asn': None if probe.asn is None else str(probe.asn),
                'ip': probe.ip,
                'name': probe.name,
                'rtt': None if probe.rtt is None else str(probe.rtt)
            }
            probe_list.append(probe_obj)

    hop_obj['probes'] = probe_list

    return hop_obj


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    int_list = {'hop', 'asn', 'max_hops', 'data_bytes'}
    float_list = {'rtt'}

    for entry in proc_data.get('hops', []):
        _process(entry)
    for entry in proc_data.get('probes', []):
        _process(entry)

    for key in proc_data:
        if key in int_list:
            proc_data[key] = jc.utils.convert_to_int(proc_data[key])

        if key in float_list:
            proc_data[key] = jc.utils.convert_to_float(proc_data[key])

    return proc_data


def parse(data, raw=False, quiet=False):
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        Dictionary. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output = {}

    if jc.utils.has_data(data):
        tr = _loads(data, quiet)
        hops_list = []

        for hop in tr.hops:
            hops_list.append(_serialize_hop(hop))

        raw_output = {
            'destination_ip': tr.dest_ip,
            'destination_name': tr.dest_name,
            'max_hops': tr.max_hops,
            'data_bytes': tr.data_bytes,
            'hops': hops_list
        }

    return raw_output if raw else _process(raw_output)
