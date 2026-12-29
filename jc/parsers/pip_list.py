r"""jc - JSON Convert `pip-list` command output parser

> Note: Only the `columns` and `legacy` formats of `pip list` are supported.
> `--format=freeze` and `--format=json` give an error (the json format is
> already JSON).

Usage (cli):

    $ pip list | jc --pip-list

or

    $ jc pip list

Usage (module):

    import jc
    result = jc.parse('pip_list', pip_list_command_output)

Schema:

    [
      {
        "package":                    string,
        "version":                    string,
        "latest":                     string,
        "type":                       string,
        "build":                      string,
        "location":                   string,
        "installer":                  string,
        "editable_project_location":  string
      }
    ]

Examples:

    $ pip list | jc --pip-list -p
    [
      {
        "package": "ansible",
        "version": "2.8.5"
      },
      {
        "package": "antlr4-python3-runtime",
        "version": "4.7.2"
      },
      {
        "package": "asn1crypto",
        "version": "0.24.0"
      },
      ...
    ]
"""
import re
import jc.utils
import jc.parsers.universal
from jc.exceptions import ParseError


_SEP_LINE_RE = re.compile(r'^\s*-+(?:\s+-+)*\s*$')


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`pip list` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    magic_commands = ['pip list', 'pip3 list']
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
    # no further processing
    return proc_data


def _parse_columns(lines):
    """
    Parse fixed-width `pip list` table output using the dash separator line
    to determine column boundaries. This preserves multi-word column headers
    (such as `Editable project location`), paths containing spaces, and
    empty cells in intermediate columns.
    """
    header_line = lines[0]
    sep_line = lines[1]
    spans = [(m.start(), m.end()) for m in re.finditer(r'-+', sep_line)]
    last_idx = len(spans) - 1

    headers = [
        (header_line[start:] if i == last_idx else header_line[start:end])
        .strip()
        .lower()
        .replace(' ', '_')
        for i, (start, end) in enumerate(spans)
    ]

    output = []
    for row in lines[2:]:
        item = {}
        for i, (start, end) in enumerate(spans):
            val = (row[start:] if i == last_idx else row[start:end]).strip()
            if val:
                item[headers[i]] = val
        if item:
            output.append(item)

    return output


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
    cleandata = list(filter(None, jc.utils.splitlines(data)))

    if jc.utils.has_data(data):

        # detect legacy output type
        if ' (' in cleandata[0]:
            for row in cleandata:
                raw_output.append({'package': row.split(' (')[0],
                                   'version': row.split(' (')[1].rstrip(')')})

        # standard pip list column output with dash separator line
        elif len(cleandata) >= 2 and _SEP_LINE_RE.match(cleandata[1]):
            raw_output = _parse_columns(cleandata)

        # otherwise normal table output without separator line
        else:
            # e.g. `pip list --format=freeze` or `--format=json`
            header_words = cleandata[0].lower().split()
            if not header_words or header_words[0] != 'package':
                raise ParseError('No Package header line found. Only the columns and legacy formats of `pip list` are supported (not --format=freeze or --format=json).')

            cleandata[0] = (
                cleandata[0]
                .lower()
                .replace('editable project location', 'editable_project_location')
            )

            if cleandata:
                raw_output = jc.parsers.universal.simple_table_parse(cleandata)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
