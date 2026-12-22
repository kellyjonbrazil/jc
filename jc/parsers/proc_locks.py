r"""jc - JSON Convert `/proc/locks` file parser

Usage (cli):

    $ cat /proc/locks | jc --proc

or

    $ jc /proc/locks

or

    $ cat /proc/locks | jc --proc-locks

Usage (module):

    import jc
    result = jc.parse('proc', proc_locks_file)

or

    import jc
    result = jc.parse('proc_locks', proc_locks_file)

Schema:

    [
      {
        "id":                   integer,
        "blocked":              boolean,    # [0]
        "class":                string,
        "type":                 string,
        "access":               string,
        "pid":                  integer,
        "maj":                  string,     # [1]
        "min":                  string,     # [1]
        "inode":                integer,    # [1]
        "start":                string,
        "end":                  string
      }
    ]

    [0] true if the entry is a request that is waiting for the lock with
        the same id (the kernel marks these lines with `->`)
    [1] null if the kernel does not list a file for the entry (`<none>:0`)

Examples:

    $ cat /proc/locks | jc --proc -p
    [
      {
        "id": 1,
        "blocked": false,
        "class": "POSIX",
        "type": "ADVISORY",
        "access": "WRITE",
        "pid": 877,
        "maj": "00",
        "min": "19",
        "inode": 812,
        "start": "0",
        "end": "EOF"
      },
      {
        "id": 2,
        "blocked": false,
        "class": "FLOCK",
        "type": "ADVISORY",
        "access": "WRITE",
        "pid": 854,
        "maj": "00",
        "min": "19",
        "inode": 805,
        "start": "0",
        "end": "EOF"
      },
      ...
    ]

    $ cat /proc/locks | jc --proc-locks -p -r
    [
      {
        "id": "1",
        "blocked": false,
        "class": "POSIX",
        "type": "ADVISORY",
        "access": "WRITE",
        "pid": "877",
        "maj": "00",
        "min": "19",
        "inode": "812",
        "start": "0",
        "end": "EOF"
      },
      {
        "id": "2",
        "blocked": false,
        "class": "FLOCK",
        "type": "ADVISORY",
        "access": "WRITE",
        "pid": "854",
        "maj": "00",
        "min": "19",
        "inode": "805",
        "start": "0",
        "end": "EOF"
      },
      ...
    ]
"""
from typing import List, Dict
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`/proc/locks` file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    tags = ['file']
    hidden = True


__version__ = info.version


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    int_list = {'id', 'pid', 'inode'}

    for entry in proc_data:
        for key in entry:
            if key in int_list and entry[key] is not None:
                entry[key] = int(entry[key])

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[Dict]:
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

    raw_output: List = []

    if jc.utils.has_data(data):

        for line in filter(None, jc.utils.splitlines(data)):

            fields = line.split()

            # a request that is waiting for a lock has '->' after the id
            blocked = fields[1:2] == ['->']
            if blocked:
                del fields[1]

            id, class_, type_, access, pid, file, start, end = fields

            # a request that is waiting for a lease break has no file
            maj, min, inode = None, None, None
            if file != '<none>:0':
                maj, min, inode = file.split(':')

            raw_output.append(
                {
                    'id': id[:-1],
                    'blocked': blocked,
                    'class': class_,
                    'type': type_,
                    'access': access,
                    'pid': pid,
                    'maj': maj,
                    'min': min,
                    'inode': inode,
                    'start': start,
                    'end': end
                }
            )

    return raw_output if raw else _process(raw_output)
