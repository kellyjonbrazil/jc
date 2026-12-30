r"""jc - JSON Convert `find` command output parser

This parser returns a list of objects by default and a list of strings if
the `--raw` option is used.

The long format of `find -ls` is supported. The escapes that GNU `find` prints
in it (e.g. `a\ b`) are decoded.

> Note: Output lines that start with `find: ` are treated as error
> messages, so a path that starts with `find: ` is reported as an error.
> Use `./` paths (e.g. `find ./dir`) to avoid this.

Usage (cli):

    $ find | jc --find

Usage (module):

    import jc
    result = jc.parse('find', find_command_output)

Schema:

    [
      {
        "path":           string,
        "node":           string,
        "error":          string,
        "link_to":        string,       # [0]
        "inode":          integer,      # [1]
        "blocks":         integer,      # [1]
        "flags":          string,       # [1]
        "links":          integer,      # [1]
        "owner":          string,       # [1]
        "group":          string,       # [1]
        "size":           integer,      # [1]
        "major_number":   integer,      # [2]
        "minor_number":   integer,      # [2]
        "date":           string        # [1]
      }
    ]

    [0] only exists for symbolic links if -ls is used
    [1] only exists if -ls is used
    [2] only exists for block (b) and character (c) device entries if -ls is
        used, in place of size

Examples:

    $ find | jc --find -p
    [
        {
          "path": "./directory"
          "node": "filename"
        },
        {
          "path": "./anotherdirectory"
          "node": "anotherfile"
        },
        {
          "path":   null
          "node":   null
          "error":  "find: './inaccessible': Permission denied"
        }
        ...
    ]

    $ find . -ls | jc --find -p
    [
      {
        "path": "./docs",
        "node": "read me.txt",
        "inode": 2605316,
        "blocks": 4,
        "flags": "-rw-r--r--",
        "links": 1,
        "owner": "root",
        "group": "root",
        "size": 120,
        "date": "Dec 30 19:55"
      },
      ...
    ]

    $ find | jc --find -p -r
    [
      "./templates/readme_template",
      "./templates/manpage_template",
      "./.github/workflows/pythonapp.yml",
      ...
    ]
"""
import re
import jc.utils

# an entry of `find -ls`. A group name can contain spaces
_LS_RE = re.compile(
    r' *(?P<inode>[0-9]+) +(?P<blocks>[0-9]+) (?P<flags>[-dclpsbDCMnP?][-r][-w][-xsS][-r][-w][-xsS][-r][-w][-xtT][@+.]?)'
    r' +(?P<links>[0-9]+) (?P<owner>[^ ]+) +(?P<group>[^ ].{0,255}?)'
    r' +(?:(?P<major_number>[0-9]+), +(?P<minor_number>[0-9]+)|(?P<device>0x[0-9a-f]+)|(?P<size>[0-9]+))'
    # BSD and macOS print the day first in some locales
    r' (?P<date>(?:[A-Z][a-z]{2} [ 0-9][0-9]|[ 0-9][0-9] [A-Z][a-z]{2}) (?:[0-9]{2}:[0-9]{2}| [0-9]{4,})) (?P<name>.+)',
    re.DOTALL
)

# GNU find escapes the special characters in the names that -ls prints
_LS_ESCAPES = {'\\': '\\', ' ': ' ', '"': '"', 'b': '\b', 'f': '\f', 'n': '\n', 'r': '\r', 't': '\t'}
_UNESCAPED_SPACE_RE = re.compile(r'(?:[^\\ ]|\\.)* ', re.DOTALL)


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`find` command parser'
    author = 'Solomon Leang'
    author_email = 'solomonleang@gmail.com'
    compatible = ['linux']
    tags = ['command']


__version__ = info.version


def _parse_ls(lines):
    """
    Return the entries of `find -ls`, or None if the first line that is not an
    error message is not such an entry. The value of an error message is None.
    """
    entries = []
    is_ls = False

    for line in lines:
        if line.startswith('find: '):
            entries.append((line, None))
            continue

        match = _LS_RE.fullmatch(line)

        if match:
            is_ls = True
            entries.append((line, match.groupdict()))
        elif not is_ls:
            return None
        elif entries[-1][1]:
            # only GNU find escapes a newline in a name
            entries[-1][1]['name'] += '\n' + line

    return entries if is_ls else None


def _split_link(name, escaped):
    """
    Split the name of a symbolic link from its target. A name that contains
    ` -> ` is ambiguous if spaces are not escaped, so split at the first one.
    """
    if escaped:
        match = _UNESCAPED_SPACE_RE.match(name)
        if match and name.startswith('-> ', match.end()):
            return name[:match.end() - 1], name[match.end() + 3:]
        return name, None

    name, _, target = name.partition(' -> ')
    return name, target or None


def _is_escaped(entries):
    """
    Return True if the names have the escapes of GNU find, which never prints
    a space in a name without a backslash.
    """
    for _, entry in entries:
        if entry:
            is_link = entry['flags'].startswith('l')
            for name in _split_link(entry['name'], True) if is_link else (entry['name'],):
                if name and (_UNESCAPED_SPACE_RE.match(name) or '\n' in name):
                    return False

    return True


def _process_ls(entries):
    """
    Final processing of the entries of `find -ls` to conform to the schema.
    """
    int_list = {'inode', 'blocks', 'links', 'size', 'major_number', 'minor_number'}
    processed = []
    escaped = _is_escaped(entries)

    for line, entry in entries:
        if not entry:
            processed.extend(_process([line]))
            continue

        names = [entry.pop('name'), None]
        if entry['flags'].startswith('l'):
            names = list(_split_link(names[0], escaped))

        if escaped:
            names = [name and jc.utils.unescape_backslashes(name, escapes=_LS_ESCAPES) for name in names]

        path, _, node = names[0].rpartition('/')
        proc_line = {
            'path': path or None,
            'node': node or None
        }

        if names[1]:
            proc_line['link_to'] = names[1]

        # macOS prints a device number as one hex value, and as `0` if it is zero
        device = entry.pop('device')
        if entry['flags'][0] in 'bc' and (device or entry['size']):
            number = int(device or entry['size'], 16)
            entry['size'] = None
            entry['major_number'] = str(number >> 24)
            entry['minor_number'] = str(number & 0xffffff)

        # a single-digit day is padded with a space
        entry['date'] = ' '.join(entry['date'].split())

        for key, value in entry.items():
            if value is not None:
                proc_line[key] = jc.utils.convert_to_int(value) if key in int_list else value

        processed.append(proc_line)

    return processed


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data: (List of Strings) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    processed = []

    for index in proc_data:
        path, node, error = "", "", ""

        if index == ".":
            node = "."
        elif index.startswith('find: '):
            error = index
        else:
            path, _, node = index.rpartition('/')

        proc_line = {
            'path': path if path else None,
            'node': node if node else None
        }

        if error:
            proc_line.update(
                {'error': error}
            )

        processed.append(proc_line)

    return processed


def parse(data, raw=False, quiet=False):
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of raw strings or
        List of Dictionaries of processed structured data
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output = []

    if jc.utils.has_data(data):
        # With -print0, newlines are part of the path.
        raw_output = jc.utils.splitlines(data, split_nul=True)

    if raw:
        return raw_output

    entries = _parse_ls(raw_output)
    return _process_ls(entries) if entries else _process(raw_output)
