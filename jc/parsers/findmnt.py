r"""jc - JSON Convert `findmnt` command output parser

Supports `-a`, `-l`, `-r`, or no `findmnt` options.

> Note: Only the output with the header line is supported. `findmnt -n`
> (`--noheadings`) gives an error.

> Note: Newer versions of `findmnt` have a JSON output option.

> Note: Names that contain wide (e.g. CJK) characters can misalign the
> columns. Use `findmnt -l` or `findmnt -J` for those.

Usage (cli):

    $ findmnt | jc --findmnt

or

    $ jc findmnt

Usage (module):

    import jc
    result = jc.parse('findmnt', findmnt_command_output)

Schema:

    [
      {
        "target":                   string,
        "source":                   string,
        "fstype":                   string,
        "options": [
                                    string
        ],
        "kv_options": {
          "<key_name>":             string
        },
        "kv_options_repeated": {               # [0]
          "<key_name>": [
                                    string
          ]
        }
      }
    ]

    [0] only present when a key appears more than once (e.g. overlay
        `lowerdir+`). Lists every value of that key in order. `kv_options`
        has the last value.

Examples:

    $ findmnt | jc --findmnt -p
    [
      {
        "target": "/",
        "source": "/dev/mapper/centos-root",
        "fstype": "xfs",
        "options": [
          "rw",
          "relatime",
          "seclabel",
          "attr2",
          "inode64",
          "noquota"
        ]
      },
      {
        "target": "/sys/fs/cgroup",
        "source": "tmpfs",
        "fstype": "tmpfs",
        "options": [
          "ro",
          "nosuid",
          "nodev",
          "noexec",
          "seclabel"
        ],
        "kv_options": {
          "mode": "755"
        }
      },
      ...
    ]

    $ findmnt | jc --findmnt -p -r
    [
      {
        "target": "/",
        "source": "/dev/mapper/centos-root",
        "fstype": "xfs",
        "options": "rw,relatime,seclabel,attr2,inode64,noquota"
      },
      {
        "target": "/sys/fs/cgroup",
        "source": "tmpfs",
        "fstype": "tmpfs",
        "options": "ro,nosuid,nodev,noexec,seclabel,mode=755"
      },
      ...
    ]
"""
import re
from typing import List, Dict
from jc.jc_types import JSONDictType
from jc.parsers.universal import sparse_table_parse
from jc.parsers.mount import _split_options
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = '`findmnt` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['findmnt']
    tags = ['command']


__version__ = info.version

# a column name in the header line, e.g. TARGET, FS-OPTIONS, MAJ:MIN, USE%
_HEADER_WORD_RE = re.compile(r'[A-Z][A-Z0-9%:._-]*\Z')


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    # split normal options and k/v options
    for item in proc_data:
        reg_options = []
        kv_options = {}
        values: Dict = {}

        if item.get('options'):
            opt_list = _split_options(item['options'])

            for option in opt_list:
                if '=' in option:
                    k, v = option.split('=', maxsplit=1)

                    # remove one pair of quotes around the value
                    if len(v) > 1 and v.startswith('"') and v.endswith('"'):
                        v = v[1:-1]

                    kv_options[k] = v
                    values.setdefault(k, []).append(v)

                else:
                    reg_options.append(option)

            if reg_options:
                item['options'] = reg_options
            if kv_options:
                item['kv_options'] = kv_options

            repeated = {k: v for k, v in values.items() if len(v) > 1}
            if repeated:
                item['kv_options_repeated'] = repeated

    return proc_data


def _replace(matchobj):
    if matchobj:
        matchlen = len(matchobj.group(1))
        return ' ' * matchlen + '/'
    return ''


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
    table: List[str] = []

    if jc.utils.has_data(data):

        table = list(filter(None, jc.utils.splitlines(data)))

        if not all(_HEADER_WORD_RE.match(word) for word in table[0].split()):
            raise ParseError('Missing the findmnt header line (TARGET SOURCE ...). The output of `findmnt -n` is not supported.')

        table[0] = table[0].lower()

        # `findmnt -r` separates the columns with exactly one space, escapes
        # spaces in values and prints nothing for a blank value. Otherwise
        # the columns are aligned under the header and values can contain
        # spaces or be blank, so use the column positions. Aligned headers
        # can also be one space apart when no value is wider than its column
        # name: then a row has more spaces than `findmnt -r` prints, unless
        # every value fills its column and both readings are the same. A
        # single column has nothing to split and can be a tree.
        header = table[0].split()
        if '  ' in table[0].strip() or len(header) == 1 or any(
                row.count(' ') >= len(header) for row in table[1:]):
            # remove initial drawing characters
            table = [re.sub(r'^([│ ├─└─|`-]+)/', _replace, row, count=1) for row in table]
            raw_output = sparse_table_parse(table, delim='\x00')
        else:
            # `findmnt -r` does not draw a tree, so the rows are split as
            # they are. Keep the blank cells: they are two consecutive
            # separators.
            for row in table[1:]:
                raw_output.append(dict(zip(header, [x or None for x in row.split(' ')])))

    return raw_output if raw else _process(raw_output)
