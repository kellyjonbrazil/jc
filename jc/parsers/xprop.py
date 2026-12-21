r"""jc - JSON Convert `xprop` command output parser

Returns one entry per X11 property in the order printed by `xprop`.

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
        "value":            string/integer/boolean/array/object/null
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
        ]
      },
      {
        "name": "WM_CLIENT_LEADER",
        "type": "WINDOW",
        "value": "0x20000a"
      },
      {
        "name": "WM_CLASS",
        "type": "STRING",
        "value": [
          "xeyes",
          "XEyes"
        ]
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

_PROP_EQ_RE = re.compile(
    r'^([A-Za-z0-9_.-]+)\(([A-Za-z0-9_.-]+)\) = ?(.*)$',
    re.ASCII
)
_PROP_COLON_RE = re.compile(
    r'^([A-Za-z0-9_.-]+)\(([A-Za-z0-9_.-]+)\):(.*)$',
    re.ASCII
)
_PROP_MISSING_RE = re.compile(
    r'^([A-Za-z0-9_.-]+):  (not found\.|not defined\.|no such atom on any window\.)$',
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
    i = 0
    length = len(value)
    while i < length:
        ch = value[i]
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
                out.append(chr(int(value[i + 1:j], 8)))
                i = j
                continue
        out.append(ch)
        i += 1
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


def _process_value(prop_type: Optional[str], value: str, is_block: bool) -> Any:
    """Convert one raw xprop property value according to its format."""
    if value in _MISSING_VALUES:
        return None

    stripped = value.strip(' \t')
    if not stripped:
        return None

    if is_block:
        return _parse_block(value)

    if stripped.startswith('protocols  '):
        items = [item.strip(' \t') for item in stripped[len('protocols  '):].split(',')]
        return [item for item in items if item]

    if stripped.startswith('window id # '):
        return stripped[len('window id # '):].strip(' \t')

    if '\n' in value:
        return value

    numeric = prop_type in ('CARDINAL', 'INTEGER')

    if stripped.startswith('{') and stripped.endswith('}'):
        inner = stripped[1:-1].strip(' \t')
        if not inner:
            return []
        tokens, _ = _split_tokens(inner)
        return [_convert_scalar(tok, numeric=numeric) for tok in tokens]

    tokens, saw_quote = _split_tokens(stripped)
    if len(tokens) > 1:
        return [_convert_scalar(tok, numeric=numeric) for tok in tokens]

    if saw_quote:
        return _convert_scalar(tokens[0], numeric=False)

    return _convert_scalar(tokens[0], numeric=numeric)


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

        if isinstance(raw_val, str):
            val = _process_value(prop_type, raw_val, is_block)
        else:
            val = raw_val

        processed.append({
            'name': entry['name'],
            'type': prop_type,
            'value': val,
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
                if is_block and not raw:
                    entry['_is_block'] = True
                raw_output.append(entry)
                i += 1
                continue

            missing_match = _PROP_MISSING_RE.match(line)
            if missing_match:
                name, msg = missing_match.groups()
                raw_output.append({
                    'name': name,
                    'type': None,
                    'value': msg,
                })
                i += 1
                continue

            i += 1

    return raw_output if raw else _process(raw_output)
