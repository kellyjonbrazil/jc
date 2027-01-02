r"""jc - JSON Convert `rpm -qi` command output parser

Works with `rpm -qi [package]` or `rpm -qia`.

The `..._epoch` calculated timestamp fields are naive. (i.e. based on the
local time of the system the parser is run on)

The `..._epoch_utc` calculated timestamp fields are timezone-aware and are
only available if the timezone field is UTC.

Usage (cli):

    $ rpm -qia | jc --rpm-qi

or

    $ jc rpm -qia

Usage (module):

    import jc
    result = jc.parse('rpm_qi', rpm_qi_command_output)

Schema:

    [
      {
        "name":                     string,
        "epoch":                    integer,
        "version":                  string,
        "release":                  string,
        "architecture":             string,
        "install_date":             string,
        "install_date_epoch":       integer,      # [0]
        "install_date_epoch_utc":   integer,      # [1]
        "group":                    string,
        "size":                     integer,
        "license":                  string,
        "signature":                string,
        "source_rpm":               string,
        "build_date":               string,
        "build_epoch":              integer,      # [0]
        "build_epoch_utc":          integer,      # [1]
        "build_host":               string,
        "relocations":              string,
        "depends": [
                                    string
        ],
        "pre_depends": [
                                    string
        ],
        "recommends": [
                                    string
        ],
        "suggests": [
                                    string
        ],
        "conflicts": [
                                    string
        ],
        "breaks": [
                                    string
        ],
        "tag": [
                                    string
        ],
        "replaces": [
                                    string
        ],
        "packager":                 string,
        "vendor":                   string,
        "url":                      string,
        "summary":                  string,
        "description":              string
      }
    ]

    [0] naive timestamp
    [1] Aware timestamp if timezone is UTC

Examples:

    $ rpm -qia | jc --rpm-qi -p
    [
      {
        "name": "make",
        "epoch": 1,
        "version": "3.82",
        "release": "24.el7",
        "architecture": "x86_64",
        "install_date": "Wed 16 Oct 2019 09:21:42 AM PDT",
        "group": "Development/Tools",
        "size": 1160660,
        "license": "GPLv2+",
        "signature": "RSA/SHA256, Thu 22 Aug 2019 02:34:59 PM PDT, Key ...",
        "source_rpm": "make-3.82-24.el7.src.rpm",
        "build_date": "Thu 08 Aug 2019 05:47:25 PM PDT",
        "build_host": "x86-01.bsys.centos.org",
        "relocations": "(not relocatable)",
        "packager": "CentOS BuildSystem <http://bugs.centos.org>",
        "vendor": "CentOS",
        "url": "http://www.gnu.org/software/make/",
        "summary": "A GNU tool which simplifies the build process for ...",
        "description": "A GNU tool for controlling the generation of ex...",
        "build_epoch": 1565311645,
        "build_epoch_utc": null,
        "install_date_epoch": 1571242902,
        "install_date_epoch_utc": null
      },
      {
        "name": "kbd-legacy",
        "version": "1.15.5",
        "release": "15.el7",
        "architecture": "noarch",
        "install_date": "Thu 15 Aug 2019 10:53:08 AM PDT",
        "group": "System Environment/Base",
        "size": 503608,
        "license": "GPLv2+",
        "signature": "RSA/SHA256, Mon 12 Nov 2018 07:17:49 AM PST, Key ...",
        "source_rpm": "kbd-1.15.5-15.el7.src.rpm",
        "build_date": "Tue 30 Oct 2018 03:40:00 PM PDT",
        "build_host": "x86-01.bsys.centos.org",
        "relocations": "(not relocatable)",
        "packager": "CentOS BuildSystem <http://bugs.centos.org>",
        "vendor": "CentOS",
        "url": "http://ftp.altlinux.org/pub/people/legion/kbd",
        "summary": "Legacy data for kbd package",
        "description": "The kbd-legacy package contains original keymap...",
        "build_epoch": 1540939200,
        "build_epoch_utc": null,
        "install_date_epoch": 1565891588,
        "install_date_epoch_utc": null
      },
      ...
    ]

    $ rpm -qia | jc --rpm-qi -p -r
    [
      {
        "name": "make",
        "epoch": "1",
        "version": "3.82",
        "release": "24.el7",
        "architecture": "x86_64",
        "install_date": "Wed 16 Oct 2019 09:21:42 AM PDT",
        "group": "Development/Tools",
        "size": "1160660",
        "license": "GPLv2+",
        "signature": "RSA/SHA256, Thu 22 Aug 2019 02:34:59 PM PDT, Key ...",
        "source_rpm": "make-3.82-24.el7.src.rpm",
        "build_date": "Thu 08 Aug 2019 05:47:25 PM PDT",
        "build_host": "x86-01.bsys.centos.org",
        "relocations": "(not relocatable)",
        "packager": "CentOS BuildSystem <http://bugs.centos.org>",
        "vendor": "CentOS",
        "url": "http://www.gnu.org/software/make/",
        "summary": "A GNU tool which simplifies the build process for...",
        "description": "A GNU tool for controlling the generation of exe..."
      },
      {
        "name": "kbd-legacy",
        "version": "1.15.5",
        "release": "15.el7",
        "architecture": "noarch",
        "install_date": "Thu 15 Aug 2019 10:53:08 AM PDT",
        "group": "System Environment/Base",
        "size": "503608",
        "license": "GPLv2+",
        "signature": "RSA/SHA256, Mon 12 Nov 2018 07:17:49 AM PST, Key ...",
        "source_rpm": "kbd-1.15.5-15.el7.src.rpm",
        "build_date": "Tue 30 Oct 2018 03:40:00 PM PDT",
        "build_host": "x86-01.bsys.centos.org",
        "relocations": "(not relocatable)",
        "packager": "CentOS BuildSystem <http://bugs.centos.org>",
        "vendor": "CentOS",
        "url": "http://ftp.altlinux.org/pub/people/legion/kbd",
        "summary": "Legacy data for kbd package",
        "description": "The kbd-legacy package contains original keymaps..."
      },
      ...
    ]
"""
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.12'
    description = '`rpm -qi` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['rpm -qi', 'rpm -qia', 'rpm -qai']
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
    int_list = {'epoch', 'size', 'installed_size'}
    split_list = {'depends', 'pre_depends', 'recommends', 'suggests', 'conflicts',
                  'breaks', 'tag', 'replaces'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = jc.utils.convert_to_int(entry[key])

            # for apt-cache show output
            if key in split_list:
                val_list = entry[key].split(',')
                val_list = [x.strip() for x in val_list if x]
                entry[key] = val_list

        if 'build_date' in entry:
            timestamp = jc.utils.timestamp(entry['build_date'], format_hint=(3000,))
            entry['build_epoch'] = timestamp.naive
            entry['build_epoch_utc'] = timestamp.utc

        if 'install_date' in entry:
            timestamp = jc.utils.timestamp(entry['install_date'], format_hint=(3000,))
            entry['install_date_epoch'] = timestamp.naive
            entry['install_date_epoch_utc'] = timestamp.utc

    return proc_data



# the characters dpkg and apt accept as the indentation of a continuation line.
# Other Unicode whitespace is part of the value.
_DEB_BLANKS = ' \t\v\f\r'


def _is_indented(line: str) -> bool:
    return line != '' and line[0] in _DEB_BLANKS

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
    entry_obj = {}
    last_key = None
    desc_entry = False
    desc_en_entry = False
    desc_deb_entry = False
    description = []
    description_deb = []

    if jc.utils.has_data(data):

        for line in jc.utils.splitlines(data):
            # only indented lines continue the field of the line before them
            # and a blank line ends it
            if not _is_indented(line):
                last_key = None

            if not line:
                continue

            split_line = line.split(': ', maxsplit=1)

            # new entries start with the exact header line that rpm
            # ('Name        : ', or 'Name         : ' since rpm 6.1) or deb
            # control data ('Package: ') prints.
            # Description text is never a header, except for the rpm one.
            if (split_line[0] in ('Name        ', 'Name         ') or
                    (split_line[0] == 'Package' and not desc_entry)) and len(split_line) == 2:
                if entry_obj:
                    if description:
                        entry_obj['description'] = ' '.join(description)
                    elif description_deb:
                        entry_obj['description'] = ' '.join(description_deb)
                    raw_output.append(entry_obj)
                    entry_obj = {}
                    description = []
                    description_deb = []
                    desc_entry = False
                    desc_en_entry = False
                    desc_deb_entry = False

            if not desc_entry and line.startswith(('Description :', 'Description  :')):
                desc_entry = True
                description = []
                continue

            # for apt-cache show output
            if not desc_entry and line.startswith('Description-en:'):
                desc_en_entry = True
                desc_deb_entry = False
                description = [split_line[1].strip()]
                continue

            if desc_entry:
                description.append(line)
                continue

            if desc_en_entry and line.startswith(' '):
                description.append(line)
                continue

            # the long text after 'Description: ' in a stanza of the dpkg
            # status file or of a Packages file
            if desc_deb_entry and line.startswith(' '):
                description_deb.append(line)
                continue

            # the description ends at the next field
            desc_en_entry = False
            desc_deb_entry = False

            # other indented lines continue the previous field and are not keys.
            # dpkg and apt also take VT, FF and CR as the indentation
            if _is_indented(line):
                if last_key:
                    # kept as a list of lines that is joined once at the end
                    value = entry_obj.setdefault(last_key, [])
                    if isinstance(value, str):
                        value = entry_obj[last_key] = [value]
                    value.append(line.strip(_DEB_BLANKS))
                continue

            if len(split_line) == 2:
                keyname = jc.utils.normalize_key(split_line[0])

                # field names that normalize to the same key (e.g. 'Version'
                # and 'Version_') don't replace the first value
                if keyname not in entry_obj:
                    entry_obj[keyname] = split_line[1].strip()

                    # the indented text after 'Description: ' is kept apart
                    # and joined in the same way as the Description-en text
                    if keyname == 'description':
                        desc_deb_entry = True
                        description_deb = [entry_obj[keyname]]
                    else:
                        last_key = keyname

            # the value of a field can also start on the line after its name
            elif line.endswith(':'):
                keyname = jc.utils.normalize_key(line[:-1])

                if keyname not in entry_obj and keyname != 'description':
                    last_key = keyname

        if entry_obj:
            if description:
                entry_obj['description'] = ' '.join(description)
            elif description_deb:
                entry_obj['description'] = ' '.join(description_deb)
            raw_output.append(entry_obj)

    # join the lines of the fields that were continued on indented lines
    for entry in raw_output:
        for key, value in entry.items():
            if isinstance(value, list):
                entry[key] = ' '.join(filter(None, value))

    return raw_output if raw else _process(raw_output)
