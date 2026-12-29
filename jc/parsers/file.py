r"""jc - JSON Convert `file` command output parser

> Note: `file` output does not mark where the file name ends, so each
> line is split at the last `: `. Common descriptions that contain `: `
> (e.g. of gzip, JPEG, MP3, and older Office files) are found by their first
> words instead. Any other description that contains `: `, for example a
> symbolic link whose target contains it, puts part of the description in
> `filename`.
>
> The `(for architecture ...)` lines that macOS prints after a universal
> binary are skipped.

Usage (cli):

    $ file * | jc --file

or

    $ jc file *

Usage (module):

    import jc
    result = jc.parse('file', file_command_output)

Schema:

    [
      {
        "filename":   string,
        "type":       string
      }
    ]

Examples:

    $ file * | jc --file -p
    [
      {
        "filename": "Applications",
        "type": "directory"
      },
      {
        "filename": "another file with spaces",
        "type": "empty"
      },
      {
        "filename": "argstest.py",
        "type": "Python script text executable, ASCII text"
      },
      {
        "filename": "blkid-p.out",
        "type": "ASCII text"
      },
      {
        "filename": "blkid-pi.out",
        "type": "ASCII text, with very long lines"
      },
      {
        "filename": "cd_catalog.xml",
        "type": "XML 1.0 document text, ASCII text, with CRLF line ..."
      },
      {
        "filename": "centosserial.sh",
        "type": "Bourne-Again shell script text executable, UTF-8 ..."
      },
      ...
    ]
"""
import re
import jc.utils
import jc.parsers.universal
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.9'
    description = '`file` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'aix', 'freebsd', 'darwin']
    magic_commands = ['file']
    tags = ['command']


__version__ = info.version


# optional permission prefix printed by file(1), e.g. 'setuid ', 'setuid, setgid, sticky '
_MODE_PREFIX = r'(?:(?:setuid|setgid|sticky)(?:,[ ](?:setgid|sticky))*[ ])?'

# /bin/ls: Mach-O universal binary with 2 architectures: [x86_64:Mach-O ...
_UNIVERSAL_BINARY = re.compile(
    r'(.*): +(' + _MODE_PREFIX + r'Mach-O universal binary with ([0-9]+) architectures?: .*)',
    re.DOTALL
)

# other descriptions that can contain ': ', e.g.
# a.tar.gz: gzip compressed data, was "a.tar", last modified: Tue Nov 14 ...
_COLON_DESCRIPTION = re.compile(
    r'''
        (.*?):[ ]+
        (''' + _MODE_PREFIX + r'''(?:
            (?:
                Audio[ ]file[ ]with[ ]ID3[ ]version |
                Byte-compiled[ ]Python[ ]module |
                Composite[ ]Document[ ]File[ ]V2[ ]Document |
                DOS/MBR[ ]boot[ ]sector |
                ELF[ ](?:32|64)-bit[ ][LM]SB[ ]core[ ]file |
                GNU[ ]message[ ]catalog |
                JPEG[ ]image[ ]data |
                LUKS[ ]encrypted[ ]file |
                OpenEXR[ ]image[ ]data |
                RIFF[ ]\(little-endian\)[ ]data,[ ]Web/?P[ ]image |
                Squashfs[ ]filesystem |
                TIFF[ ]image[ ]data |
                Zstandard[ ]compressed[ ]data |
                gzip[ ]compressed[ ]data
            )\b |
            cannot[ ]open(?::[ ]|[ ][`'])
        ).*)
    ''', re.DOTALL | re.VERBOSE
)


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    # No further processing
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

    unparsed_lines = False
    arch_lines = 0

    if jc.utils.has_data(data):

        lines = filter(None, jc.utils.splitlines(data))

        # file -00: name NUL description NUL for each file, with no line ends
        if data.endswith('\0'):
            nul_items = data[:-1].split('\0')
            if len(nul_items) % 2 == 0:
                lines = []
                for filename, filetype in zip(nul_items[::2], nul_items[1::2]):
                    raw_output.append(
                        {
                            'filename': filename,
                            'type': filetype.strip()
                        }
                    )

        for line in lines:

            # /bin/ls (for architecture x86_64):<TAB>Mach-O 64-bit executable x86_64
            if arch_lines and line.startswith(f'{filename} (for architecture '):
                arch_lines -= 1
                continue

            arch_lines = 0

            universal_binary = _UNIVERSAL_BINARY.fullmatch(line)
            colon_description = _COLON_DESCRIPTION.fullmatch(line)

            if universal_binary:
                arch_lines = int(universal_binary.group(3))

            # file -0: the file name ends with a NUL, then ':' and the description
            if '\0' in line:
                nul_filename, _, nul_filetype = line.partition('\0')
                if nul_filetype.startswith(':'):
                    nul_filetype = nul_filetype[1:]
                linedata = [nul_filename, nul_filetype]

            # the description of a universal binary contains ': '
            elif universal_binary:
                linedata = universal_binary.group(1, 2)

            elif colon_description:
                linedata = colon_description.groups()

            # use rsplit to correctly grab filenames containing ': ' delimiter text
            else:
                linedata = line.rsplit(': ', maxsplit=1)

            try:
                filename = linedata[0]
                filetype = linedata[1].strip()

                raw_output.append(
                    {
                        'filename': filename,
                        'type': filetype
                    }
                )
            except IndexError:
                unparsed_lines = True

        if unparsed_lines:
            if not raw_output:
                raise ParseError('No file names found. The -b option of `file` is not supported.')

            if not quiet:
                jc.utils.warning_message(['Filenames with newline characters detected. Some filenames may be truncated.'])

    if raw:
        return raw_output
    else:
        return _process(raw_output)
