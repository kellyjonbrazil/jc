r"""jc - JSON Convert `airport -s` command output parser

The `airport` program can be found at `/System/Library/PrivateFrameworks/Apple80211.framework/Versions/Current/Resources/airport`.

> Note: This parser is deprecated and will be removed in a future version.
> Apple deprecated the `airport` command in macOS 14.4. For Wi-Fi details
> in JSON use `system_profiler SPAirPortDataType -json`.

Usage (cli):

    $ airport -s | jc --airport-s

or

    $ jc airport -s

Usage (module):

    import jc
    result = jc.parse('airport_s', airport_s_command_output)

Schema:

    [
      {
        "ssid":         string,
        "bssid":        string,
        "rssi":         integer,
        "channel":      string,
        "ht":           boolean,
        "cc":           string,
        "security": [
                        string,
        ]
      }
    ]

Examples:

    $ airport -s | jc --airport-s -p
    [
      {
        "ssid": "DIRECT-4A-HP OfficeJet 3830",
        "bssid": "00:67:eb:2a:a7:3b",
        "rssi": -90,
        "channel": "6",
        "ht": true,
        "cc": "--",
        "security": [
          "WPA2(PSK/AES/AES)"
        ]
      },
      {
        "ssid": "Latitude38",
        "bssid": "c0:ff:d5:d2:7a:f3",
        "rssi": -85,
        "channel": "11",
        "ht": true,
        "cc": "US",
        "security": [
          "WPA2(PSK/AES/AES)"
        ]
      },
      {
        "ssid": "xfinitywifi",
        "bssid": "6e:e3:0e:b8:45:99",
        "rssi": -83,
        "channel": "11",
        "ht": true,
        "cc": "US",
        "security": [
          "NONE"
        ]
      },
      ...
    ]

    $ airport -s | jc --airport -p -r
    [
      {
        "ssid": "DIRECT-F3-HP ENVY 5660 series",
        "bssid": "b0:5a:da:6f:0a:d4",
        "rssi": "-93",
        "channel": "1",
        "ht": "Y",
        "cc": "--",
        "security": "WPA2(PSK/AES/AES)"
      },
      {
        "ssid": "YouAreInfected-5",
        "bssid": "5c:e3:0e:c2:85:da",
        "rssi": "-85",
        "channel": "36",
        "ht": "Y",
        "cc": "US",
        "security": "WPA(PSK/AES,TKIP/TKIP) WPA2(PSK/AES,TKIP/TKIP)"
      },
      {
        "ssid": "YuanFamily",
        "bssid": "5c:e3:0e:b8:5f:9a",
        "rssi": "-84",
        "channel": "11",
        "ht": "Y",
        "cc": "US",
        "security": "WPA(PSK/AES,TKIP/TKIP) WPA2(PSK/AES,TKIP/TKIP)"
      },
      ...
    ]
"""
import re
import jc.utils
import jc.parsers.universal


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = 'Deprecated - `airport -s` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['darwin']
    magic_commands = ['airport -s']
    tags = ['command']
    deprecated = True


__version__ = info.version

# the column names after the header is fixed up
_COLUMNS = ['ssid', 'bssid', 'rssi', 'channel', 'ht', 'cc', 'security']

# a row, matched from the right: the SSID is everything before the last MAC
# address that is followed by the other columns
_ROW_RE = re.compile(
    r'(?P<ssid>.*) (?P<bssid>[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}) +(?P<rssi>-?\d+)'
    r' +(?P<channel>\S+) +(?P<ht>\S+) +(?P<cc>\S+)(?: +(?P<security>.*))?$'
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

        # convert integers and booleans
        int_list = {'rssi'}
        bool_list = {'ht'}
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])
            if key in bool_list:
                entry[key] = jc.utils.convert_to_bool(entry[key])

        if entry.get('security'):
            entry['security'] = entry['security'].split()

    return proc_data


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

    if not quiet:
        jc.utils.warning_message([
            'airport-s parser is deprecated and will be removed in a future version.',
            'Apple deprecated the airport command in macOS 14.4.',
            'For Wi-Fi details in JSON use: system_profiler SPAirPortDataType -json'
        ])

    jc.utils.input_type_check(data)

    raw_output = []
    cleandata = list(filter(None, jc.utils.splitlines(data)))

    if jc.utils.has_data(data):
        # fix headers
        cleandata[0] = cleandata[0].lower()
        cleandata[0] = cleandata[0].replace('-', '_')
        cleandata[0] = cleandata[0].replace('security (auth/unicast/group)', 'security')

        # find the columns of each row by their content: the BSSID is the
        # last MAC address followed by the RSSI, channel, HT and CC values,
        # so an SSID with wide characters (or one that looks like a row)
        # can't move values into other columns
        if cleandata[0].split() == _COLUMNS:
            for line in cleandata[1:]:
                row = _ROW_RE.match(line)
                if row:
                    raw_output.append({k: (v.strip() or None) if v else None
                                       for k, v in row.groupdict().items()})
                else:
                    raw_output.extend(jc.parsers.universal.sparse_table_parse([cleandata[0], line]))
        else:
            raw_output = jc.parsers.universal.sparse_table_parse(cleandata)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
