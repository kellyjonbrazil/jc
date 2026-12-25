r"""jc - JSON Convert `pmset -g` command output parser

Supports `pmset -g` (`-g live`) and `pmset -g custom` (`-g disk`). Other
`-g` modes return an empty list. For battery status, use
`pmset -g batt -xml | jc --plist`.

`sleep_prevented_by` and `displaysleep_prevented_by` are lists in the
`Currently in use` section (empty when nothing is preventing sleep) and
`null` in the `-g custom` and `-g disk` sections.

Usage (cli):

    $ pmset -g | jc --pmset
    $ pmset -g custom | jc --pmset

or

    $ jc pmset -g
    $ jc pmset -g custom

Usage (module):

    import jc
    result = jc.parse('pmset', pmset_command_output)

Schema:

    [
      {
        "section":                             string,
        "sleep":                               integer,
        "sleep_prevented_by": [
                                               string         # [0]
        ],
        "displaysleep":                        integer,
        "displaysleep_prevented_by": [
                                               string         # [0]
        ],
        "displaysleep_graphics_dim_captured":  boolean,
        "disksleep":                           integer,
        "hibernatefile":                       string,
        "sleep_on_power_button":               integer,
        "<setting>":                           integer/string
      }
    ]

    [0] null in -g custom and -g disk sections

Examples:

    $ pmset -g | jc --pmset -p
    [
      {
        "section": "System-wide power settings"
      },
      {
        "section": "Currently in use",
        "standby": 1,
        "sleep_on_power_button": 1,
        "hibernatefile": "/var/vm/sleepimage",
        "powernap": 1,
        "networkoversleep": 0,
        "disksleep": 10,
        "sleep": 1,
        "sleep_prevented_by": [
          "caffeinate",
          "powerd"
        ],
        "hibernatemode": 3,
        "ttyskeepawake": 1,
        "displaysleep": 2,
        "displaysleep_prevented_by": [
          "caffeinate"
        ],
        "displaysleep_graphics_dim_captured": false,
        "tcpkeepalive": 1,
        "powermode": 0,
        "womp": 0
      }
    ]

    $ pmset -g | jc --pmset -p -r
    [
      {
        "section": "System-wide power settings"
      },
      {
        "section": "Currently in use",
        "standby": "1",
        "sleep_on_power_button": "1",
        "hibernatefile": "/var/vm/sleepimage",
        "powernap": "1",
        "networkoversleep": "0",
        "disksleep": "10",
        "sleep": "1 (sleep prevented by caffeinate, powerd)",
        "hibernatemode": "3",
        "ttyskeepawake": "1",
        "displaysleep": "2 (display sleep prevented by caffeinate)",
        "tcpkeepalive": "1",
        "powermode": "0",
        "womp": "0"
      }
    ]
"""
import re
from typing import Dict, List, Optional, Tuple, Union
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`pmset -g` command parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['darwin']
    magic_commands = ['pmset -g']
    tags = ['command']


__version__ = info.version


_SECTIONS = frozenset({
    'System-wide power settings',
    'Currently in use',
    'Battery Power',
    'AC Power',
    'UPS Power',
})

_DIM_SUFFIX = ' (Graphics dim captured)'
_INT_RE = re.compile(r'-?(?:0|[1-9][0-9]*)')
_SLEEP_RE = re.compile(r'(?P<val>-?(?:0|[1-9][0-9]*))(?: \(sleep prevented by (?P<by>.*))?')
_DISPLAYSLEEP_RE = re.compile(r'(?P<val>-?(?:0|[1-9][0-9]*))(?: \(display sleep prevented by (?P<by>.*))?')


def _convert_value(key: str, val: str) -> Union[int, str]:
    if key != 'hibernatefile' and _INT_RE.fullmatch(val):
        return int(val)
    return val


def _parse_preventers(by: Optional[str], is_live: bool) -> Optional[List[str]]:
    if by is None:
        return [] if is_live else None
    if by.endswith(')'):
        by = by[:-1]
    return [p for p in by.split(', ') if p]


def _split_setting(line: str) -> Optional[Tuple[str, str]]:
    content = line.lstrip(' \t')

    if content.startswith(('sleep ', 'sleep\t')):
        rest = content[5:].strip(' \t')
        if _SLEEP_RE.fullmatch(rest):
            return 'sleep', rest

    if content.startswith(('displaysleep ', 'displaysleep\t')):
        rest = content[12:].strip(' \t')
        check = rest[:-len(_DIM_SUFFIX)] if rest.endswith(_DIM_SUFFIX) else rest
        if _DISPLAYSLEEP_RE.fullmatch(check):
            return 'displaysleep', rest

    if '\t' in content:
        raw_key, raw_val = content.split('\t', 1)
        return raw_key.rstrip(' '), raw_val.strip(' \t')

    if '  ' in content:
        idx = content.index('  ')
        return content[:idx], content[idx:].strip(' \t')

    trimmed = content.rstrip(' \t')
    if ' ' in trimmed:
        raw_key, raw_val = trimmed.rsplit(' ', 1)
        return raw_key, raw_val

    return None


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    processed: List[JSONDictType] = []

    for entry in proc_data:
        section = entry['section']
        is_live = section == 'Currently in use'
        item: JSONDictType = {'section': section}

        for key, val in entry.items():
            if key == 'section':
                continue

            if key == 'sleep':
                match = _SLEEP_RE.fullmatch(val)
                if match:
                    item['sleep'] = int(match.group('val'))
                    item['sleep_prevented_by'] = _parse_preventers(match.group('by'), is_live)
                else:
                    item['sleep'] = _convert_value('sleep', val)
                continue

            if key == 'displaysleep':
                dim_captured = val.endswith(_DIM_SUFFIX)
                rest = val[:-len(_DIM_SUFFIX)] if dim_captured else val
                match = _DISPLAYSLEEP_RE.fullmatch(rest)
                if match:
                    item['displaysleep'] = int(match.group('val'))
                    item['displaysleep_prevented_by'] = _parse_preventers(match.group('by'), is_live)
                    item['displaysleep_graphics_dim_captured'] = dim_captured
                else:
                    item['displaysleep'] = _convert_value('displaysleep', val)
                continue

            item[key] = _convert_value(key, val)

        processed.append(item)

    return processed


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
    current_section: Optional[Dict] = None

    if jc.utils.has_data(data):
        for line in jc.utils.splitlines(data):
            if not line.strip(' \t'):
                continue

            if line[0] not in (' ', '\t'):
                header = line.rstrip(' \t')
                if not header.endswith(':') or header[:-1] not in _SECTIONS:
                    return []
                current_section = {'section': header[:-1]}
                raw_output.append(current_section)
                continue

            if current_section is None:
                return []

            pair = _split_setting(line)
            if pair is None:
                continue

            key = jc.utils.normalize_key(pair[0])
            if key and key != 'section':
                current_section[key] = pair[1]

    return raw_output if raw else _process(raw_output)
