r"""jc - JSON Convert `asciitable` parser

This parser converts ASCII and Unicode text tables with single-line rows.

Column headers must be at least two spaces apart from each other. If headers
give the same key, a numeric suffix is added to the later ones (e.g. `foo`,
`foo_2`). For best results, column headers should be left-justified. If
column separators are present, then non-left-justified headers will be fixed
automatically.

Row separators are optional and are ignored. Each non-row-separator line is
considered a separate row in the table.

For example:

    ╒══════════╤═════════╤════════╕
    │ foo      │ bar     │ baz    │
    ╞══════════╪═════════╪════════╡
    │ good day │         │ 12345  │
    ├──────────┼─────────┼────────┤
    │ hi there │ abc def │ 3.14   │
    ╘══════════╧═════════╧════════╛

or

    +-----------------------------+
    | foo        bar       baz    |
    +-----------------------------+
    | good day             12345  |
    | hi there   abc def   3.14   |
    +-----------------------------+

or

    | foo      | bar     | baz    |
    |----------|---------|--------|
    | good day |         | 12345  |
    | hi there | abc def | 3.14   |

or

    foo        bar       baz
    ---------  --------  ------
    good day             12345
    hi there   abc def   3.14

or

    foo        bar       baz
    good day             12345
    hi there   abc def   3.14

etc...

Headers (keys) are converted to snake-case. All values are returned as
strings, except empty strings, which are converted to None/null. A header
that is only a symbol gets a name: `number` (#), `percent` (%), `dollar` ($),
`euro` (€), or `pound` (£).

> Note: To preserve the case of the keys use the `-r` cli option or
> `raw=True` argument in `parse()`.

> Note: table column separator characters (e.g. `|` and `│`) inside the
> cell data are replaced with spaces.

Usage (cli):

    $ cat table.txt | jc --asciitable

Usage (module):

    import jc
    result = jc.parse('asciitable', asciitable_string)

Schema:

    [
      {
        "column_name1":     string,    # empty string is null
        "column_name2":     string     # empty string is null
      }
    ]

Examples:

    $ echo '
    >     ╒══════════╤═════════╤════════╕
    >     │ foo      │ bar     │ baz    │
    >     ╞══════════╪═════════╪════════╡
    >     │ good day │         │ 12345  │
    >     ├──────────┼─────────┼────────┤
    >     │ hi there │ abc def │ 3.14   │
    >     ╘══════════╧═════════╧════════╛' | jc --asciitable -p
    [
      {
        "foo": "good day",
        "bar": null,
        "baz": "12345"
      },
      {
        "foo": "hi there",
        "bar": "abc def",
        "baz": "3.14"
      }
    ]

    $ echo '
    >     foo        bar       baz
    >     ---------  --------  ------
    >     good day             12345
    >     hi there   abc def   3.14'  | jc --asciitable -p
    [
      {
        "foo": "good day",
        "bar": null,
        "baz": "12345"
      },
      {
        "foo": "hi there",
        "bar": "abc def",
        "baz": "3.14"
      }
    ]
"""
import re
import unicodedata
from functools import lru_cache
from typing import Callable, List, Dict, Set, Tuple
import jc.utils
from jc.parsers.universal import sparse_table_parse
from jc.utils import char_width


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.5'
    description = 'ASCII and Unicode table parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['generic', 'string']


__version__ = info.version


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    # normalize keys: convert to lowercase. Each distinct key is converted
    # once and the result is shared by all rows. Keys that become the same
    # get a numeric suffix.
    keys = list(dict.fromkeys(key for item in proc_data for key in item))
    lower_keys = dict(zip(keys, _unique_keys([key.lower() for key in keys])))

    return [{lower_keys[key]: value for key, value in item.items()} for item in proc_data]


def _unique_keys(keys: List[str]) -> List[str]:
    """
    Return the keys with a numeric suffix (`_2`, `_3`, ...) added to each
    repeated key, so no column replaces another one. The first column keeps
    the key, and a suffixed key is never one of the given keys.
    """
    taken = set(keys)
    seen: Set[str] = set()
    last_suffix: Dict[str, int] = {}
    result: List[str] = []
    for key in keys:
        if key in seen:
            suffix = last_suffix.get(key, 1)
            new_key = key
            while new_key in taken:
                suffix += 1
                new_key = f'{key}_{suffix}'
            last_suffix[key] = suffix
            taken.add(new_key)
            key = new_key
        seen.add(key)
        result.append(key)

    return result


# a complete CSI sequence (e.g. an SGR color code): parameter bytes and a
# final byte. `|` is not taken as the final byte so an incomplete sequence at
# the end of a cell does not remove the padding and separator after it.
_ansi_escape = re.compile(r'(?:\x9B|\x1B\[)[0-?]*[@-{}~]')

# characters that make up a row separator line
_separator_chars = frozenset('-=+|: \t' + ''.join(chr(c) for c in range(0x2500, 0x2580)))


def _remove_ansi(string: str) -> str:
    return _ansi_escape.sub('', string)


def _display_width(string: str) -> int:
    """number of terminal cells a string fills"""
    return sum(1 if c < '\x80' else char_width(c) for c in string)


def _lstrip(string: str) -> str:
    """find the leftmost non-whitespace character and lstrip to that index"""
    lstrip_list = [x for x in jc.utils.splitlines(string) if not len(x.strip()) == 0]
    start_points = (len(x) - len(x.lstrip()) for x in lstrip_list)
    min_point = min(start_points)
    new_lstrip_list = (x[min_point:] for x in lstrip_list)
    return '\n'.join(new_lstrip_list)


def _cut_cells(line: str, cells: int) -> str:
    """cut a line after the given number of display cells"""
    width = 0
    for i, char in enumerate(line):
        # zero-width characters stay with the character before them
        if width >= cells and char_width(char) > 0:
            return line[:i]
        width += 1 if char < '\x80' else char_width(char)

    return line


def _rstrip(string: str) -> str:
    """find the rightmost non-whitespace cell and rstrip to that position"""
    rstrip_list = [x for x in jc.utils.splitlines(string) if not len(x.strip()) == 0]
    end_points = (_display_width(x.rstrip()) for x in rstrip_list)
    max_point = max(end_points)
    new_rstrip_list = (_cut_cells(x, max_point) for x in rstrip_list)
    return '\n'.join(new_rstrip_list)


def _strip(string: str) -> str:
    string = _lstrip(string)
    string = _rstrip(string)
    return string


@lru_cache(maxsize=32)
def _is_separator(line: str) -> bool:
    """returns true if a table separator line is found"""
    # This function is cacheable since tables have identical separators
    strip_line = line.strip()

    # a data row can start and end like a separator (e.g. `--name  1  --`)
    if not _separator_chars.issuperset(strip_line):
        return False

    if any((
        strip_line.startswith('|-') and strip_line.endswith('-|'),
        strip_line.startswith('━━') and strip_line.endswith('━━'),
        strip_line.startswith('──') and strip_line.endswith('──'),
        strip_line.startswith('┄┄') and strip_line.endswith('┄┄'),
        strip_line.startswith('┅┅') and strip_line.endswith('┅┅'),
        strip_line.startswith('┈┈') and strip_line.endswith('┈┈'),
        strip_line.startswith('┉┉') and strip_line.endswith('┉┉'),
        strip_line.startswith('══') and strip_line.endswith('══'),
        strip_line.startswith('--') and strip_line.endswith('--'),
        strip_line.startswith('==') and strip_line.endswith('=='),
        strip_line.startswith('+=') and strip_line.endswith('=+'),
        strip_line.startswith('+-') and strip_line.endswith('-+'),
        strip_line.startswith('╒') and strip_line.endswith('╕'),
        strip_line.startswith('╞') and strip_line.endswith('╡'),
        strip_line.startswith('╘') and strip_line.endswith('╛'),
        strip_line.startswith('┏') and strip_line.endswith('┓'),
        strip_line.startswith('┣') and strip_line.endswith('┫'),
        strip_line.startswith('┗') and strip_line.endswith('┛'),
        strip_line.startswith('┡') and strip_line.endswith('┩'),
        strip_line.startswith('┢') and strip_line.endswith('┪'),
        strip_line.startswith('┟') and strip_line.endswith('┧'),
        strip_line.startswith('┞') and strip_line.endswith('┦'),
        strip_line.startswith('┠') and strip_line.endswith('┨'),
        strip_line.startswith('┝') and strip_line.endswith('┥'),
        strip_line.startswith('┍') and strip_line.endswith('┑'),
        strip_line.startswith('┕') and strip_line.endswith('┙'),
        strip_line.startswith('┎') and strip_line.endswith('┒'),
        strip_line.startswith('┖') and strip_line.endswith('┚'),
        strip_line.startswith('╓') and strip_line.endswith('╖'),
        strip_line.startswith('╟') and strip_line.endswith('╢'),
        strip_line.startswith('╙') and strip_line.endswith('╜'),
        strip_line.startswith('╔') and strip_line.endswith('╗'),
        strip_line.startswith('╠') and strip_line.endswith('╣'),
        strip_line.startswith('╚') and strip_line.endswith('╝'),
        strip_line.startswith('┌') and strip_line.endswith('┐'),
        strip_line.startswith('├') and strip_line.endswith('┤'),
        strip_line.startswith('└') and strip_line.endswith('┘'),
        strip_line.startswith('╭') and strip_line.endswith('╮'),
        strip_line.startswith('╰') and strip_line.endswith('╯')
    )):
        return True
    return False


# names for the headers that are only a symbol
_SYMBOL_NAMES = {'#': 'number', '%': 'percent', '$': 'dollar', '€': 'euro', '£': 'pound'}

# private-use characters that stand for these symbols until the key is made.
# They fill one terminal cell, like the symbols
_SYMBOL_MARKS = {symbol: chr(0xE000 + i) for i, symbol in enumerate(_SYMBOL_NAMES)}
_MARK_NAMES = {mark: _SYMBOL_NAMES[symbol] for symbol, mark in _SYMBOL_MARKS.items()}


def _replace_special(text: str, replace: Callable[[str], str], keep: str) -> str:
    """
    Replace each special character with the result of replace(char).
    Letters and digits of any script, combining marks after them, and the
    characters in keep are not special.
    """
    def replace_run(match):
        # the character before a run of special characters is an ASCII
        # letter or digit, or a character in keep
        in_word = match.start() > 0 and text[match.start() - 1].isalnum()
        chars = []
        for char in match.group():
            if char.isalnum() or (in_word and unicodedata.category(char)[0] == 'M'):
                in_word = True
            else:
                in_word = False
                char = replace(char)
            chars.append(char)
        return ''.join(chars)

    return re.sub('[^a-zA-Z0-9' + re.escape(keep) + ']+', replace_run, text)


def _snake_case(line: str) -> str:
    """
    Replace spaces between words and special characters with an underscore.
    Ignore the replacement char (�) used for header padding.

    The header names must stay at their display positions since
    sparse_table_parse uses them to find the columns of the data rows. So a
    special character is replaced with one underscore for each terminal cell
    it fills (two for East Asian wide characters). Combining and zero-width
    characters fill no cell: they are kept here and replaced in
    _fixup_headers, which also removes the repeated underscores. Letters and
    digits are kept as they are, so they keep their width.
    """
    # special characters
    line = _replace_special(line, lambda c: _SYMBOL_MARKS.get(c) or '_' * char_width(c) or c, '� ')
    # spaces between words. Only letters, digits, underscores and zero-width
    # special characters are left in the words.
    line = re.sub(r'(?<=[^� ]) (?=[^� ])', '_', line)
    return line


_problem_header_pattern = re.compile(r'(?:\| )( +)([^|]+)')


def _normalize_rows(table: str) -> List[str]:
    """
    returns a List of row strings. Header is snake-cased
    """
    result: List[str] = []
    table_lines = jc.utils.splitlines(table)
    max_len = max([_display_width(x) for x in table_lines]) if table_lines else 0
    for line in table_lines:
        # skip blank lines
        if not line.strip():
            continue

        # skip separators
        if _is_separator(line):
            continue

        # header or data row found - remove column separators
        if not result:  # this is the header row
            # pad the header to the table width in display cells. Data rows
            # do not need to be padded since sparse_table_parse handles short
            # lines.
            line = line + ' ' * (max_len - _display_width(line))

            # normalize the separator
            line = line.replace('│', '|')\
                       .replace('┃', '|')\
                       .replace('┆', '|')\
                       .replace('┇', '|')\
                       .replace('┊', '|')\
                       .replace('┋', '|')\
                       .replace('╎', '|')\
                       .replace('╏', '|')\
                       .replace('║', '|')

            # find the number of chars to pad in front of headers that are too
            # far away from the separator. Replace spaces with unicode char: �
            # we will remove this char from headers after sparse_table_parse
            # Each header is padded in place, in a single pass.
            line = _problem_header_pattern.sub(
                lambda m: '| ' + '\ufffd' * len(m.group(1)) + m.group(2),
                line
            )

            line = line.replace('|', ' ')
            result.append(_snake_case(line))
            continue

        # this is a data row
        line = line.replace('|', ' ')\
                   .replace('│', ' ')\
                   .replace('┃', ' ')\
                   .replace('┆', ' ')\
                   .replace('┇', ' ')\
                   .replace('┊', ' ')\
                   .replace('┋', ' ')\
                   .replace('╎', ' ')\
                   .replace('╏', ' ')\
                   .replace('║', ' ')
        result.append(line)

    return result


def _key_name(name: str) -> str:
    """
    return the key of a snake-cased column name: remove consecutive
    underscores and any trailing underscores. A column name that is only a
    symbol (e.g. `#`) gets the name of the symbol.
    """
    # remove replacement character
    name = name.replace('�', '')
    # only symbols
    symbols = name.replace('_', '')
    if symbols and all(char in _MARK_NAMES for char in symbols):
        return '_'.join(dict.fromkeys(_MARK_NAMES[char] for char in symbols))
    # replace zero-width special characters kept by _snake_case
    name = _replace_special(name, lambda c: '_', '_')
    # remove consecutive underscores
    name = re.sub(r'__+', '_', name)
    # remove trailing underscores
    return re.sub(r'_+$', '', name)


# hex digits to variation selectors, which fill no terminal cell
_TAG_CHARS = str.maketrans('0123456789abcdef', ''.join(chr(c) for c in range(0xFE00, 0xFE10)))


def _header_keys(header: str) -> Tuple[str, Dict[str, str]]:
    """
    Return the header row to give to sparse_table_parse and the key of each
    column name in it.

    sparse_table_parse keeps one column for each distinct name. If column
    names are repeated, a different tag of zero-width characters (variation
    selectors) is added after every name. The tags fill no terminal cell, so
    the columns stay at their positions.
    """
    names = header.split()
    columns = names
    if len(set(names)) < len(names):
        tag_len = len(f'{len(names) - 1:x}')
        index = iter(range(len(names)))

        def add_tag(match):
            return match.group() + f'{next(index):0{tag_len}x}'.translate(_TAG_CHARS)

        header = re.sub(r'\S+', add_tag, header)
        columns = header.split()

    keys = _unique_keys([_key_name(name) for name in names])
    return header, dict(zip(columns, keys))


def _fixup_headers(table: List[Dict], keys: Dict[str, str]) -> List[Dict]:
    """rename the columns to their keys"""
    return [{keys[k]: v for k, v in row.items()} for row in table]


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

    raw_output: List = []

    if jc.utils.has_data(data):
        data = _remove_ansi(data)
        data = _strip(data)
        data_list = _normalize_rows(data)
        data_list[0], keys = _header_keys(data_list[0])
        raw_table = sparse_table_parse(data_list)
        raw_output = _fixup_headers(raw_table, keys)

    return raw_output if raw else _process(raw_output)
