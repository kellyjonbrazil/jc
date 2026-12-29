r"""jc - JSON Convert `hash` command output parser

> Note: Only the table of the bash `hash` builtin without options (`hits`
> and `command` columns) is supported. `hash -l`, `hash -t` and the `hash`
> output of other shells such as dash, zsh and ksh give an error.

Usage (cli):

    $ hash | jc --hash

Usage (module):

    import jc
    result = jc.parse('hash', hash_command_output)

Schema:

    [
      {
        "command":       string,
        "hits":          integer
      }
    ]

Examples:

    $ hash | jc --hash -p
    [
      {
        "hits": 2,
        "command": "/bin/cat"
      },
      {
        "hits": 1,
        "command": "/bin/ls"
      }
    ]
"""
import re
import jc.utils
import jc.parsers.universal
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.7'
    description = '`hash` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    tags = ['command']


__version__ = info.version

_HITS_RE = re.compile(r'[0-9]+')
_UNSUPPORTED = 'Not a bash `hash` table. Only `hash` without options in bash is supported (not `hash -l`, `hash -t` or `hash` in other shells).'


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'hits'}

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

    cleandata = jc.utils.splitlines(data)
    raw_output = []

    if jc.utils.has_data(data):

        header = cleandata[0].lower()

        # the bash header (`hits command`) is translated, but has no path
        if '/' in header:
            raise ParseError(_UNSUPPORTED)

        for line in cleandata[1:]:
            # `hash` prints the hits, one tab and the command. Everything
            # after the tab is the command, including blanks at its start
            # or end.
            hits, tab, command = line.partition('\t')
            hits = hits.strip(' ')

            if tab and hits and ' ' not in hits:
                if not _HITS_RE.fullmatch(hits):
                    raise ParseError(_UNSUPPORTED)

                raw_output.append({'hits': hits, 'command': command})
            else:
                words = line.split()
                if words and not _HITS_RE.fullmatch(words[0]):
                    raise ParseError(_UNSUPPORTED)

                # not tab-delimited: columns separated by blanks
                raw_output.extend(
                    jc.parsers.universal.simple_table_parse([header, line])
                )

    if raw:
        return raw_output
    else:
        return _process(raw_output)
