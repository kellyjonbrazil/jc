r"""jc - JSON Convert `cksum` command output parser

This parser works with the following checksum calculation utilities:
- `sum`
- `cksum`

> Note: The digests of `cksum -a` (e.g. `cksum -a sha256`) are not supported
> by this parser and give an error. Use the `hashsum` parser instead.

Usage (cli):

    $ cksum file.txt | jc --cksum

or

    $ jc cksum file.txt

Usage (module):

    import jc
    result = jc.parse('cksum', cksum_command_output)

Schema:

    [
      {
        "filename":     string/null,
        "checksum":     integer,
        "blocks":       integer
      }
    ]

Examples:

    $ cksum * | jc --cksum -p
    [
      {
        "filename": "__init__.py",
        "checksum": 4294967295,
        "blocks": 0
      },
      {
        "filename": "airport.py",
        "checksum": 2208551092,
        "blocks": 3745
      },
      {
        "filename": "airport_s.py",
        "checksum": 1113817598,
        "blocks": 4572
      },
      ...
    ]
"""
import re

import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`cksum` and `sum` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['cksum', 'sum']
    tags = ['command']


__version__ = info.version

_CHECKSUM_RE = re.compile(r'[ \t]*[0-9]+[ \t]+[0-9]+(?:[ \t]|\Z)')


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'checksum', 'blocks'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

    return proc_data


def parse(data, raw=False, quiet=False):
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

    raw_output = []

    if jc.utils.has_data(data):

        # -z/--zero: each record ends with NUL instead of a newline
        for line in filter(None, jc.utils.splitlines(data, split_nul=True)):
            # `cksum -a` prints `SHA256 (file) = <digest>`, or
            # `<digest>  file` with --untagged
            if not _CHECKSUM_RE.match(line):
                raise ParseError('Not a checksum and a number of blocks or bytes. For digests (e.g. `cksum -a sha256`) use the hashsum parser.')

            checksum, rest = re.split(r'[ \t]+', line.lstrip(' \t'), maxsplit=1)
            # Consume only the delimiter after the blocks field so whitespace
            # at the start of the filename is kept.
            blocks, *filename = re.split(r'[ \t]', rest, maxsplit=1)
            item = {
                'filename': (filename[0] or None) if filename else None,
                'checksum': checksum,
                'blocks': blocks
            }
            raw_output.append(item)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
