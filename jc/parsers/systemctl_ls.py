r"""jc - JSON Convert `systemctl list-sockets` command output
parser

Usage (cli):

    $ systemctl list-sockets | jc --systemctl-ls

or

    $ jc systemctl list-sockets

Usage (module):

    import jc
    result = jc.parse('systemctl_ls', systemctl_ls_command_output)

Schema:

    [
      {
        "listen":       string,
        "type":         string,     # exists if --show-types is used
        "unit":         string,
        "activates":    string
      }
    ]

Examples:

    $ systemctl list-sockets | jc --systemctl-ls -p
    [
      {
        "listen": "/dev/log",
        "unit": "systemd-journald.socket",
        "activates": "systemd-journald.service"
      },
      {
        "listen": "/run/dbus/system_bus_socket",
        "unit": "dbus.socket",
        "activates": "dbus.service"
      },
      {
        "listen": "/run/dmeventd-client",
        "unit": "dm-event.socket",
        "activates": "dm-event.service"
      },
      ...
    ]
"""
import re
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.8'
    description = '`systemctl list-sockets` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['systemctl list-sockets']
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
    # nothing more to process
    return proc_data


def _rsplit(line, maxsplit):
    """
    Like `str.rsplit(maxsplit=maxsplit)`, but only spaces separate the fields.
    Any other whitespace character is part of the value it appears in.
    """
    fields = []
    line = line.rstrip(' ')

    while line and len(fields) < maxsplit:
        line, _, field = line.rpartition(' ')
        fields.insert(0, field)
        line = line.rstrip(' ')

    if line:
        fields.insert(0, line)

    return fields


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

    # Clear any blank lines
    linedata = list(filter(None, jc.utils.splitlines(data)))
    raw_output = []

    if jc.utils.has_data(data):

        header_text = linedata[0].lower()
        header_list = header_text.split()

        raw_output = []

        # `--show-types` adds a TYPE column before UNIT
        maxsplit = 3 if 'type' in header_list else 2

        for entry in linedata[1:]:
            # the footer is a line of its own. A LISTEN path can contain
            # spaces, so the same text inside a row does not end the list.
            if re.match(r'\d+ sockets? listed\.\s*$', entry):
                break

            else:
                entry_list = _rsplit(entry, maxsplit)
                output_line = dict(zip(header_list, entry_list))
                raw_output.append(output_line)

    if raw:
        return raw_output
    else:
        return _process(raw_output)
