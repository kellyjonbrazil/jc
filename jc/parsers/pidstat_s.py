r"""jc - JSON Convert `pidstat -h -H` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

Must use the `-h -H` options in `pidstat` (only `-h` on older versions of
`sysstat` that don't have `-H`). All other `pidstat` options are supported
in combination with these options.

> Note: Process names and command lines with newlines are not supported.

Usage (cli):

    $ pidstat -h -H | jc --pidstat-s

> Note: When piping `jc` converted `pidstat` output to other processes it
> may appear the output is hanging due to the OS pipe buffers. This is
> because `pidstat` output is too small to quickly fill up the buffer. Use
> the `-u` option to unbuffer the `jc` output if you would like immediate
> output. See the [readme](https://github.com/kellyjonbrazil/jc/tree/master#unbuffering-output)
> for more information.

Usage (module):

    import jc

    result = jc.parse('pidstat_s', pidstat_command_output.split('\n'))
    for item in result:
        # do something

Schema:

    {
      "time":                  integer,
      "uid":                   integer,
      "pid":                   integer,
      "tgid":                  integer,    # null on thread rows of -t
      "tid":                   integer,    # null on process rows of -t
      "percent_usr":           float,
      "percent_system":        float,
      "percent_guest":         float,
      "percent_wait":          float,
      "percent_cpu":           float,
      "cpu":                   integer,
      "minflt_s":              float,
      "majflt_s":              float,
      "vsz":                   integer,
      "rss":                   integer,
      "percent_mem":           float,
      "stksize":               integer,
      "stkref":                integer,
      "kb_rd_s":               float,
      "kb_wr_s":               float,
      "kb_ccwr_s":             float,
      "iodelay":               integer,
      "cswch_s":               float,
      "nvcswch_s":             float,
      "usr_ms":                integer,
      "system_ms":             integer,
      "guest_ms":              integer,
      "threads":               integer,
      "fd_nr":                 integer,
      "prio":                  integer,
      "policy":                string,
      "command":               string,
      "<size field>_bytes":    integer,     # [0]

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":             boolean,     # false if error parsing
        "error":               string,      # exists if "success" is false
        "line":                string       # exists if "success" is false
      }
    }

    [0] only if the size is printed with a unit (`pidstat --human`). The
        size fields are vsz, rss, stksize, stkref, kb_rd_s, kb_wr_s, and
        kb_ccwr_s. The field itself is then converted to kB (1024 bytes)

Examples:

    $ pidstat -hHl | jc --pidstat-s
    {"time":1646859134,"uid":0,"pid":1,"percent_usr":0.0,"percent_syste...}
    {"time":1646859134,"uid":0,"pid":6,"percent_usr":0.0,"percent_syste...}
    {"time":1646859134,"uid":0,"pid":9,"percent_usr":0.0,"percent_syste...}
    ...

    $ pidstat -hHl | jc --pidstat-s -r
    {"time":"1646859134","uid":"0","pid":"1","percent_usr":"0.00","perc...}
    {"time":"1646859134","uid":"0","pid":"6","percent_usr":"0.00","perc...}
    {"time":"1646859134","uid":"0","pid":"9","percent_usr":"0.00","perc...}
    ...
"""
from typing import List, Dict, Iterable, Union
import jc.utils
from jc.streaming import (
    add_jc_meta, streaming_input_type_check, streaming_line_input_type_check, raise_or_yield
)
from jc.exceptions import ParseError
from jc.parsers.pidstat import _process as _process_list


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.5'
    description = '`pidstat -h -H` command streaming parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    tags = ['command']
    streaming = True


__version__ = info.version


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    return _process_list([proc_data])[0]


# id columns: one of these is in every pidstat header
_ID_COLUMNS = {'PID', 'UID', 'TGID', 'TID', 'USER'}


def _is_header(line: str) -> bool:
    """
    True for a pidstat -h header line such as
    '#      Time   UID       PID    %usr ... Command'. Other lines that start
    with '#' (e.g. part of a command name) are not headers.
    """
    if not line.startswith('#'):
        return False

    words = line[1:].split()
    return (
        len(words) > 2
        and words[0] == 'Time'
        and words[-1] == 'Command'
        and any(w in _ID_COLUMNS for w in words)
    )


def normalize_header(header: str) -> str:
    return header.replace('#', ' ')\
                 .replace('-', '_')\
                 .replace('/', '_')\
                 .replace('%', 'percent_')\
                 .lower()


def _parse_row(header_list: List[str], line: str) -> Dict:
    """
    Same result as `simple_table_parse([header, line])[0]` for a header that
    has already been split into `header_list`.
    """
    return dict(zip(header_list, line.strip().split(None, len(header_list) - 1)))


def _check_row(header_list: List[str], line: str, first_row: str = '') -> None:
    """
    The last column (Command) takes the rest of the line, so a row can have
    more fields than the header, and may have no Command at all, but it
    cannot have fewer fields than that. The Time column of `pidstat -h` is
    always an epoch integer.

    `first_row` is the first row under the header, which is always a real
    row. A later line with a shorter Time is not a row: it is the rest of a
    process name that has a line break in it. At most 14 bytes of a name can
    follow the line break, too few for a row with a 10-digit epoch Time.
    """
    fields = line.split()
    if len(fields) < len(header_list) - 1 or not fields[0].isdecimal():
        raise ParseError('Not pidstat data')

    if first_row and len(fields[0]) < len(first_row.split()[0]):
        raise ParseError('Not pidstat data')


@add_jc_meta
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> Union[Iterable[Dict], tuple]:
    """
    Main text parsing generator function. Returns an iterable object.

    Parameters:

        data:              (iterable)  line-based text data to parse
                                       (e.g. sys.stdin or str.split('\\n'))

        raw:               (boolean)   unprocessed output if True
        quiet:             (boolean)   suppress warning messages if True
        ignore_exceptions: (boolean)   ignore parsing exceptions if True

    Returns:

        Iterable of Dictionaries
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    streaming_input_type_check(data)

    table_list: List = []
    header: str = ''
    header_list: List[str] = []
    first_row: str = ''

    for line in data:
        try:
            streaming_line_input_type_check(line)
            output_line: Dict = {}

            if not line.strip():
                # skip blank lines
                continue

            if _is_header(line):
                if len(table_list) > 1:
                    output_line = _parse_row(table_list[0].split(), table_list[1])
                    yield output_line if raw else _process(output_line)
                    header = ''

                header = normalize_header(line)
                header_list = header.split()
                table_list = [header]
                first_row = ''
                continue

            # a data row never starts with '#'
            if header and not line.startswith('#'):
                _check_row(header_list, line, first_row)
                first_row = first_row or line
                table_list.append(line)
                output_line = _parse_row(header_list, table_list[1])
                yield output_line if raw else _process(output_line)
                table_list = [header]
                continue

        except Exception as e:
            yield raise_or_yield(ignore_exceptions, e, line)

    try:
        if len(table_list) > 1:
            output_line = _parse_row(table_list[0].split(), table_list[1])
            yield output_line if raw else _process(output_line)

    except Exception as e:
        yield raise_or_yield(ignore_exceptions, e, str(table_list))
