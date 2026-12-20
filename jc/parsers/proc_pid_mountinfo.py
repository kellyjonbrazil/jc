r"""jc - JSON Convert `/proc/<pid>/mountinfo` file parser

Usage (cli):

    $ cat /proc/1/mountinfo | jc --proc

or

    $ jc /proc/1/mountinfo

or

    $ cat /proc/1/mountinfo | jc --proc-pid-mountinfo

Usage (module):

    import jc
    result = jc.parse('proc', proc_pid_mountinfo_file)

or

    import jc
    result = jc.parse('proc_pid_mountinfo', proc_pid_mountinfo_file)

Schema:

    [
      {
        "mount_id":                 integer,
        "parent_id":                integer,
        "maj":                      integer,
        "min":                      integer,
        "root":                     string,
        "mount_point":              string,
        "mount_options": [
                                    string
        ],
        "optional_fields": {                   # [0]
          "<key>":                  integer    # [1]
        },
        "fs_type":                  string,
        "mount_source":             string,
        "super_options": [
                                    string
        ],
        "super_options_fields": {
          "<key>":                  string/integer    # [2]
        },
        "super_options_repeated": {            # [3]
          "<key>": [
                                    string/integer    # [2]
          ]
        }
      }
    ]

    [0] if empty, then private mount
    [1] unbindable will always have a value of 0
    [2] integer conversions are attempted for values that are numbers,
        optionally followed by a size suffix (k, M, G, etc.). Other values
        are left as strings. Use --raw or raw=True for original string
        values.
    [3] only present when a key appears more than once (e.g. overlay
        `lowerdir+`). Lists every value of that key in order.
        `super_options_fields` has the last value.

Examples:

    $ cat /proc/1/mountinfo | jc --proc -p
    [
      {
        "mount_id": 24,
        "parent_id": 30,
        "maj": 0,
        "min": 22,
        "root": "/",
        "mount_point": "/sys",
        "mount_options": [
          "rw",
          "nosuid",
          "nodev",
          "noexec",
          "relatime"
        ],
        "optional_fields": {
          "master": 1,
          "shared": 7
        },
        "fs_type": "sysfs",
        "mount_source": "sysfs",
        "super_options": [
          "rw"
        ]
      },
      {
        "mount_id": 25,
        "parent_id": 30,
        "maj": 0,
        "min": 23,
        "root": "/",
        "mount_point": "/proc",
        "mount_options": [
          "rw",
          "nosuid",
          "nodev",
          "noexec",
          "relatime"
        ],
        "optional_fields": {
          "shared": 14
        },
        "fs_type": "proc",
        "mount_source": "proc",
        "super_options": [
          "rw"
        ]
      },
      ...
    ]

    $ cat /proc/1/mountinfo | jc --proc-pid-mountinfo -p -r
    [
      {
        "mount_id": "24",
        "parent_id": "30",
        "maj": "0",
        "min": "22",
        "root": "/",
        "mount_point": "/sys",
        "mount_options": "rw,nosuid,nodev,noexec,relatime",
        "optional_fields": "master:1 shared:7 ",
        "fs_type": "sysfs",
        "mount_source": "sysfs",
        "super_options": "rw"
      },
      {
        "mount_id": "25",
        "parent_id": "30",
        "maj": "0",
        "min": "23",
        "root": "/",
        "mount_point": "/proc",
        "mount_options": "rw,nosuid,nodev,noexec,relatime",
        "optional_fields": "shared:14 ",
        "fs_type": "proc",
        "mount_source": "proc",
        "super_options": "rw"
      },
      ...
    ]
"""
import re
from typing import List, Dict
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`/proc/<pid>/mountinfo` file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    tags = ['file']
    hidden = True


__version__ = info.version

# matches a run of `\ooo` octal escapes
_OCTAL_RUN = re.compile(r'(?:\\[0-7]{3})+')

# The kernel puts an SELinux label that has a comma in double quotes and
# writes a `"` inside of it as `\042`, e.g. `context="u:object_r:t:s0:c1,c2"`
_QUOTED_LABEL = re.compile(r'(?:fs|def|root)?context="[^"]*"')

# a quoted SELinux label at the start of an option, or a comma
_SUPER_OPTION_TOKEN = re.compile(r'(?:^|(?<=,))' + _QUOTED_LABEL.pattern + '|,')


def _unescape(field: str) -> str:
    r"""Decode the `\ooo` octal escapes the kernel writes for special characters"""
    # can switch to jc.utils.unescape_backslashes() once it is available
    if '\\' not in field:
        return field

    def _decode(match):
        octets = bytes(int(match.group(0)[i + 1:i + 4], 8) & 0xff
                       for i in range(0, len(match.group(0)), 4))
        return octets.decode('utf-8', 'backslashreplace')

    return _OCTAL_RUN.sub(_decode, field)


def _split_super_options(options: str) -> List[str]:
    """
    Split the comma-separated super options. Commas inside the quotes of an
    SELinux label (e.g. `context="...:c12,c34"`) do not split. A quote in
    any other option is not special: the kernel writes it as is.
    """
    result = []
    start = 0

    for match in _SUPER_OPTION_TOKEN.finditer(options):
        if match.group() == ',':
            result.append(options[start:match.start()])
            start = match.end()

    result.append(options[start:])
    return result


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    int_list = {'mount_id', 'parent_id', 'maj', 'min'}

    for entry in proc_data:
        for key in entry:
            if key in int_list:
                entry[key] = int(entry[key])

        if 'mount_options' in entry:
            entry['mount_options'] = [_unescape(x) for x in entry['mount_options'].split(',')]

        if 'optional_fields' in entry:
            optional_fields = {}
            for x in filter(None, entry['optional_fields'].split(' ')):
                if x == 'unbindable':
                    optional_fields['unbindable'] = 0
                    continue
                key, _, val = x.partition(':')
                optional_fields[key] = int(val) if re.match(r'^[0-9]+$', val) else val
            entry['optional_fields'] = optional_fields

        if 'super_options' in entry:
            if entry['super_options']:
                super_options_split = _split_super_options(entry['super_options'])
                s_options = [_unescape(x) for x in super_options_split if '=' not in x]
                s_options_fields = [x for x in super_options_split if '=' in x]

                if s_options:
                    entry['super_options'] = s_options
                else:
                    del entry['super_options']

                if s_options_fields:
                    if not 'super_options_fields' in entry:
                        entry['super_options_fields'] = {}

                    values: Dict = {}
                    for field in s_options_fields:
                        key, val = field.split('=', maxsplit=1)

                        # remove the quotes around an SELinux label
                        if _QUOTED_LABEL.fullmatch(field):
                            val = val[1:-1]

                        key, val = _unescape(key), _unescape(val)
                        if re.match(r'^-?[0-9]+[kKmMgGtTpPeE]?$', val):
                            val = jc.utils.convert_to_int(val)

                        entry['super_options_fields'][key] = val
                        values.setdefault(key, []).append(val)

                    repeated = {k: v for k, v in values.items() if len(v) > 1}
                    if repeated:
                        entry['super_options_repeated'] = repeated

            else:
                del entry['super_options']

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

        # the kernel separates the fields with a single space and escapes
        # space, tab, newline and backslash inside a field. Other whitespace
        # (VT, FF, CR) is written as is, so only a space ends a field.
        line_pattern = re.compile(r'''
            ^(?P<mount_id>\d+)[ ]
            (?P<parent_id>\d+)[ ]
            (?P<maj>\d+):
            (?P<min>\d+)[ ]
            (?P<root>[^ ]+)[ ]
            (?P<mount_point>[^ ]+)[ ]
            (?P<mount_options>[^ ]+)[ ]
            # match each optional field as a whole space-terminated token
            (?P<optional_fields>(?:(?:[^ :]+:[^ ]+|unbindable)[ ])*)-[ ]
            (?P<fs_type>[^ ]+)[ ]
            (?P<mount_source>[^ ]*)[ ]
            (?P<super_options>[^ ]+)?
            ''', re.VERBOSE | re.ASCII
        )

        for line in filter(None, jc.utils.splitlines(data)):

            line_match = line_pattern.search(line)
            if line_match:
                entry = line_match.groupdict()
                for key in ('root', 'mount_point', 'fs_type', 'mount_source'):
                    entry[key] = _unescape(entry[key])
                raw_output.append(entry)

    return raw_output if raw else _process(raw_output)
