r"""jc - JSON Convert INI with nested sections file parser

Parses INI files that use bracket-nested section headers such as
`[Top][Middle][42]` (for example KDE KConfig files) into nested
dictionaries. Use `--ini` for plain INI files.

- Nested sections like `[a][b][c]` are merged into nested objects,
  preserving all section names (including numeric IDs) as keys.
- A trailing `[$i]` immutability flag on a section header (such as
  `[Group][$i]`) is stripped rather than creating a `$i` subgroup, and
  a lone `[$i]` header is ignored.
- Key flags and locale suffixes (such as `Exec[$e]` and `Name[de]`)
  stay part of the key name. KConfig escape sequences (`\s`, `\t`,
  `\n`, `\xNN`) are not decoded.
- Delimiter can be `=` or `:`. Missing values are supported. Unlike
  `--ini` (which always splits at the first delimiter), when a line
  contains both `:` and `=`, this parser splits at `=` unless `:` has
  adjacent whitespace before `=`. For example, `key:value=1` produces
  `{"key:value": "1"}` here, whereas `--ini` produces
  `{"key": "value=1"}`.
- Comment prefix can be `#` or `;`. Comments must be on their own line.
- If duplicate keys are found in the same section, only the last value
  will be used.
- If a section name has the same name as a key at the same level, the
  section data takes precedence over the key.

> Note: Values starting and ending with double or single quotation marks
> will have the marks removed. If you would like to keep the quotation
> marks, use the `-r` command-line argument or the `raw=True` argument in
> `parse()`.

Usage (cli):

    $ cat plasmarc | jc --ini-nested

Usage (module):

    import jc
    result = jc.parse('ini_nested', ini_file_output)

Schema:

INI document converted to a nested dictionary:

    {
      "<key1>":               string,
      "<section1>": {
        "<key1>":             string,
        "<subsection1>": {
          "<key1>":           string
        }
      }
    }

Examples:

    $ cat example.ini
    [Containments][1]
    plugin=org.kde.plasma.folder

    [Containments][1][Applets][26]
    immutability=1
    plugin=org.kde.plasma_applet_dict

    [Containments][1][Applets][26][Configuration][General]
    dictionary=all,fd-eng-rus

    $ cat example.ini | jc --ini-nested -p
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
                  "dictionary": "all,fd-eng-rus"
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
    description = 'INI with nested sections file parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'file', 'string']


__version__ = info.version

_ASCII_WS = ' \t'


def _indent_level(line: str) -> int:
    return len(line) - len(line.lstrip(_ASCII_WS))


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


def _split_key_value(line: str) -> Tuple[str, Optional[str]]:
    stripped = line.strip(_ASCII_WS)
    if stripped.startswith(('=', ':')):
        raise ParseError('Found a line with an empty key (a delimiter with no key name before it).')

    eq_pos = stripped.find('=')
    colon_pos = stripped.find(':')

    if eq_pos != -1 and colon_pos != -1:
        if colon_pos < eq_pos:
            before_colon = stripped[colon_pos - 1] in _ASCII_WS
            after_colon = (
                colon_pos + 1 < len(stripped)
                and stripped[colon_pos + 1] in _ASCII_WS
            )
            delim_pos = colon_pos if (before_colon or after_colon) else eq_pos
        else:
            delim_pos = eq_pos
    elif eq_pos != -1:
        delim_pos = eq_pos
    elif colon_pos != -1:
        delim_pos = colon_pos
    else:
        return stripped, None

    key = stripped[:delim_pos].rstrip(_ASCII_WS)
    if not key:
        raise ParseError('Found a line with an empty key (a delimiter with no key name before it).')

    value = stripped[delim_pos + 1:].lstrip(_ASCII_WS)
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


def _none_to_empty_string(data: Optional[str]) -> str:
    if data is None:
        return ''
    return data


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary representing the nested INI file.
    """
    stack: List[Dict[str, Any]] = [proc_data]
    while stack:
        current = stack.pop()
        for k, v in current.items():
            if isinstance(v, dict):
                stack.append(v)
            else:
                v = _none_to_empty_string(v)
                current[k] = jc.utils.remove_quotes(v)

    return proc_data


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

        Dictionary representing the nested INI file.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    # remove the BOM character, if present
    if data.startswith('\ufeff'):
        data = data[1:]

    raw_output: Dict[str, Any] = {}

    if jc.utils.has_data(data):
        current_section: Dict[str, Any] = raw_output
        current_key: Optional[str] = None
        current_indent: int = 0
        current_value_lines: Optional[List[str]] = None

        def flush() -> None:
            nonlocal current_key, current_value_lines
            if current_key is None:
                return

            if current_value_lines is None:
                final_value: Optional[str] = None
            else:
                while len(current_value_lines) > 1 and current_value_lines[-1] == '':
                    current_value_lines.pop()
                final_value = '\n'.join(current_value_lines)

            if not isinstance(current_section.get(current_key), dict):
                current_section[current_key] = final_value

            current_key = None
            current_value_lines = None

        for line in jc.utils.splitlines(data):
            stripped = line.strip(_ASCII_WS)

            if not stripped:
                if current_key is not None and current_value_lines is not None:
                    current_value_lines.append('')
                else:
                    flush()
                continue

            if stripped.startswith(('#', ';')):
                continue

            indent = _indent_level(line)

            if (
                current_key is not None
                and current_value_lines is not None
                and indent > current_indent
            ):
                current_value_lines.append(stripped)
                continue

            flush()

            section_parts = _parse_section_header(stripped)
            if section_parts is not None:
                if section_parts:
                    current_section = _get_or_create_section(raw_output, section_parts)
                continue

            key, value = _split_key_value(line)
            current_key = key
            current_indent = indent
            current_value_lines = None if value is None else [value]

        flush()

    return raw_output if raw else _process(raw_output)
