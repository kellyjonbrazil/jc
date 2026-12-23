r"""jc - JSON Convert KDE KConfig file parser

Parses KDE KConfig files (such as `plasmarc`, `kdeglobals`, and `kwinrc`)
with bracket-nested group headers like `[Top][Middle][42]` into nested
dictionaries. Use `--ini` for plain INI files.

- Nested groups like `[a][b][c]` are merged into nested objects,
  preserving all group names (including numeric IDs) as keys.
- A trailing `[$i]` immutability flag on a group header (such as
  `[Group][$i]`) is stripped rather than creating a `$i` subgroup, and
  a lone `[$i]` header is ignored.
- Key flags and locale suffixes (such as `Exec[$e]` and `Name[de]`)
  stay part of the key name.
- Key/value lines split only at the first `=`. Missing values are
  supported.
- Only lines starting with `#` are treated as comments. Lines starting
  with `;` are parsed as entries.
- Each line is its own entry; continuation lines are not supported.
- If duplicate keys are found in the same group, only the last value
  will be used.
- If a group name has the same name as a key at the same level, the
  group data takes precedence over the key.

> Note: KConfig escape sequences (`\s`, `\t`, `\n`, `\r`, `\\`, `\xNN`)
> in group names, key names, and values are decoded by default. If you
> would like to keep escape sequences as written, use the `-r`
> command-line argument or the `raw=True` argument in `parse()`.

Usage (cli):

    $ cat plasmarc | jc --kconfig

Usage (module):

    import jc
    result = jc.parse('kconfig', kconfig_file_output)

Schema:

KConfig document converted to a nested dictionary:

    {
      "<key1>":               string,
      "<group1>": {
        "<key1>":             string,
        "<subgroup1>": {
          "<key1>":           string
        }
      }
    }

Examples:

    $ cat example.rc
    [Containments][1]
    plugin=org.kde.plasma.folder

    [Containments][1][Applets][26]
    immutability=1
    plugin=org.kde.plasma_applet_dict

    [Containments][1][Applets][26][Configuration][General]
    dictionary=all,fd-eng-rus
    greeting=\shello\nworld\s

    $ cat example.rc | jc --kconfig -p
    {
      "Containments": {
        "1": {
          "plugin": "org.kde.plasma.folder",
          "Applets": {
            "26": {
              "immutability": "1",
              "plugin": "org.kde.plasma_applet_dict",
              "Configuration": {
                "General": {
                  "dictionary": "all,fd-eng-rus",
                  "greeting": " hello\nworld "
                }
              }
            }
          }
        }
      }
    }

    $ cat example.rc | jc --kconfig -p -r
    {
      "Containments": {
        "1": {
          "plugin": "org.kde.plasma.folder",
          "Applets": {
            "26": {
              "immutability": "1",
              "plugin": "org.kde.plasma_applet_dict",
              "Configuration": {
                "General": {
                  "dictionary": "all,fd-eng-rus",
                  "greeting": "\\shello\\nworld\\s"
                }
              }
            }
          }
        }
      }
    }
"""
from typing import Any, Dict, List, Optional, Tuple
from jc.exceptions import ParseError
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = 'KDE KConfig file parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'file', 'string']


__version__ = info.version

_ASCII_WS = ' \t'
_HEX_DIGITS = frozenset('0123456789abcdefABCDEF')
_SIMPLE_ESCAPES = {
    's': ' ',
    't': '\t',
    'n': '\n',
    'r': '\r',
    '\\': '\\',
}


def _parse_section_header(stripped: str) -> Optional[List[str]]:
    if not (stripped.startswith('[') and stripped.endswith(']')):
        return None

    header = stripped[1:-1]
    if not header:
        raise ParseError('Found an empty section header.')

    parts = header.split('][')
    if any(not part for part in parts):
        raise ParseError(f'Found an empty nested section name in "{stripped}".')

    if parts[-1] == '$i':
        parts.pop()

    return parts


def _split_key_value(stripped: str) -> Tuple[str, Optional[str]]:
    if stripped.startswith('='):
        raise ParseError('Found a line with an empty key (a delimiter with no key name before it).')

    eq_pos = stripped.find('=')
    if eq_pos == -1:
        return stripped, None

    key = stripped[:eq_pos].rstrip(_ASCII_WS)
    if not key:
        raise ParseError('Found a line with an empty key (a delimiter with no key name before it).')

    value = stripped[eq_pos + 1:].lstrip(_ASCII_WS)
    return key, value


def _get_or_create_section(root: Dict[str, Any], parts: List[str]) -> Dict[str, Any]:
    target = root
    for part in parts:
        existing = target.get(part)
        if not isinstance(existing, dict):
            existing = {}
            target[part] = existing
        target = existing
    return target


def _decode_escapes(value: str) -> str:
    """Decode KConfig escape sequences in a group name, key name, or value."""
    if '\\' not in value:
        return value

    out: List[str] = []
    i = 0
    length = len(value)

    while i < length:
        ch = value[i]
        if ch != '\\' or i + 1 >= length:
            out.append(ch)
            i += 1
            continue

        nxt = value[i + 1]
        if nxt in _SIMPLE_ESCAPES:
            out.append(_SIMPLE_ESCAPES[nxt])
            i += 2
            continue

        if (
            nxt == 'x'
            and i + 3 < length
            and value[i + 2] in _HEX_DIGITS
            and value[i + 3] in _HEX_DIGITS
        ):
            raw_bytes = bytearray()
            while (
                i + 3 < length
                and value[i] == '\\'
                and value[i + 1] == 'x'
                and value[i + 2] in _HEX_DIGITS
                and value[i + 3] in _HEX_DIGITS
            ):
                raw_bytes.append(int(value[i + 2:i + 4], 16))
                i += 4
            out.append(raw_bytes.decode('utf-8', errors='replace'))
            continue

        out.append('\\')
        out.append(nxt)
        i += 2

    return ''.join(out)


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary representing the KConfig file.
    """
    result: Dict[str, Any] = {}
    stack: List[Tuple[Dict[str, Any], Dict[str, Any]]] = [(result, proc_data)]
    while stack:
        dst, src = stack.pop()
        for k, v in src.items():
            decoded_key = _decode_escapes(k)
            if isinstance(v, dict):
                existing = dst.get(decoded_key)
                if not isinstance(existing, dict):
                    existing = {}
                    dst[decoded_key] = existing
                stack.append((existing, v))
            else:
                decoded_val = '' if v is None else _decode_escapes(v)
                if not isinstance(dst.get(decoded_key), dict):
                    dst[decoded_key] = decoded_val

    return result


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> JSONDictType:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        Dictionary representing the KConfig file.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    # remove the BOM character, if present
    if data.startswith('\ufeff'):
        data = data[1:]

    raw_output: Dict[str, Any] = {}

    if jc.utils.has_data(data):
        current_section: Dict[str, Any] = raw_output

        for line in jc.utils.splitlines(data):
            stripped = line.strip(_ASCII_WS)

            if not stripped or stripped.startswith('#'):
                continue

            section_parts = _parse_section_header(stripped)
            if section_parts is not None:
                if section_parts:
                    current_section = _get_or_create_section(raw_output, section_parts)
                continue

            key, value = _split_key_value(stripped)
            if not isinstance(current_section.get(key), dict):
                current_section[key] = value

    return raw_output if raw else _process(raw_output)
