r"""jc - JSON Convert `cksum` command output parser

This parser works with the following checksum calculation utilities:
- `sum`
- `cksum`

Usage (cli):

    $ cksum file.txt | jc --cksum

or

    $ jc cksum file.txt

Usage (module):

    import jc
    result = jc.parse('cksum', cksum_command_output)

> Note: `cksum` and `sum` do not escape newline characters in filenames. A
> line that does not start with a checksum and a block count is added to
> the filename of the previous line. A filename with a newline that is
> followed by two numbers cannot be told apart from the next file.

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

# a line that starts a new record: checksum, block count, optional filename
_RECORD_RE = re.compile(r'[ \t]*[0-9]+[ \t]+[0-9]+(?:[ \t]|\Z)')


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

        # `cksum` and `sum` print newlines in filenames as is, so a line
        # that does not start a new record is the rest of the previous
        # filename
        records = []

        for line in jc.utils.splitlines(data):
            if records and not _RECORD_RE.match(line):
                records[-1].append(line)
            elif line:
                records.append([line])

        for record in records:
            fields = re.split(r'[ \t]+', record[0].lstrip(' \t'), maxsplit=1)

            if len(fields) < 2:
                raise ParseError('Unable to parse cksum line: ' + record[0])

            checksum, rest = fields

            # Consume only the delimiter after the blocks field so whitespace
            # at the start of the filename is kept.
            blocks, *filename = re.split(r'[ \t]', rest, maxsplit=1)

            # blank lines after a record are not part of the filename
            name = '\n'.join((filename or ['']) + record[1:]).rstrip('\n')

            item = {
                'filename': name or None,
                'checksum': checksum,
                'blocks': blocks
            }
            raw_output.append(item)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
