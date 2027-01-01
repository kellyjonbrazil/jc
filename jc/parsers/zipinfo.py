r"""jc - JSON Convert `zipinfo` command output parser

Options supported:
- `-l` (adds the `compressed_filesize` field to each file)
- `-m` (adds the `percent_compressed` field to each file)
- `-T` (`date` and `time` are reported as printed, e.g. `20211212` and
  `233500`)

Usage (cli):

    $ zipinfo <archive> | jc --zipinfo

or

    $ jc zipinfo

Usage (module):

    import jc
    result = jc.parse('zipinfo', zipinfo_command_output)

Schema:

    [
      {
        "archive":                  string,
        "size":                     integer,
        "size_unit":                string,
        "number_entries":           integer,
        "number_files":             integer/null,
        "bytes_uncompressed":       integer/null,
        "bytes_compressed":         integer/null,
        "percent_compressed":       float/null,
        "files": [
          {
            "flags":                string,
            "zipversion":           string,
            "zipunder":             string,
            "filesize":             integer,
            "type":                 string,
            "compressed_filesize":  integer,  # [0]
            "percent_compressed":   float,    # [1]
            "method":               string,
            "date":                 string,
            "time":                 string,
            "filename":             string
          }
        ]
      }
    ]

    [0] only with the -l option
    [1] only with the -m option

Examples:

    $ zipinfo log4j-core-2.16.0.jar | jc --zipinfo -p

    [
      {
        "archive": "log4j-core-2.16.0.jar",
        "size": 1789565,
        "size_unit": "bytes",
        "number_entries": 1218,
        "number_files": 1218,
        "bytes_uncompressed": 3974141,
        "bytes_compressed": 1515455,
        "percent_compressed": 61.9,
        "files": [
          {
            "flags": "-rw-r--r--",
            "zipversion": "2.0",
            "zipunder": "unx",
            "filesize": 19810,
            "type": "bl",
            "method": "defN",
            "date": "21-Dec-12",
            "time": "23:35",
            "filename": "META-INF/MANIFEST.MF"
          },
    ...
"""
import re
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.6'
    description = '`zipinfo` command parser'
    author = 'Matt J'
    author_email = 'https://github.com/listuser'
    compatible = ['linux', 'darwin']
    magic_commands = ['zipinfo']
    tags = ['command']


__version__ = info.version

_ENTRY_FIELDS = ('flags', 'zipversion', 'zipunder', 'filesize', 'type',
                 'method', 'date', 'time', 'filename')

# columns separated by spaces, one space, then the filename. -l and -m print
# one more column before the method, which can touch the two characters of the
# type (e.g. `b-100%` or `b--99%`). -T prints the date and time as one column
_ENTRY_RE = re.compile(
    r' *(?P<flags>[^ ]+) +(?P<zipversion>[^ ]+) +(?P<zipunder>[^ ]+)'
    r' +(?P<filesize>[^ ]+) +(?P<type>[^ ]{2})'
    r'(?: *(?:(?P<compressed_filesize>\d+)|(?P<percent_compressed>-?\d+)%))?'
    r' +(?P<method>[^ ]+)'
    r' +(?P<date>[^ .]+)(?:\.| +)(?P<time>[^ ]+)'
    r' (?P<filename>.*)$'
)

# summary lines unzip prints after the last archive when it lists several
_FOOTER_RE = re.compile(
    r'\d+ (?:archive(?: was|s were) successfully processed'
    r'|archives? had (?:fatal errors|warnings but no fatal errors)'
    r'|files? had no zipfile directory'
    r'|"zipfile" was a directory|"zipfiles" were directories)\.$'
)

# first line of the messages about a zip file with data before it (e.g. a
# self-extracting archive) or with missing data. They are printed before the
# file list, and the second line is '  (attempting to process anyway)'
_MESSAGE_RE = re.compile(r'(?:warning|error) \[.*\]: ')


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured data to conform to the schema.
    """
    int_list = {'bytes_compressed', 'bytes_uncompressed', 'number_entries',
                'number_files', 'size', 'filesize', 'compressed_filesize'}

    float_list = {'percent_compressed'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

            if key in float_list:
                entry[key] = jc.utils.convert_to_float(entry[key])

            if 'files' in key:
                for item in entry['files']:
                    for key in item:
                        if key in int_list:
                            item[key] = jc.utils.convert_to_int(item[key])

                        if key in float_list:
                            item[key] = jc.utils.convert_to_float(item[key])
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
    archives = []

    if jc.utils.has_data(data):
        datalines = jc.utils.splitlines(data)

        # remove the summary lines of multi-archive output since they are
        # not needed. match the whole unzip summary line so other text that
        # ends with the same words is kept
        while datalines and _FOOTER_RE.match(datalines[-1]):
            datalines.pop(-1)

        # extract each archive into its own list of lines.
        # archives are separated by a blank line
        this_archive = []
        for row in datalines:
            if row == '':
                archives.append(this_archive)
                this_archive = []
                continue

            this_archive.append(row)

        if this_archive:
            archives.append(this_archive)

        # iterate through list of archives and parse
        for archive_item in archives:
            archive_info = {}

            # 1st line
            # Archive:  log4j-core-2.16.0.jar
            line = archive_item.pop(0)
            # remove prefix but don't split on spaces for files/paths with spaces
            archive = line.replace('Archive:  ', '', 1)

            # 2nd line
            # Zip file size: 1789565 bytes, number of entries: 1218
            line = archive_item.pop(0)
            _, _, _, size, size_unit, *_, number_entries = line.split()
            size_unit = size_unit.rstrip(',')

            while len(archive_item) > 1 and _MESSAGE_RE.match(archive_item[0]):
                del archive_item[:2]

            # an archive without entries has this line instead of the file
            # list and the summary line
            if archive_item == ['Empty zipfile.']:
                archive_item = []
                number_files = bytes_uncompressed = bytes_compressed = percent_compressed = None

            else:
                # last line
                # 1218 files, 3974141 bytes uncompressed, 1515455 bytes compressed:  61.9%
                line = archive_item.pop(-1)
                number_files, _, bytes_uncompressed, _, _, bytes_compressed, *_, percent_compressed = line.split()
                percent_compressed = percent_compressed.rstrip("%")

            # zipinfo prints exactly one space between the time and the
            # filename, so the filename keeps any leading or trailing
            # whitespace
            file_list = []
            for row in archive_item:
                entry = _ENTRY_RE.match(row)
                if entry:
                    # the -l and -m columns are None if they are not printed
                    file_list.append({k: v for k, v in entry.groupdict().items()
                                      if v is not None})
                else:
                    file_list.append(dict(zip(_ENTRY_FIELDS, row.split(None, 8))))

            archive_info = {
                'archive': archive,
                'size': size,
                'size_unit': size_unit,
                'number_entries': number_entries,
                'number_files': number_files,
                'bytes_uncompressed': bytes_uncompressed,
                'bytes_compressed': bytes_compressed,
                'percent_compressed': percent_compressed,
                'files': file_list
            }

            raw_output.append(archive_info)

    return raw_output if raw else _process(raw_output)
