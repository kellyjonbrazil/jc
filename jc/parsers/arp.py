r"""jc - JSON Convert `arp` command output parser

Supports `arp` and `arp -a` output, and `arp -al` output on macOS.

Usage (cli):

    $ arp | jc --arp

or

    $ jc arp

Usage (module):

    import jc
    result = jc.parse('arp', arp_command_output)

Schema:

    [
      {
        "name":           string,
        "address":        string,
        "hwtype":         string,
        "hwaddress":      string,
        "flags_mask":     string,
        "iface":          string,
        "permanent":      boolean,
        "expires":        integer,
        "expires_out":    integer/null,    # [0]
        "expires_in":     integer/null,    # [0]
        "refs":           integer/null,    # [1]
        "probes":         integer/null     # [1]
      }
    ]

    [0] only with `arp -al` on macOS: seconds until the entry expires for
        outgoing and incoming traffic. 0 if expired, null if it doesn't expire
    [1] only with `arp -al` on macOS: null if blank

Examples:

    $ arp | jc --arp -p
    [
      {
        "address": "192.168.71.254",
        "hwtype": "ether",
        "hwaddress": "00:50:56:f0:98:26",
        "flags_mask": "C",
        "iface": "ens33"
      },
      {
        "address": "gateway",
        "hwtype": "ether",
        "hwaddress": "00:50:56:f7:4a:fc",
        "flags_mask": "C",
        "iface": "ens33"
      }
    ]

    $ arp | jc --arp -p -r
    [
      {
        "address": "gateway",
        "hwtype": "ether",
        "hwaddress": "00:50:56:f7:4a:fc",
        "flags_mask": "C",
        "iface": "ens33"
      },
      {
        "address": "192.168.71.254",
        "hwtype": "ether",
        "hwaddress": "00:50:56:fe:7a:b4",
        "flags_mask": "C",
        "iface": "ens33"
      }
    ]

    $ arp -a | jc --arp -p
    [
      {
        "name": null,
        "address": "192.168.71.254",
        "hwtype": "ether",
        "hwaddress": "00:50:56:f0:98:26",
        "iface": "ens33"
        "permanent": false,
        "expires": 1182
      },
      {
        "name": "gateway",
        "address": "192.168.71.2",
        "hwtype": "ether",
        "hwaddress": "00:50:56:f7:4a:fc",
        "iface": "ens33"
        "permanent": false,
        "expires": 110
      }
    ]

    $ arp -a | jc --arp -p -r
    [
      {
        "name": "?",
        "address": "192.168.71.254",
        "hwtype": "ether",
        "hwaddress": "00:50:56:fe:7a:b4",
        "iface": "ens33"
        "permanent": false,
        "expires": "1182"
      },
      {
        "name": "_gateway",
        "address": "192.168.71.2",
        "hwtype": "ether",
        "hwaddress": "00:50:56:f7:4a:fc",
        "iface": "ens33"
        "permanent": false,
        "expires": "110"
      }
    ]
"""
import re
from typing import List, Dict, Any, Optional
import jc.utils
import jc.parsers.universal


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.15'
    description = '`arp` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'aix', 'freebsd', 'darwin']
    magic_commands = ['arp']
    tags = ['command']


__version__ = info.version

_LINUX_HEADER = ['Address', 'HWtype', 'HWaddress', 'Flags', 'Mask', 'Iface']

# `arp -al` on macOS
_MACOS_L_HEADER = ['Neighbor', 'Linklayer', 'Address', 'Expire(O)', 'Expire(I)', 'Netif', 'Refs', 'Prbs']
_MACOS_L_COLUMNS = ['address', 'hwaddress', 'expires_out', 'expires_in', 'iface', 'refs', 'probes']
_DURATION = re.compile(r'(?:(?:(?:(\d+)d)?(\d+)h)?(\d+)m)?(\d+)s')


def _duration_to_seconds(duration: str) -> Optional[int]:
    """
    Convert the time that `arp -al` prints on macOS (e.g. `1m21s`) to seconds.
    Returns 0 for `expired` and None for `(none)`.
    """
    if duration == 'expired':
        return 0

    match = _DURATION.fullmatch(duration)
    if not match:
        return None

    days, hours, minutes, seconds = (int(x or 0) for x in match.groups())
    return ((days * 24 + hours) * 60 + minutes) * 60 + seconds


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema:
    """
    int_list = {'expires', 'refs', 'probes'}
    duration_list = {'expires_out', 'expires_in'}

    # in BSD style, change name to null if it is a question mark
    for entry in proc_data:
        if 'name' in entry and entry['name'] == '?':
            entry['name'] = None

        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

            if key in duration_list:
                entry[key] = _duration_to_seconds(entry[key])

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[Dict]:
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
    cleandata = list(filter(None, jc.utils.splitlines(data)))

    if jc.utils.has_data(data):

        # remove final Entries row if -v was used
        if cleandata[-1].startswith('Entries:'):
            cleandata.pop(-1)

        # detect if freebsd/osx style was used: `on <iface>` directly after
        # the hwaddress and the bracketed hwtype as a later, last word. (a
        # linux `arp -a` line ends with the interface name, which can also
        # end with a bracket and can contain non-ASCII whitespace)
        first_row = [x for x in cleandata[0].replace('\t', ' ').split(' ') if x]

        if len(first_row) > 6 and first_row[4] == 'on' and first_row[-1][-1] == ']':
            for line in cleandata:
                splitline = line.split()
                output_line: Dict[str, Any] = {
                    'name': splitline[0],
                    'address': splitline[1].lstrip('(').rstrip(')'),
                    'hwtype': splitline[-1].lstrip('[').rstrip(']'),
                    'hwaddress': splitline[3],
                    'iface': splitline[5]
                }

                # incomplete entries have no hwaddress, as on linux and AIX
                if splitline[3] == '(incomplete)':
                    output_line['hwaddress'] = None

                # only look for flags after the interface, since the host
                # name in the first column can be any word
                flags = splitline[6:]

                if 'permanent' in flags:
                    output_line['permanent'] = True
                else:
                    output_line['permanent'] = False

                if 'expires' in flags:
                    output_line['expires'] = splitline[-3]

                raw_output.append(output_line)

        # detect if linux style was used (full header row only, since an
        # `arp -a` line can start with a host name such as Addressbook)
        elif cleandata[0].split() == _LINUX_HEADER:

            # fix header row to change Flags Mask to flags_mask
            cleandata[0] = cleandata[0].replace('Flags Mask', 'flags_mask')
            cleandata[0] = cleandata[0].lower()

            raw_output = jc.parsers.universal.simple_table_parse(cleandata)

            # incomplete entries have blank HWtype, HWaddress and Flags
            # cells, so the row is short and its columns are shifted
            for i, entry in enumerate(raw_output):
                if entry.get('hwtype') == '(incomplete)':
                    rest = [v for k, v in entry.items()
                            if k not in ('address', 'hwtype')]
                    raw_output[i] = {
                        'address': entry['address'],
                        'hwtype': None,
                        'hwaddress': None,
                        'flags_mask': None,
                        'iface': rest[-1] if rest else None
                    }

        # detect if macOS style was used with the -l option. Refs and Prbs are
        # the last columns and can be blank
        elif cleandata[0].split() == _MACOS_L_HEADER:
            for line in cleandata[1:]:
                splitline = line.split()
                values = splitline + [None] * (len(_MACOS_L_COLUMNS) - len(splitline))
                output_line = dict(zip(_MACOS_L_COLUMNS, values))

                if output_line['hwaddress'] == '(incomplete)':
                    output_line['hwaddress'] = None

                raw_output.append(output_line)

        # otherwise, try bsd style
        else:
            for line in cleandata:
                splitline = line.split()

                # Ignore AIX bucket information
                if 'bucket:' in splitline[0]:
                    continue
                elif 'There' in splitline[0] and 'are' in splitline[1]:
                    continue

                # linux ends each line with `on <iface>` and prints the entry
                # flags (e.g. PERM, PUB) before it. <incomplete> and proxy
                # (<from_interface>) entries have no `hwaddress [hwtype]`, so
                # the fields are not at fixed positions.
                elif len(splitline) > 5 and splitline[-2] == 'on':
                    output_line = {
                        'name': splitline[0],
                        'address': splitline[1].lstrip('(').rstrip(')'),
                        'hwtype': None,
                        'hwaddress': None,
                        'iface': splitline[-1]
                    }

                    if splitline[4].startswith('['):
                        output_line['hwtype'] = splitline[4].lstrip('[').rstrip(']')
                        output_line['hwaddress'] = splitline[3]

                    if 'PERM' in splitline[4:-2]:
                        output_line['permanent'] = True

                # AIX uses (incomplete)
                # (checked by position: the host name can be any word)
                elif splitline[3] not in ('<incomplete>', '(incomplete)'):
                    output_line = {
                        'name': splitline[0],
                        'address': splitline[1].lstrip('(').rstrip(')'),
                        'hwtype': splitline[4].lstrip('[').rstrip(']'),
                        'hwaddress': splitline[3],
                    }
                    # Handle permanence and ignore interface in AIX
                    # (the flag follows the hardware type)
                    if splitline[5] == 'permanent':
                        output_line['permanent'] = True
                    elif splitline[6] != 'in': # AIX doesn't show interface
                        output_line['iface'] = splitline[6]

                else:
                    output_line = {
                        'name': splitline[0],
                        'address': splitline[1].lstrip('(').rstrip(')'),
                        'hwtype': None,
                        'hwaddress': None,
                    }
                    # AIX doesn't show interface
                    if len(splitline) >= 5:
                        output_line['iface'] = splitline[5]

                raw_output.append(output_line)

    return raw_output if raw else _process(raw_output)
