r"""jc - JSON Convert `du` command output parser

Sizes with a unit (e.g. `du -h`) and dates (`du --time`) are supported. If
you would like to use other options that change the output, be sure to use
`jc --raw` (cli) or `raw=True` (module).

The `epoch` calculated timestamp field is naive. (i.e. based on the local
time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is only
available if the timezone field is UTC. (`du --time --time-style=full-iso`)

Usage (cli):

    $ du | jc --du

or

    $ jc du

Usage (module):

    import jc
    result = jc.parse('du', du_command_output)

Schema:

    [
      {
        "size":         integer,
        "size_bytes":   integer,     # [0]
        "date":         string,      # [1]
        "epoch":        integer,     # [1] [2]
        "epoch_utc":    integer,     # [1] [3]
        "name":         string
      }
    ]

    [0] only exists if the sizes are printed with a unit (e.g. `du -h`),
        since `size` is then only the number before it. This is not the
        exact size, since `du` rounds it. M and larger units are read as
        powers of 1024, so the value is too high if `--si` is used.
    [1] only exists if the date is printed (`du --time`)
    [2] naive timestamp. Null if only the day is printed
        (`--time-style=iso`)
    [3] timezone-aware timestamp. Null if the time zone is not printed or
        is not UTC

Examples:

    $ du /usr | jc --du -p
    [
      {
        "size": 104608,
        "name": "/usr/bin"
      },
      {
        "size": 56,
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": 0,
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": 0,
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": 0,
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": 1008,
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      ...
    ]

    $ du /usr | jc --du -p -r
    [
      {
        "size": "104608",
        "name": "/usr/bin"
      },
      {
        "size": "56",
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": "0",
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": "0",
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": "0",
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      {
        "size": "1008",
        "name": "/usr/standalone/firmware/iBridge1_1Customer.bundle/..."
      },
      ...
    ]
"""
import re
from typing import Dict
import jc.utils
import jc.parsers.universal


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.9'
    description = '`du` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'aix', 'freebsd']
    magic_commands = ['du']
    tags = ['command']


__version__ = info.version


# 12K (-h), 4.1k (--si), 3M (-BM), 4MB (-BMB), 1GiB, and 0B (FreeBSD and macOS)
_SIZE_UNIT_RE = re.compile(
    r'(?:\d+(?:[.,]\d)?|\d{1,3}(?:,\d{3})+)(B|[KkMGTPEZYRQ](?:i?B)?)\Z'
)

# 1,2G in locales with a decimal comma. In 1,234K the comma separates thousands.
_DECIMAL_COMMA_RE = re.compile(r'(\d+),(\d\D)')

# the long-iso (default), iso, and full-iso styles of du --time
_DATE_RE = re.compile(
    r'\d{4,}-\d\d-\d\d(?: \d\d:\d\d(?::\d\d\.\d{9} [+-]\d{4})?)?\Z'
)


def _size_to_bytes(size):
    """
    Return the number of bytes for a size of a listing with units. A size
    without a unit is in bytes there. A single letter is a power of 1024,
    except for the lowercase 'k', which only --si prints.
    """
    match = _SIZE_UNIT_RE.match(size)
    return jc.utils.convert_size_to_int(
        size,
        posix_mode=match is not None and match.group(1) != 'k'
    )


def _split_dates(entries):
    """
    Move the dates of `du --time` from the name field to the date field.
    Names can contain tabs, so all of the entries must have a date, except
    for the total of uutils `du -c` and a line of a name with a newline.
    """
    output = []
    has_dates = False

    for i, entry in enumerate(entries):
        date, tab, name = entry.get('name', '').partition('\t')

        if tab and _DATE_RE.match(date):
            output.append({'size': entry['size'], 'date': date, 'name': name})
            has_dates = True
        elif 'name' not in entry or (i == len(entries) - 1 and entry['name'] == 'total'):
            output.append(entry)
        else:
            return entries

    return output if has_dates else entries


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    has_units = any(_SIZE_UNIT_RE.match(entry.get('size', '')) for entry in proc_data)

    for i, entry in enumerate(proc_data):
        output_line: Dict = {}

        for key, val in entry.items():
            if key == 'size':
                if has_units:
                    val = _DECIMAL_COMMA_RE.sub(r'\1.\2', val)
                output_line['size'] = jc.utils.convert_to_int(val)
                if has_units:
                    output_line['size_bytes'] = _size_to_bytes(val)

            elif key == 'date':
                ts = jc.utils.timestamp(val, format_hint=(1500, 7200))
                output_line['date'] = val
                output_line['epoch'] = ts.naive
                output_line['epoch_utc'] = ts.utc

            else:
                output_line[key] = val

        proc_data[i] = output_line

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

    # Clear any blank lines
    # -0/--null: each record ends with NUL instead of a newline
    cleandata = list(filter(None, jc.utils.splitlines(data, split_nul=True)))

    if jc.utils.has_data(data):

        for line in cleandata:
            size, separator, name = line.partition('\t')
            if separator:
                raw_output.append({'size': size.strip(' '), 'name': name})
            else:
                raw_output.extend(jc.parsers.universal.simple_table_parse(
                    ['size name', line]
                ))

    raw_output = _split_dates(raw_output)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
