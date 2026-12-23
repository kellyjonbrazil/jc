r"""jc - JSON Convert `xprop` command output parser

Usage (cli):

    $ xprop -root | jc --xprop

or

    $ jc xprop -root

Usage (module):

    import jc
    result = jc.parse('xprop', xprop_command_output)

Schema:

    [
      {
        "name":             string,
        "type":             string/null,
        "value": [
                            string/integer/boolean
        ],
        "properties": {
          "<key>":          string/integer/boolean,
          "details": [
                            string
          ]
        },
        "message":          string
      }
    ]

Examples:

    $ xprop -name xeyes | jc --xprop -p
    [
      {
        "name": "WM_PROTOCOLS",
        "type": "ATOM",
        "value": [
          "WM_DELETE_WINDOW"
        ],
        "properties": {},
        "message": ""
      },
      {
        "name": "WM_CLIENT_LEADER",
        "type": "WINDOW",
        "value": [
          "0x20000a"
        ],
        "properties": {},
        "message": ""
      },
      {
        "name": "WM_LOCALE_NAME",
        "type": "STRING",
        "value": [
          "en_US.UTF-8"
        ],
        "properties": {},
        "message": ""
      },
      {
        "name": "WM_CLASS",
        "type": "STRING",
        "value": [
          "xeyes",
          "XEyes"
        ],
        "properties": {},
        "message": ""
      },
      ...
    ]

    $ xprop -name xeyes | jc --xprop -p -r
    [
      {
        "name": "WM_PROTOCOLS",
        "type": "ATOM",
        "value": "protocols  WM_DELETE_WINDOW"
      },
      {
        "name": "WM_CLIENT_LEADER",
        "type": "WINDOW",
        "value": "window id # 0x20000a"
      },
      {
        "name": "WM_CLASS",
        "type": "STRING",
        "value": "\"xeyes\", \"XEyes\""
      },
      ...
    ]
"""
import re
from typing import Any, Dict, List, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`xprop` command parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'freebsd']
    magic_commands = ['xprop']
    tags = ['command']


__version__ = info.version

# the colon that ends a name is followed by a space or the end of the line, so
# any other colon is part of the name
_NAME = r'[^\s=:()](?:(?:[^=:()]|:(?=[^\s=:()]))*[^\s=:()])?'

_PROP_EQ_RE = re.compile(
    rf'^({_NAME})(?:\(([^()]+)\))? = ?(.*)$',
    re.ASCII
)
_PROP_COLON_RE = re.compile(
    rf'^({_NAME})(?:\(([^()]+)\))?:(.*)$',
    re.ASCII
)
_PROP_MISSING_RE = re.compile(
    rf'^({_NAME}):  (not found\.|not defined\.|no such atom on any window\.)$',
    re.ASCII
)
_ID_PREFIX_RE = re.compile(
    r'^(?:bitmap|colormap|cursor|drawable|font|pixmap|visual|window) id #(?: |$)',
    re.ASCII
)
_MISSING_VALUES = {
    'not found.',
    'not defined.',
    'no such atom on any window.',
}
_INT_RE = re.compile(r'^-?[0-9]+$', re.ASCII)
_INITIAL_STATE_RE = re.compile(r'^Initial state is (.+?)\.?$', re.ASCII)
_KEY_CLEAN_RE = re.compile(r'[^a-z0-9]+', re.ASCII)
_ESCAPES = {
    '"': '"',
    '\\': '\\',
    'n': '\n',
    't': '\t',
    'r': '\r',
}


def _unescape_xprop_string(value: str) -> str:
    """Decode xprop backslash escapes inside a double-quoted string."""
    out: List[str] = []
    octets = bytearray()
    i = 0
    length = len(value)
    while i < length:
        ch = value[i]
        if octets and not (ch == '\\' and i + 1 < length and value[i + 1] in '01234567'):
            out.append(octets.decode('utf-8', errors='backslashreplace'))
            octets.clear()
        if ch == '\\' and i + 1 < length:
            nxt = value[i + 1]
            if nxt in _ESCAPES:
                out.append(_ESCAPES[nxt])
                i += 2
                continue
            if nxt in '01234567':
                j = i + 1
                while j < min(i + 4, length) and value[j] in '01234567':
                    j += 1
                octets.append(int(value[i + 1:j], 8) % 256)
                i = j
                continue
        out.append(ch)
        i += 1
    if octets:
        out.append(octets.decode('utf-8', errors='backslashreplace'))
    return ''.join(out)


def _split_tokens(text: str) -> Tuple[List[str], bool]:
    """Split a comma-separated xprop value list while respecting quotes."""
    tokens: List[str] = []
    buf: List[str] = []
    in_quotes = False
    escaped = False
    saw_quote = False

    for ch in text:
        if in_quotes:
            buf.append(ch)
            if escaped:
                escaped = False
            elif ch == '\\':
                escaped = True
            elif ch == '"':
                in_quotes = False
        elif ch == '"':
            in_quotes = True
            saw_quote = True
            buf.append(ch)
        elif ch == ',':
            tokens.append(''.join(buf).strip(' \t'))
            buf = []
        else:
            buf.append(ch)

    tokens.append(''.join(buf).strip(' \t'))
    return tokens, saw_quote


def _convert_scalar(token: str, numeric: bool) -> Any:
    """Convert a single xprop token to string, integer, or boolean."""
    if len(token) >= 2 and token[0] == '"' and token[-1] == '"':
        return _unescape_xprop_string(token[1:-1])
    if numeric and _INT_RE.match(token):
        return int(token)
    if token == 'True':
        return True
    if token == 'False':
        return False
    return token


def _parse_block(text: str) -> Dict[str, Any]:
    """Parse an indented multi-line xprop block such as WM_HINTS."""
    result: Dict[str, Any] = {}
    details: List[str] = []

    for raw_line in jc.utils.splitlines(text):
        line = raw_line.strip(' \t')
        if not line:
            continue

        init_match = _INITIAL_STATE_RE.match(line)
        if init_match:
            result['initial_state'] = init_match.group(1)
            continue

        if ':' in line:
            key_part, val_part = line.split(':', 1)
            key = _KEY_CLEAN_RE.sub('_', key_part.strip(' \t').lower()).strip('_')
            val = val_part.strip(' \t')
            if key:
                result[key] = _convert_scalar(val, numeric=True)
                continue

        details.append(line)

    if details:
        result['details'] = details

    return result


def _process_value(name: str, prop_type: Optional[str], value: str) -> List[Any]:
    """Convert an xprop value into a list of items."""
    stripped = value.strip(' \t')
    if not stripped:
        return []
    if name in ('WM_NAME', 'WM_ICON_NAME'):
        if stripped.startswith('"') and stripped.endswith('"'):
            stripped = stripped[1:-1]
        return [stripped]
    if stripped.startswith('protocols  '):
        stripped = stripped[len('protocols  '):]
    stripped = _ID_PREFIX_RE.sub('', stripped)
    if not stripped:
        return []
    if '\n' in value:
        return [value]
    if stripped.startswith('{') and stripped.endswith('}'):
        stripped = stripped[1:-1].strip(' \t')
        if not stripped:
            return []
    tokens, _ = _split_tokens(stripped)
    return [_convert_scalar(tok, numeric=prop_type in ('CARDINAL', 'INTEGER'))
            for tok in tokens]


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
        raw_val = entry.get('value')
        prop_type = entry.get('type')
        is_block = bool(entry.pop('_is_block', False))

        message = raw_val if entry.pop('_missing', False) else ''
        properties = _parse_block(raw_val) if is_block else {}
        value = [] if message or is_block else _process_value(entry['name'], prop_type, raw_val)
        processed.append({
            'name': entry['name'],
            'type': prop_type,
            'value': value,
            'properties': properties,
            'message': message,
        })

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

    raw_output: List[Dict[str, Any]] = []

    if jc.utils.has_data(data):
        lines = jc.utils.splitlines(data)
        i = 0
        total = len(lines)

        while i < total:
            line = lines[i]
            if not line or line[0] in ' \t':
                i += 1
                continue

            eq_match = _PROP_EQ_RE.match(line)
            if eq_match:
                name, prop_type, val = eq_match.groups()
                cont: List[str] = []
                while i + 1 < total and lines[i + 1].startswith((' ', '\t')):
                    i += 1
                    cont.append(lines[i])
                if cont:
                    val = '\n'.join(([val] if val else []) + cont)
                raw_output.append({
                    'name': name,
                    'type': prop_type,
                    'value': val,
                })
                i += 1
                continue

            missing_match = _PROP_MISSING_RE.match(line)
            if missing_match:
                name, msg = missing_match.groups()
                raw_output.append({'name': name, 'type': None, 'value': msg,
                                   **({'_missing': True} if not raw else {})})
                i += 1
                continue

            colon_match = _PROP_COLON_RE.match(line)
            if colon_match:
                name, prop_type, rest = colon_match.groups()
                val = rest.strip(' \t')
                cont = []
                while i + 1 < total and lines[i + 1].startswith((' ', '\t')):
                    i += 1
                    cont.append(lines[i])
                is_block = bool(cont) and not val
                if cont:
                    val = '\n'.join(([val] if val else []) + cont)
                entry: Dict[str, Any] = {
                    'name': name,
                    'type': prop_type,
                    'value': val,
                }
                if not raw and val in _MISSING_VALUES:
                    entry['_missing'] = True
                if is_block and not raw:
                    entry['_is_block'] = True
                raw_output.append(entry)
                i += 1
                continue

            i += 1

    return raw_output if raw else _process(raw_output)
