r"""jc - JSON Convert `lsattr` command output parser

> Note: filenames with newlines are not supported.

> Note: Only the default output is supported. The `-l`, `-p` and `-v`
> options give an error.

Usage (cli):

    $ lsattr | jc --lsattr

or

    $ jc lsattr

Usage (module):

    import jc
    result = jc.parse('lsattr', lsattr_command_output)

Schema:

Information from https://github.com/mirror/busybox/blob/2d4a3d9e6c1493a9520b907e07a41aca90cdfd94/e2fsprogs/e2fs_lib.c#L40
used to define field names

    [
      {
        "file":                           string,
        "compressed_file":                Optional[boolean],
        "compressed_dirty_file":          Optional[boolean],
        "compression_raw_access":         Optional[boolean],
        "secure_deletion":                Optional[boolean],
        "undelete":                       Optional[boolean],
        "synchronous_updates":            Optional[boolean],
        "synchronous_directory_updates":  Optional[boolean],
        "immutable":                      Optional[boolean],
        "append_only":                    Optional[boolean],
        "no_dump":                        Optional[boolean],
        "no_atime":                       Optional[boolean],
        "compression_requested":          Optional[boolean],
        "encrypted":                      Optional[boolean],
        "journaled_data":                 Optional[boolean],
        "indexed_directory":              Optional[boolean],
        "no_tailmerging":                 Optional[boolean],
        "top_of_directory_hierarchies":   Optional[boolean],
        "extents":                        Optional[boolean],
        "no_cow":                         Optional[boolean],
        "casefold":                       Optional[boolean],
        "inline_data":                    Optional[boolean],
        "project_hierarchy":              Optional[boolean],
        "verity":                         Optional[boolean],
        "dax":                            Optional[boolean],
        "dont_compress":                  Optional[boolean]
      }
    ]

Examples:

      $ sudo lsattr /etc/passwd | jc --lsattr
      [
        {
            "file": "/etc/passwd",
            "extents": true
        }
      ]
"""
import re
from typing import List, Dict
from jc.jc_types import JSONDictType
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.5'
    description = '`lsattr` command parser'
    author = 'Mark Rotner'
    author_email = 'rotner.mr@gmail.com'
    compatible = ['linux']
    magic_commands = ['lsattr']
    tags = ['command']


__version__ = info.version


# The width of the attributes field depends on the lsattr version: 22 letters
# in e2fsprogs 1.46.2+, 20 in 1.45, 18 in 1.44, 16 in 1.42 (suSDiadAcjItTehC),
# and 13 before extents were added (suSDiadAcjItT). The "h" (huge file)
# letter of the older versions has no field.
LINE_RE = re.compile(r'(?P<attributes>[BZXsuSDiadAcEjItTehCFNPVxm-]{13,}) (?P<filename>.*)')

# `lsattr -p` and `-v` print numbers before the attributes, `-l` prints the
# file name first and then `---` or long attribute names (No_Dump, Extents)
UNSUPPORTED_LINE_RE = re.compile(
    r' *[0-9]+ +(?:[0-9]+ +)?[BZXsuSDiadAcEjItTehCFNPVxm-]{13,} '
    r'|.* (?:---|[A-Z][A-Za-z_]*(?:, [A-Z][A-Za-z_]*)*)\Z'
)

# https://github.com/mirror/busybox/blob/2d4a3d9e6c1493a9520b907e07a41aca90cdfd94/e2fsprogs/e2fs_lib.c#L40
# https://git.kernel.org/pub/scm/fs/ext2/e2fsprogs.git/tree/lib/e2p/pf.c
# https://github.com/landley/toybox/blob/f1682dc79fd75f64042b5438918fe5a507977e1c/toys/other/lsattr.c#L97
ATTRIBUTES = {
    "B": "compressed_file",
    "Z": "compressed_dirty_file",
    "X": "compression_raw_access",
    "s": "secure_deletion",
    "u": "undelete",
    "S": "synchronous_updates",
    "D": "synchronous_directory_updates",
    "i": "immutable",
    "a": "append_only",
    "d": "no_dump",
    "A": "no_atime",
    "c": "compression_requested",
    "E": "encrypted",
    "j": "journaled_data",
    "I": "indexed_directory",
    "t": "no_tailmerging",
    "T": "top_of_directory_hierarchies",
    "e": "extents",
    "C": "no_cow",
    "F": "casefold",
    "N": "inline_data",
    "P": "project_hierarchy",
    "V": "verity",
    "x": "dax",
    "m": "dont_compress",
}


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for item in proc_data:
        if 'attributes' in item:
            for attribute in item['attributes']:
                attribute_key = ATTRIBUTES.get(attribute)
                if attribute_key:
                    item[attribute_key] = True
            del item['attributes']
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
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    output: List = []
    unsupported_lines = False

    cleandata = list(filter(None, jc.utils.splitlines(data)))

    if not jc.utils.has_data(data):
        return output

    for line in cleandata:
        # --------------e----- /etc/passwd
        line_split = re.match(LINE_RE, line)

        if line_split:
            attributes = line_split['attributes']
            file = line_split['filename']

            line_output: Dict = {}
            line_output['file'] = file
            line_output['attributes'] = attributes

            if line_output:
                output.append(line_output)

        elif UNSUPPORTED_LINE_RE.match(line):
            unsupported_lines = True

    if unsupported_lines and not output:
        raise ParseError('No attribute lines found. Only the default `lsattr` output is supported, not `lsattr -l`, `-p` or `-v`.')

    return output if raw else _process(output)
