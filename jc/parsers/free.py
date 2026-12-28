r"""jc - JSON Convert `free` command output parser

> Note: The `-L` option is not supported.

Usage (cli):

    $ free | jc --free

or

    $ jc free

Usage (module):

    import jc
    result = jc.parse('free', free_command_output)

Schema:

    [
      {
        "type":                 string,
        "total":                integer,
        "used":                 integer,
        "free":                 integer,
        "shared":               integer,
        "buff_cache":           integer,
        "available":            integer,
        "total_bytes":          integer,      # [0]
        "used_bytes":           integer,      # [0]
        "free_bytes":           integer,      # [0]
        "shared_bytes":         integer,      # [0]
        "buff_cache_bytes":     integer,      # [0]
        "available_bytes":      integer       # [0]
      }
    ]

    [0] only with `free -h`. The other size fields are converted to KiB
        to match the default `free` output.

Examples:

    $ free | jc --free -p
    [
      {
        "type": "Mem",
        "total": 3861340,
        "used": 220508,
        "free": 3381972,
        "shared": 11800,
        "buff_cache": 258860,
        "available": 3397784
      },
      {
        "type": "Swap",
        "total": 2097148,
        "used": 0,
        "free": 2097148
      }
    ]

    $ free -h | jc --free -p
    [
      {
        "type": "Mem",
        "total": 8074035,
        "used": 1677722,
        "free": 1363149,
        "shared": 8397,
        "buff_cache": 5242880,
        "available": 6396314,
        "total_bytes": 8267812044,
        "used_bytes": 1717986918,
        "free_bytes": 1395864371,
        "shared_bytes": 8598323,
        "buff_cache_bytes": 5368709120,
        "available_bytes": 6549825126
      },
      {
        "type": "Swap",
        "total": 8074035,
        "used": 0,
        "free": 8074035,
        "total_bytes": 8267812044,
        "used_bytes": 0,
        "free_bytes": 8267812044
      }
    ]

    $ free | jc --free -p -r
    [
      {
        "type": "Mem",
        "total": "2017300",
        "used": "213104",
        "free": "1148452",
        "shared": "1176",
        "buff_cache": "655744",
        "available": "1622204"
      },
      {
        "type": "Swap",
        "total": "2097148",
        "used": "0",
        "free": "2097148"
      }
    ]
"""
import jc.utils
import jc.parsers.universal
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.12'
    description = '`free` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['free']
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
    int_list = ('total', 'used', 'free', 'shared', 'buff_cache', 'buffers', 'cache', 'available')

    values = [entry[key] for entry in proc_data for key in int_list if entry.get(key)]

    # `free -h` sizes have a unit (e.g. `7.7Gi` or `0B`). Plain numbers have
    # no unit: they are KiB by default, or the unit chosen with `-b`, `-m`, etc.
    # Older versions print a `-/+ buffers/cache:` row, whose text is not a size.
    human = any(value[0].isdigit() and not value.isdigit() for value in values)

    # procps-ng 3.3.15 and later write binary units as `Gi` and decimal units
    # (`--si`) as `G`. Older versions write binary units as `G`.
    binary = not any(value.endswith('i') for value in values)

    for entry in proc_data:
        size_bytes = {}
        for key in int_list:
            if key not in entry:
                continue

            if human:
                size = jc.utils.convert_size_to_int(entry[key], binary=binary)
                size_bytes[key + '_bytes'] = size
                # KiB, like the default `free` output
                entry[key] = None if size is None else round(size / 1024)
            else:
                entry[key] = jc.utils.convert_to_int(entry[key])

        entry.update(size_bytes)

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

    cleandata = [line for line in jc.utils.splitlines(data) if line.strip()]
    raw_output = []

    if cleandata:
        # `free -s` repeats the table (separated by blank lines). Keep the
        # first header and drop the repeated ones.
        header = cleandata[0].split()

        # `free -L` prints names and values on a single line
        if header[0] == 'SwapUse':
            raise ParseError('The -L option of free is not supported.')

        cleandata = [cleandata[0]] + [line for line in cleandata[1:] if line.split() != header]

        cleandata[0] = cleandata[0].lower()
        cleandata[0] = cleandata[0].replace('buff/cache', 'buff_cache')
        cleandata[0] = 'type ' + cleandata[0]

        raw_output = jc.parsers.universal.simple_table_parse(cleandata)

        for entry in raw_output:
            entry['type'] = entry['type'].rstrip(':')

    return raw_output if raw else _process(raw_output)
