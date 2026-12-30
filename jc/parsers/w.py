r"""jc - JSON Convert `w` command output parser

> Note: The process list of `w -d` (FreeBSD, macOS) is not supported and
> gives an error.

Usage (cli):

    $ w | jc --w

or

    $ jc w

Usage (module):

    import jc
    result = jc.parse('w', w_command_output)

Schema:

    [
      {
        "user":         string,     # '-' = null
        "tty":          string,     # '-' = null
        "from":         string,     # '-' = null
        "login_at":     string,     # '-' = null
        "idle":         string,     # '-' = null
        "jcpu":         string,
        "pcpu":         string,
        "what":         string      # '-' = null
      }
    ]

Examples:

    $ w | jc --w -p
    [
      {
        "user": "root",
        "tty": "tty1",
        "from": null,
        "login_at": "07:49",
        "idle": "1:15m",
        "jcpu": "0.00s",
        "pcpu": "0.00s",
        "what": "-bash"
      },
      {
        "user": "root",
        "tty": "ttyS0",
        "from": null,
        "login_at": "06:24",
        "idle": "0.00s",
        "jcpu": "0.43s",
        "pcpu": "0.00s",
        "what": "w"
      },
      {
        "user": "root",
        "tty": "pts/0",
        "from": "192.168.71.1",
        "login_at": "06:29",
        "idle": "2:35m",
        "jcpu": "0.00s",
        "pcpu": "0.00s",
        "what": "-bash"
      }
    ]

    $ w | jc --w -p -r
    [
      {
        "user": "kbrazil",
        "tty": "tty1",
        "from": "-",
        "login_at": "07:49",
        "idle": "1:16m",
        "jcpu": "0.00s",
        "pcpu": "0.00s",
        "what": "-bash"
      },
      {
        "user": "kbrazil",
        "tty": "ttyS0",
        "from": "-",
        "login_at": "06:24",
        "idle": "2.00s",
        "jcpu": "0.46s",
        "pcpu": "0.00s",
        "what": "w"
      },
      {
        "user": "kbrazil",
        "tty": "pts/0",
        "from": "192.168.71.1",
        "login_at": "06:29",
        "idle": "2:36m",
        "jcpu": "0.00s",
        "pcpu": "0.00s",
        "what": "-bash"
      }
    ]
"""
import string
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.9'
    description = '`w` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['w']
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
    null_list = {'user', 'tty', 'from', 'login_at', 'idle', 'what'}

    for entry in proc_data:
        for key in entry:
            if key in null_list:
                if entry[key] == '-':
                    entry[key] = None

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

    cleandata = jc.utils.splitlines(data)[1:]
    raw_output = []

    if jc.utils.has_data(data):

        if not cleandata or 'tty' not in cleandata[0].lower().split():
            raise ParseError('Missing the w header line (USER TTY ...)')

        header_text = cleandata[0].lower()
        # fixup for 'from' column that can be blank
        from_col = header_text.find('from')
        # 'tty' is blank for sessions without a terminal (e.g. `ssh host w`)
        tty_col = header_text.find('tty')
        next_col = from_col if from_col != -1 else header_text.find('login@')
        # clean up 'login@' header
        # even though @ in a key is valid json, it can make things difficult
        header_text = header_text.replace('login@', 'login_at')
        headers = [h for h in ' '.join(header_text.strip().split()).split() if h]

        # parse lines
        raw_output = []
        for entry in cleandata[1:]:
            if not entry.strip():
                continue

            # `w -d` prints the processes of each session on lines that
            # start with tabs
            if entry.startswith('\t'):
                raise ParseError('The process list of `w -d` is not supported')

            output_line = {}
            blank_cols = []

            # tty column, always at column 1. It is blank if there is nothing
            # before the next column. Without 'from', procps can start the
            # 'login@' values one character left of their header
            if headers[1:2] == ['tty'] and len(entry) > next_col > tty_col:
                if not entry[tty_col:next_col - 1].strip():
                    blank_cols.append(1)

            # fix from column, always at column 2
            if 'from' in headers and len(entry) > from_col:
                if entry[from_col] in string.whitespace:
                    blank_cols.append(2)

            # normalize data by inserting Null for missing data. A blank column
            # is not split off, so split one time less for each of them
            temp_line = entry.split(maxsplit=len(headers) - 1 - len(blank_cols))
            for col in blank_cols:
                temp_line.insert(col, '-')

            output_line = dict(zip(headers, temp_line))
            raw_output.append(output_line)

        # strip whitespace from beginning and end of all string values
        for row in raw_output:
            for item in row:
                if isinstance(row[item], str):
                    row[item] = row[item].strip()

    if raw:
        return raw_output
    else:
        return _process(raw_output)
