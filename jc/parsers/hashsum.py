r"""jc - JSON Convert `hash sum` command output parser

This parser works with the following hash calculation utilities:
- `md5`
- `md5sum`
- `shasum`
- `sha1sum`
- `sha224sum`
- `sha256sum`
- `sha384sum`
- `sha512sum`
- `openssl dgst`

Usage (cli):

    $ md5sum file.txt | jc --hashsum

or

    $ jc md5sum file.txt

Usage (module):

    import jc
    result = jc.parse('hashsum', md5sum_command_output)

Schema:

    [
      {
        "filename":     string,
        "mode":         string,
        "hash":         string,
      }
    ]

Examples:

    $ md5sum * | jc --hashsum -p
    [
      {
        "filename": "devtoolset-3-gcc-4.9.2-6.el7.x86_64.rpm",
        "mode": "text",
        "hash": "65fc958c1add637ec23c4b137aecf3d3"
      },
      {
        "filename": "digout",
        "mode": "text",
        "hash": "5b9312ee5aff080927753c63a347707d"
      },
      {
        "filename": "dmidecode.out",
        "mode": "text",
        "hash": "716fd11c2ac00db109281f7110b8fb9d"
      },
      {
        "filename": "file with spaces in the name",
        "mode": "text",
        "hash": "d41d8cd98f00b204e9800998ecf8427e"
      },
      {
        "filename": "id-centos.out",
        "mode": "text",
        "hash": "4295be239a14ad77ef3253103de976d2"
      },
      {
        "filename": "ifcfg.json",
        "mode": "text",
        "hash": "01fda0d9ba9a75618b072e64ff512b43"
      },
      ...
    ]
"""
import re
import jc.utils

# re.DOTALL: with -z/--zero a file name can contain a newline
_BSD_LINE_RE = re.compile(r'(?![0-9a-fA-F]+ )([\w/-]+) \((.*)\) = ([0-9a-fA-F]+)[ \t]*\Z', re.DOTALL)

# `openssl dgst` prints `SHA2-256(file name)= hash`. OpenSSL 1.1 has no
# algorithm for standard input: `(stdin)= hash`
_OPENSSL_LINE_RE = re.compile(r'([\w/-]*)\((.*)\)= ([0-9a-fA-F]+)\Z', re.DOTALL)

_PLAIN_LINE_RE = re.compile(r'([0-9a-f]+) (.+)\Z', re.DOTALL)
_MODE_LINE_RE = re.compile(r'([0-9a-f]+) (.)(.*)\Z', re.DOTALL)

# mode characters of md5sum, sha*sum and Perl shasum
_MODE_CHARS = ' *U^?'

# GNU coreutils and Perl shasum start the line with a backslash when the file
# name contains a backslash, newline or carriage return and escape them
_FILENAME_ESCAPES = {'\\': '\\', 'n': '\n', 'r': '\r'}


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.7'
    description = 'hashsum command parser (`md5sum`, `shasum`, etc.)'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Parses MD5 and SHA hash program output'
    compatible = ['linux', 'darwin', 'cygwin', 'aix', 'freebsd']
    magic_commands = ['md5sum', 'md5', 'shasum', 'sha1sum', 'sha224sum',
                      'sha256sum', 'sha384sum', 'sha512sum']
    tags = ['command']


__version__ = info.version

_mode_friendly_names = {
    " ": "text",
    "*": "binary",
    # Perl shasum -- specific
    "U": "universal",
    "^": "bits",
    # BSD-style format only supports binary mode
    None: "binary"
}

def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """

    for entry in proc_data:
        entry['mode'] = _mode_friendly_names.get(entry['mode'],entry['mode'])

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
        if data.endswith('\0'):
            lines = list(filter(None, data.split('\0')))
        else:
            lines = list(filter(None, jc.utils.splitlines(data)))

        # `md5 -r` prints 'hash name' without a mode character. If a line of
        # the listing has no mode character, none of them has one.
        no_modes = False
        for line in lines:
            body = line[1:] if line.startswith('\\') else line
            if _BSD_LINE_RE.match(body) or _OPENSSL_LINE_RE.match(body) or body.startswith('MD5 ('):
                continue

            plain = _PLAIN_LINE_RE.match(body)
            if plain and plain.group(2)[0] not in _MODE_CHARS:
                no_modes = True
                break

        for line in lines:
            original_line = line
            escaped = line.startswith('\\')
            if escaped:
                line = line[1:]

            # BSD style output: `MD5 (file name) = hash`. The file name is
            # everything between the first ` (` and the last `) = `
            bsd = _BSD_LINE_RE.match(line) or _OPENSSL_LINE_RE.match(line)
            if bsd:
                file_name, file_hash = bsd.group(2), bsd.group(3)
                # filler, BSD style output does not show a mode
                file_mode = None
            # check for legacy md5 command output
            elif line.startswith('MD5 ('):
                file_hash = line.split('=', maxsplit=1)[1].strip()
                file_name = line.split('=', maxsplit=1)[0].strip()
                file_name = file_name[5:]
                file_name = file_name[:-1]
                # filler, legacy md5 always uses binary mode
                file_mode = None
            # standard md5sum and shasum command output
            elif no_modes:
                m = _PLAIN_LINE_RE.match(line)
                if not m:
                    raise ValueError(f'Invalid line format: "{original_line}"')
                file_hash, file_name = m.groups()
                file_mode = None
            else:
                m = _MODE_LINE_RE.match(line)
                if not m:
                    raise ValueError(f'Invalid line format: "{original_line}"')
                file_hash, file_mode, file_name = m.groups()

            if escaped:
                file_name = jc.utils.unescape_backslashes(file_name, '', _FILENAME_ESCAPES)

            item = {
                'filename': file_name,
                'mode': file_mode,
                'hash': file_hash
            }
            raw_output.append(item)

    return raw_output if raw else _process(raw_output)
