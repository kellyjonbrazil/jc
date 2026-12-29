r"""jc - JSON Convert `7z l -slt` command output parser

> Note: Only the technical information switch (`-slt`) of the `l` (list)
> command is supported.
>
> 7-Zip 16.02 prints line breaks in file names and comments as they are, so
> these cannot be read reliably. Newer versions do not have this problem,
> except for an archive comment that contains a `Listing archive: ` line.

Usage (cli):

    $ 7z l -slt archive.7z | jc --sevenzip

or

    $ jc 7z l -slt archive.7z

Usage (module):

    import jc
    result = jc.parse('sevenzip', sevenzip_output)

Schema:

    [
      {
        "archive":              string,
        "type":                 string/null,
        "physical_size":        integer/null,
        "headers_size":         integer/null,
        "method":               string/null,
        "solid":                boolean/null,
        "blocks":               integer/null,
        "code_page":            string/null,
        "comment":              string/null,
        "volumes":              integer/null,
        "total_physical_size":  integer/null,
        "streams":              integer/null,
        "tail_size":            integer/null,
        "<property>":           string/null,     # [0]
        "files": [
          {
            "path":                 string,      # [1]
            "folder":               boolean/null,
            "size":                 integer/null,
            "packed_size":          integer/null,
            "modified":             string/null,
            "created":              string/null,
            "accessed":             string/null,
            "attributes":           string/null,
            "mode":                 string/null,
            "user":                 string/null,
            "group":                string/null,
            "user_id":              integer/null,
            "group_id":             integer/null,
            "symbolic_link":        string/null,
            "hard_link":            string/null,
            "device_major":         integer/null,
            "device_minor":         integer/null,
            "crc":                  string/null,
            "encrypted":            boolean/null,
            "comment":              string/null,
            "method":               string/null,
            "block":                integer/null,
            "host_os":              string/null,
            "version":              string/null,
            "volume_index":         integer/null,
            "offset":               integer/null,
            "<property>":           string/null  # [0]
          }
        ]
      }
    ]

    Only the properties that 7-Zip prints are included.

    [0] any other property, with its name in snake case
    [1] missing if the archive does not store a file name (e.g. xz)

Examples:

    $ 7z l -slt hello.7z | jc --sevenzip -p
    [
      {
        "archive": "hello.7z",
        "type": "7z",
        "physical_size": 138,
        "headers_size": 122,
        "method": "LZMA2:12",
        "solid": false,
        "blocks": 1,
        "files": [
          {
            "path": "hello.txt",
            "size": 12,
            "packed_size": 16,
            "modified": "2026-12-28 12:56:39",
            "attributes": "A_ -rw-r--r--",
            "crc": "AF083B2D",
            "encrypted": false,
            "method": "LZMA2:12",
            "block": 0
          }
        ]
      }
    ]

    $ 7z l -slt hello.7z | jc --sevenzip -p -r
    [
      {
        "archive": "hello.7z",
        "type": "7z",
        "physical_size": "138",
        "headers_size": "122",
        "method": "LZMA2:12",
        "solid": "-",
        "blocks": "1",
        "files": [
          {
            "path": "hello.txt",
            "size": "12",
            "packed_size": "16",
            "modified": "2026-12-28 12:56:39",
            "attributes": "A_ -rw-r--r--",
            "crc": "AF083B2D",
            "encrypted": "-",
            "method": "LZMA2:12",
            "block": "0"
          }
        ]
      }
    ]
"""
import re
from typing import Any, Dict, List, Optional
from jc.jc_types import JSONDictType
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.1'
    description = '`7z l -slt` command parser'
    author = 'aakashkamdi'
    author_email = 'https://github.com/aakashkamdi'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    magic_commands = ['7z l', '7za l', '7zr l', '7zz l']
    tags = ['command']


__version__ = info.version

# the first line of each archive, which is followed by its name
_LISTING_START = 'Listing archive: '

# the archive properties start after this line and the entries start after a
# line of dashes that follows them
_ARCHIVE_START = '--'

# the separator before the entries is ten dashes and the separator before the
# volume list of a split archive is four, so match any run of four or more
_SEPARATOR_RE = re.compile(r'^-{4,}$')

# the header of the normal `7z l` file table, which the -slt switch replaces
_TABLE_HEADER_RE = re.compile(r'^\s*Date\s+Time\s+Attr\s+')
_TABLE_RULE_RE = re.compile(r'^-{19} ')

_INT_KEYS = frozenset([
    'block',
    'blocks',
    'device_major',
    'device_minor',
    'group_id',
    'headers_size',
    'offset',
    'packed_size',
    'physical_size',
    'size',
    'streams',
    'tail_size',
    'total_physical_size',
    'user_id',
    'volume_index',
    'volumes'
])

_BOOL_KEYS = frozenset([
    'encrypted',
    'folder',
    'solid'
])


def _to_bool(value: str) -> Optional[bool]:
    """Convert the `+`/`-` flags 7-Zip prints to a boolean"""
    if value == '+':
        return True
    if value == '-':
        return False
    return None


def _convert(key: str, value: str) -> Any:
    """Convert a single value to the type its key calls for"""
    if key in _BOOL_KEYS:
        return _to_bool(value)

    if key in _INT_KEYS:
        return jc.utils.convert_to_int(value)

    return value or None


def _comment_end(lines: List[str], start: int) -> int:
    """
    Returns the index of the line that closes the comment of an archive
    which opens at `start`, or -1 if there is none. Only an archive comment
    is printed between { and } lines, so it ends at the last } line of the
    listing of its archive, even if the comment has such a line itself.
    """
    end = -1

    for idx in range(start + 1, len(lines)):
        if lines[idx].startswith(_LISTING_START):
            break
        if lines[idx] == '}':
            end = idx

    return end


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for archive in proc_data:
        files: List[JSONDictType] = archive['files']  # type: ignore

        for key in archive.copy():
            if key == 'files':
                continue
            archive[key] = _convert(key, archive[key])

        for entry in files:
            for key in entry.copy():
                entry[key] = _convert(key, entry[key])

    return proc_data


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

    if jc.utils.has_data(data):
        listing_found = False
        archive: Any = None
        current: Any = None
        empty_key: Optional[str] = None
        comment_key: Optional[str] = None
        comment_lines: List[str] = []
        comment_end = -1
        lines = list(jc.utils.splitlines(data))

        for idx, line in enumerate(lines):

            # a comment with several lines is printed between { and } lines,
            # below the line with its name
            if comment_key is not None:
                if idx == comment_end or (comment_end == -1 and line == '}'):
                    current[comment_key] = '\n'.join(comment_lines)
                    comment_key = None
                    comment_lines = []
                else:
                    comment_lines.append(line)
                continue

            if line == '{' and empty_key is not None:
                comment_key = empty_key
                comment_end = -1
                if current is archive:
                    comment_end = _comment_end(lines, idx)
                continue

            empty_key = None

            if line.startswith(_LISTING_START):
                listing_found = True
                archive = None
                current = None
                continue

            # a split archive prints the properties of the joined archive in a
            # second block, so keep adding to the same archive
            if line == _ARCHIVE_START:
                if archive is None:
                    archive = {}
                    raw_output.append(archive)  # type: ignore
                current = archive
                continue

            if archive is None:
                continue

            # the normal file table is not the -slt format
            if _TABLE_HEADER_RE.match(line) or _TABLE_RULE_RE.match(line):
                raise ParseError(
                    'Not 7z l -slt output. Use the -slt switch to list the archive.'
                )

            # the properties end and the entries begin
            if _SEPARATOR_RE.match(line):
                archive.setdefault('files', [])
                current = None
                continue

            # entries are separated by blank lines
            if not line.strip():
                current = None
                continue

            if ' = ' not in line:
                continue

            key, value = line.split(' = ', 1)
            key = jc.utils.normalize_key(key)

            if current is None:
                current = {}
                archive.setdefault('files', []).append(current)

            # the archive itself is also named with a `Path` property, and a
            # split archive names it again later; keep the first one
            if current is archive and key == 'path':
                archive.setdefault('archive', value)
                continue

            current[key] = value

            if not value:
                empty_key = key

        if not listing_found:
            raise ParseError('Not 7z l -slt output.')

        for item in raw_output:
            item.setdefault('files', [])

    return raw_output if raw else _process(raw_output)
