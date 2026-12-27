r"""jc - JSON Convert `tnsnames.ora` file parser

Usage (cli):

    $ cat tnsnames.ora | jc --tnsnames

Usage (module):

    import jc
    result = jc.parse('tnsnames', tnsnames_file_output)

Schema:

    [
      {
        "name":                       string/null,   # [0]
        "aliases": [
                                      string
        ],
        "description": {                             # [1]
          "source_route":             string,
          "hops": [                                  # [2]
            {
              ...
            }
          ],
          "load_balance":             string,
          "failover":                 string,
          "connect_timeout":          string,
          "connect_timeout_ms":       integer/null,  # [3]
          "address_list": [
            {
              "load_balance":         string,
              "failover":             string,
              "address": [
                {
                  "protocol":         string,
                  "host":             string,
                  "port":             string,
                  "port_int":         integer/null,  # [3]
                  "key":              string
                }
              ]
            }
          ],
          "connect_data": {
            ...
          },
          ...
        },
        "description_list": {
          "description": [
            {
              ...
            }
          ]
        },
        "ifile":                      string         # [4]
      }
    ]

    [0] The first of the comma-separated net service names. `aliases` holds
        all of them.
    [1] Containers keep the parameter names (lower-cased) and the nesting of
        the file. `address`, `address_list`, and a `description` under
        `description_list` are always lists.
    [2] Only with `source_route`: the addresses in file order, including
        those in a nested `address_list`.
    [3] Numeric parameters keep the text from the file and get a converted
        field, null when it is not a number: `port_int`, `sdu_bytes`,
        `recv_buf_size_bytes`, `send_buf_size_bytes`, `queuesize_int`,
        `retries_int`, `retry_count_int`, `delay_seconds`,
        `server_wait_timeout_seconds`, `connect_timeout_ms`, and
        `transport_connect_timeout_ms`.
    [4] `IFILE` includes are items with the path in `ifile`, `name` null, and
        `aliases` empty. The included file is not read.

Examples:

    $ cat tnsnames.ora
    SALES =
      (DESCRIPTION =
        (ADDRESS_LIST =
          (LOAD_BALANCE = on)
          (FAILOVER = on)
          (ADDRESS = (PROTOCOL = tcp)(HOST = sales1-svr)(PORT = 1521))
          (ADDRESS = (PROTOCOL = tcp)(HOST = sales2-svr)(PORT = 1521))
        )
        (CONNECT_DATA =
          (SERVICE_NAME = sales.us.example.com)
          (SERVER = DEDICATED)
          (FAILOVER_MODE = (TYPE = SELECT)(METHOD = BASIC)(RETRIES = 180)(DELAY = 5))
        )
      )

    $ cat tnsnames.ora | jc --tnsnames -p
    [
      {
        "name": "SALES",
        "aliases": [
          "SALES"
        ],
        "description": {
          "address_list": [
            {
              "load_balance": "on",
              "failover": "on",
              "address": [
                {
                  "protocol": "tcp",
                  "host": "sales1-svr",
                  "port": "1521",
                  "port_int": 1521
                },
                {
                  "protocol": "tcp",
                  "host": "sales2-svr",
                  "port": "1521",
                  "port_int": 1521
                }
              ]
            }
          ],
          "connect_data": {
            "service_name": "sales.us.example.com",
            "server": "DEDICATED",
            "failover_mode": {
              "type": "SELECT",
              "method": "BASIC",
              "retries": "180",
              "retries_int": 180,
              "delay": "5",
              "delay_seconds": 5
            }
          }
        }
      }
    ]

    $ cat tnsnames.ora | jc --tnsnames -p -r
    [
      {
        "name": "SALES",
        "aliases": [
          "SALES"
        ],
        "description": {
          "address_list": [
            {
              "load_balance": "on",
              "failover": "on",
              "address": [
                {
                  "protocol": "tcp",
                  "host": "sales1-svr",
                  "port": "1521"
                },
                {
                  "protocol": "tcp",
                  "host": "sales2-svr",
                  "port": "1521"
                }
              ]
            }
          ],
          "connect_data": {
            "service_name": "sales.us.example.com",
            "server": "DEDICATED",
            "failover_mode": {
              "type": "SELECT",
              "method": "BASIC",
              "retries": "180",
              "delay": "5"
            }
          }
        }
      }
    ]
"""
import re
from typing import Any, Dict, List, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = 'Oracle `tnsnames.ora` file parser'
    author = 'Tung Lam'
    author_email = '53996158+tunglambk@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['file']


__version__ = info.version

# Oracle Net parameters that hold a number, with the name of the converted
# field added next to them in processed output. Everything else stays a string
# so a numeric-looking `sid` or `service_name` is not converted.
_int_fields = {
    'port': 'port_int',
    'sdu': 'sdu_bytes',
    'recv_buf_size': 'recv_buf_size_bytes',
    'send_buf_size': 'send_buf_size_bytes',
    'queuesize': 'queuesize_int',
    'retries': 'retries_int',
    'retry_count': 'retry_count_int',
    'delay': 'delay_seconds',
    'server_wait_timeout': 'server_wait_timeout_seconds'
}

# seconds by default, or milliseconds with an `ms` unit (Oracle 19c and later)
_ms_fields = {
    'connect_timeout': 'connect_timeout_ms',
    'transport_connect_timeout': 'transport_connect_timeout_ms'
}

_int_re = re.compile(r'[0-9]+')
_timeout_re = re.compile(r'([0-9]+)[ \t]*(ms)?', re.IGNORECASE)

# real connect descriptors are a few levels deep; this keeps very deep
# nesting from exhausting the Python stack
_max_depth = 100


def _add(node: Dict[str, Any], key: str, value: Any) -> None:
    """Add a parameter to a container, promoting a repeat to a list."""
    if key in node:
        existing = node[key]

        if isinstance(existing, list):
            existing.append(value)
        else:
            node[key] = [existing, value]
    else:
        node[key] = value


def _merge(node: Dict[str, Any], other: Dict[str, Any]) -> None:
    """Merge a container's parameters into the enclosing container."""
    for key, value in other.items():
        if isinstance(node.get(key), list) and isinstance(value, list):
            node[key].extend(value)
        else:
            _add(node, key, value)


def _strip_comments(data: str) -> str:
    """Remove `#` comments, leaving `#` inside quotation marks alone."""
    lines = []

    for line in jc.utils.splitlines(data):
        quote = ''

        for index, char in enumerate(line):
            if quote:
                if char == quote:
                    quote = ''
            elif char in ('"', "'"):
                quote = char
            elif char == '#':
                line = line[:index]
                break

        lines.append(line)

    return '\n'.join(lines)


def _normalize_lists(value: Any, key: str = '') -> None:
    """Make the repeatable `address`, `address_list`, and `description`
    parameters lists.

    `address` can repeat anywhere in a connect descriptor, `address_list` can
    repeat under a `DESCRIPTION`, and `description` repeats under a
    `DESCRIPTION_LIST`. All are lists even when a file only has one, so jq
    paths don't change from one file to the next.
    """
    if isinstance(value, dict):
        for child_key, child_value in value.items():
            repeatable = child_key in ('address', 'address_list') \
                or (child_key == 'description' and key == 'description_list')

            if repeatable and not isinstance(child_value, list):
                child_value = [child_value]
                value[child_key] = child_value

            _normalize_lists(child_value, child_key)
    elif isinstance(value, list):
        for item in value:
            _normalize_lists(item, key)


class _Parser():
    """Recursive-descent parser over the parenthesized file."""

    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.depth = 0
        self.warnings: List[str] = []

    def _warn(self, message: str) -> None:
        if message not in self.warnings:
            self.warnings.append(message)

    def _skip_ws(self) -> None:
        while self.pos < len(self.text) and self.text[self.pos].isspace():
            self.pos += 1

    def _skip_line(self) -> str:
        """Read the rest of the current line."""
        start = self.pos

        while self.pos < len(self.text) and self.text[self.pos] != '\n':
            self.pos += 1

        return self.text[start:self.pos]

    def _keyword(self) -> str:
        start = self.pos

        while self.pos < len(self.text) \
                and self.text[self.pos] not in '=()' \
                and not self.text[self.pos].isspace():
            self.pos += 1

        return self.text[start:self.pos]

    def _names(self) -> List[str]:
        """Read the comma-separated net service names up to the `=`."""
        names: List[str] = []

        while True:
            self._skip_ws()
            start = self.pos

            while self.pos < len(self.text) \
                    and self.text[self.pos] not in '=,()' \
                    and not self.text[self.pos].isspace():
                self.pos += 1

            name = self._clean(self.text[start:self.pos])

            if name:
                names.append(name)

            self._skip_ws()

            if self.pos < len(self.text) and self.text[self.pos] == ',':
                self.pos += 1
                continue

            break

        return names

    def _scalar(self) -> str:
        """Read a value up to the closing parenthesis of the current container."""
        start = self.pos

        while self.pos < len(self.text) and self.text[self.pos] != ')':
            self.pos += 1

        return self._clean(self.text[start:self.pos])

    @staticmethod
    def _clean(value: str) -> str:
        value = value.strip()

        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1].strip()

        return value

    def groups(self) -> Tuple[Dict[str, Any], List[JSONDictType]]:
        """Parse consecutive `( ... )` containers into a single node.

        A value can be spread over several containers, so
        `(ADDRESS = (PROTOCOL = tcp)(HOST = sales-svr))` gives the value of
        `ADDRESS` three parameters rather than one. The addresses found are
        also returned in file order.
        """
        node: Dict[str, Any] = {}
        addresses: List[JSONDictType] = []

        while True:
            self._skip_ws()

            if self.pos >= len(self.text) or self.text[self.pos] != '(':
                break

            child, child_addresses = self.group()
            _merge(node, child)
            addresses.extend(child_addresses)

        if addresses and 'source_route' in node:
            node['hops'] = addresses

        return node, addresses

    def _skip_group(self) -> None:
        """Step over a `( ... )` container without parsing it. The position is
        on the opening `(`."""
        level = 0

        while self.pos < len(self.text):
            char = self.text[self.pos]
            self.pos += 1

            if char == '(':
                level += 1
            elif char == ')':
                level -= 1

                if level == 0:
                    return

        self._warn('A container was not closed before the end of the input. '
                   'The last entry may be incomplete.')

    def group(self) -> Tuple[Dict[str, Any], List[JSONDictType]]:
        """Parse a `( ... )` container. The position is on the opening `(`."""
        if self.depth >= _max_depth:
            self._skip_group()
            self._warn(f'Skipped containers nested more than {_max_depth} levels deep.')
            return {}, []

        self.depth += 1

        try:
            return self._group()
        finally:
            self.depth -= 1

    def _group(self) -> Tuple[Dict[str, Any], List[JSONDictType]]:
        self.pos += 1
        node: Dict[str, Any] = {}
        addresses: List[JSONDictType] = []
        closed = False

        while True:
            self._skip_ws()

            if self.pos >= len(self.text):
                break

            char = self.text[self.pos]

            if char == ')':
                self.pos += 1
                closed = True
                break

            if char == '(':
                # a container with no parameter of its own; its contents belong
                # to the enclosing container
                child, child_addresses = self.groups()
                _merge(node, child)
                addresses.extend(child_addresses)
                continue

            key = self._keyword()
            self._skip_ws()

            if not key or self.pos >= len(self.text) or self.text[self.pos] != '=':
                # not a parameter; step over it so a stray token cannot loop
                if not key:
                    self.pos += 1
                self._warn('Skipped input that is not a `KEY = value` parameter.')
                continue

            self.pos += 1
            self._skip_ws()

            if self.pos < len(self.text) and self.text[self.pos] == '(':
                value, value_addresses = self.groups()
                _add(node, key.lower(), value)

                if key.lower() == 'address':
                    addresses.append(value)
                else:
                    addresses.extend(value_addresses)
            else:
                _add(node, key.lower(), self._scalar())

        if not closed:
            self._warn('A container was not closed before the end of the input. '
                       'The last entry may be incomplete.')

        return node, addresses

    def entries(self) -> List[JSONDictType]:
        """Parse the top-level `name = value` assignments."""
        found: List[JSONDictType] = []

        while True:
            self._skip_ws()

            if self.pos >= len(self.text):
                break

            if self.text[self.pos] == '(':
                # a container with no net service name; nothing to attach it to
                self.group()
                self._warn('Skipped a top-level container that has no net service name.')
                continue

            start = self.pos
            names = self._names()
            self._skip_ws()

            if not names or self.pos >= len(self.text) or self.text[self.pos] != '=':
                # not a parameter; skip the rest of the line so a stray token
                # cannot loop
                self.pos = start
                skipped = self._skip_line().strip()

                if skipped:
                    self._warn(f'Skipped input that is not a net service entry: {skipped!r}')

                continue

            self.pos += 1
            self._skip_ws()

            if names[0].lower() == 'ifile':
                found.append({
                    'name': None,
                    'aliases': [],
                    'ifile': self._clean(self._skip_line())
                })
                continue

            if self.pos < len(self.text) and self.text[self.pos] == '(':
                descriptor, _ = self.groups()
                found.append({'name': names[0], 'aliases': names, **descriptor})
                continue

            # a top-level scalar that is not IFILE; it has no connect
            # descriptor, so keep it out of the schema and warn instead
            value = self._clean(self._skip_line())
            self._warn(f'Skipped top-level scalar `{names[0]} = {value}`. '
                       'It is not a net service entry or IFILE.')

        if not found and not self.warnings:
            self._warn('No net service names found in the input.')

        return found


def _to_int(value: Any) -> Optional[int]:
    if isinstance(value, str) and _int_re.fullmatch(value):
        return int(value)

    return None


def _to_ms(value: Any) -> Optional[int]:
    if isinstance(value, str):
        match = _timeout_re.fullmatch(value)

        if match:
            number = int(match.group(1))
            return number if match.group(2) else number * 1000

    return None


def _convert(value: Any) -> Any:
    """Add the converted fields next to the numeric parameters of a parsed
    container, keeping the order of the keys."""
    if isinstance(value, list):
        return [_convert(item) for item in value]

    if not isinstance(value, dict):
        return value

    converted: Dict[str, Any] = {}

    for key, child_value in value.items():
        converted[key] = _convert(child_value)

        if key in _int_fields:
            converted[_int_fields[key]] = _to_int(child_value)
        elif key in _ms_fields:
            converted[_ms_fields[key]] = _to_ms(child_value)

    return converted


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    return [_convert(entry) for entry in proc_data]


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

    raw_output: List[JSONDictType] = []
    warnings: List[str] = []

    if jc.utils.has_data(data):
        parser = _Parser(_strip_comments(data))
        raw_output = parser.entries()
        _normalize_lists(raw_output)
        warnings = parser.warnings

    if warnings and not quiet:
        jc.utils.warning_message(warnings)

    return raw_output if raw else _process(raw_output)
