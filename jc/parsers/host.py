r"""jc - JSON Convert `host` command output parser

Supports parsing of the most commonly used RR types (A, AAAA, MX, NS, PTR,
SRV, TXT)

Usage (cli):

    $ host google.com | jc --host

or

    $ jc host google.com

Usage (module):

    import jc
    result = jc.parse('host', host_command_output)

Schema:

    [
      {
        "hostname":     string,         # [0]
        "address": [
                        string
        ],
        "v6-address": [
                        string
        ],
        "mail": [
                        string
        ],
        "text": [
                        string          # [1]
        ],
        "pointer": [
                        string          # [2]
        ],
        "ns": [
                        string          # [3]
        ],
        "srv": [
          {
            "priority":   integer,
            "weight":     integer,
            "port":       integer,
            "target":     string
          }
        ]
      }
    ]

    [
      {
        "nameserver":   string,         # [4]
        "zone":         string,
        "mname":        string,
        "rname":        string,
        "serial":       integer,
        "refresh":      integer,
        "retry":        integer,
        "expire":       integer,
        "minimum":      integer
      }
    ]

    [0] one record per owner name, in order of first appearance. Names
        are compared case-insensitively and the first spelling is kept
    [1] a TXT record of several strings keeps the separators between
        them, e.g. `v=spf1 include:a.example" "-all`
    [2] the names of an address, e.g. for `host 8.8.8.8`
    [3] the name servers of a domain, e.g. for `host -t ns example.com`
    [4] with `host -C`, a nameserver that did not answer with an SOA
        record (e.g. `not found: 5(REFUSED)`) has only this field

Examples:

    $ host google.com | jc --host
    [
      {
        "hostname": "google.com",
        "address": [
          "142.251.39.110"
        ],
        "v6-address": [
          "2a00:1450:400e:811::200e"
        ],
        "mail": [
          "smtp.google.com."
        ]
      }
    ]

    $ jc host -C sunet.se
    [
      {
        "nameserver": "2001:6b0:7::2",
        "zone": "sunet.se",
        "mname": "sunic.sunet.se.",
        "rname": "hostmaster.sunet.se.",
        "serial": "2023090401",
        "refresh": "28800",
        "retry": "7200",
        "expire": "604800",
        "minimum": "300"
      },
      {
        ...
      }
    ]
"""
from typing import Dict, List
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = '`host` command parser'
    author = 'Pettai'
    author_email = 'pettai@sunet.se'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['command']
    magic_commands = ['host']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """

    int_list = {'serial', 'refresh', 'retry', 'expire', 'minimum'}
    srv_int_list = {'priority', 'weight', 'port'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

        for srv in entry.get('srv', []):
            for key in srv_int_list:
                srv[key] = jc.utils.convert_to_int(srv[key])

    return proc_data


def _owner_record(hosts: Dict, raw_output: List, owner: str) -> Dict:
    """
    Return the record of an owner name. It is added to the output when the
    name is first seen. DNS names ignore case.
    """
    key = owner.lower()

    if key not in hosts:
        hosts[key] = {}
        raw_output.append(hosts[key])

    return hosts[key]


def parse(data: str, raw: bool = False, quiet: bool = False):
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

    warned = False

    if jc.utils.has_data(data):

        # one record per owner name (host prints the owner name on every
        # line and one input can have several. e.g. concatenated lookups)
        hosts: Dict[str, Dict] = {}

        # the pending `host -C` nameserver record
        rrdata: Dict = {}
        soaparse = False

        for line in filter(None, jc.utils.splitlines(data)):
            line = line.strip()

            # the record type words directly follow the owner name, which
            # has no spaces. The same words can also appear in record data.
            rrtype = line.partition(' ')[2]

            # TXT parsing
            if rrtype.startswith('descriptive text '):
                linedata = line.split(' ', maxsplit=3)
                hostname = linedata[0]
                txt = linedata[3]

                # remove only the outer quotes. A record with several strings
                # keeps the separators between them: "v=spf1 " "-all"
                if len(txt) > 1 and txt.startswith('"') and txt.endswith('"'):
                    txt = txt[1:-1]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('text', []).append(txt)
                continue

            # default
            if rrtype.startswith('has address '):
                linedata = line.split(' ', maxsplit=3)
                hostname = linedata[0]
                address = linedata[3]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('address', []).append(address)
                continue

            if rrtype.startswith('has IPv6 address '):
                linedata = line.split(' ', maxsplit=4)
                hostname = linedata[0]
                v6address = linedata[4]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('v6-address', []).append(v6address)
                continue

            if rrtype.startswith('mail is handled by '):
                linedata = line.split(' ', maxsplit=6)
                hostname = linedata[0]
                mx = linedata[6]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('mail', []).append(mx)
                continue

            if rrtype.startswith('domain name pointer '):
                linedata = line.split(' ', maxsplit=4)
                hostname = linedata[0]
                pointer = linedata[4]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('pointer', []).append(pointer)
                continue

            if rrtype.startswith('name server '):
                linedata = line.split(' ', maxsplit=3)
                hostname = linedata[0]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('ns', []).append(linedata[3])
                continue

            if rrtype.startswith('has SRV record '):
                linedata = line.split(' ', maxsplit=7)

                try:
                    srv = {
                        'priority': linedata[4],
                        'weight': linedata[5],
                        'port': linedata[6],
                        'target': linedata[7]
                    }

                except IndexError:
                    if not quiet and not warned:
                        jc.utils.warning_message(['Unknown format detected.'])
                        warned = True
                    continue

                hostname = linedata[0]
                record = _owner_record(hosts, raw_output, hostname)
                record.setdefault('hostname', hostname)
                record.setdefault('srv', []).append(srv)
                continue

            # -C / SOA parsing
            if line.startswith('Nameserver '):
                # each Nameserver line starts a new record. The record of the
                # nameserver before it is still pending if that nameserver did
                # not answer with an SOA record. (e.g. 'not found: 5(REFUSED)')
                if rrdata:
                    raw_output.append(rrdata)

                soaparse = True
                rrdata = {}
                linedata = line.split(' ', maxsplit=1)
                nameserverip = linedata[1]

                # host prints 'Nameserver <address>:'. Remove only that colon,
                # an IPv6 address can end with colons too. (e.g. 2001:db8::)
                if nameserverip.endswith(':'):
                    nameserverip = nameserverip[:-1]

                rrdata.update({'nameserver': nameserverip})
                continue

            if rrtype.startswith('has SOA record '):
                linedata = line.split(' ', maxsplit=10)

                try:
                    zone = linedata[0]
                    mname = linedata[4]
                    rname = linedata[5]
                    serial = linedata[6]
                    refresh = linedata[7]
                    retry = linedata[8]
                    expire = linedata[9]
                    minimum = linedata[10]

                    # -C output: the SOA fields go to the nameserver record.
                    # Otherwise they go to the record of their owner name, and
                    # a second SOA line of that name starts a new record that
                    # the following lines of that name go to.
                    if soaparse:
                        record = rrdata
                    else:
                        record = _owner_record(hosts, raw_output, zone)

                        if 'zone' in record:
                            record = {}
                            raw_output.append(record)
                            hosts[zone.lower()] = record

                    record.update(
                        {
                            'zone': zone,
                            'mname': mname,
                            'rname': rname,
                            'serial': serial,
                            'refresh': refresh,
                            'retry': retry,
                            'expire': expire,
                            'minimum': minimum 
                        },
                    )

                    # -C output: each SOA line completes a record, so start a
                    # new one.
                    if soaparse:
                        raw_output.append(rrdata)
                        rrdata = {}

                except IndexError:
                    if not quiet and not warned:
                        jc.utils.warning_message(['Unknown format detected.'])
                        warned = True

        # with -C, this is the last nameserver if it had no SOA record
        if rrdata:
            raw_output.append(rrdata)

        # no record lines: a single empty record
        if not soaparse and not raw_output:
            raw_output.append({})

    return raw_output if raw else _process(raw_output)
