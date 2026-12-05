r"""jc - JSON Convert `apachectl -S` command output parser

Parses the virtual host summary and run configuration printed by
`apachectl -S`, which is a synonym for
`apachectl -t -D DUMP_VHOSTS -D DUMP_RUN_CFG`. This parser works with the
following commands:

- `apachectl -S`
- `apache2ctl -S` (Debian and Ubuntu)
- `apache2 -S` (Debian and Ubuntu)
- `httpd -S` (RHEL and Fedora)

The whole output becomes one object. `virtual_hosts` holds one entry per
virtual host, the server named by the `default server` line is marked, and
the `alias` and `wild alias` lines are collected on the entry they follow.
An IPv6 address is returned without the brackets the command prints. The run
configuration after the vhost list becomes top-level fields. Only the `-S`
output is parsed; a virtual host line whose shape doesn't match any of the
forms the command prints is skipped instead of failing the parse.

Usage (cli):

    $ apachectl -S | jc --apachectl

or

    $ jc apachectl -S

Usage (module):

    import jc
    result = jc.parse('apachectl', apachectl_command_output)

Schema:

    {
      "server_root":                     string,
      "main_document_root":              string,
      "main_error_log":                  string,
      "scoreboard_file":                 string,     # [0]
      "mutexes": [
        {
          "name":                        string,
          "using_defaults":              boolean,
          "none":                        boolean,
          "directory":                   string,     # [1]
          "mechanism":                   string,     # [1]
          "omit_pid":                    boolean
        }
      ],
      "pid_file":                        string,
      "defines": [
                                         string
      ],
      "user": {
        "name":                          string,
        "id":                            integer,
        "not_used":                      boolean
      },
      "group": {
        "name":                          string,
        "id":                            integer,
        "not_used":                      boolean
      },
      "chroot_dir":                      string,     # [0]
      "virtual_hosts": [
        {
          "address":                     string,     # [2]
          "port":                        string,     # [2]
          "port_num":                    integer,    # [3]
          "name":                        string,
          "default":                     boolean,
          "aliases": [
                                         string
          ],
          "wild_aliases": [
                                         string
          ],
          "path":                        string,
          "line":                        integer
        }
      ]
    }

    [0] omitted if not printed
    [1] null unless configured
    [2] '*' for a wildcard
    [3] omitted when port is '*'

Examples:

    $ apachectl -S | jc --apachectl -p
    {
      "server_root": "/etc/apache2",
      "main_document_root": "/var/www/html",
      "main_error_log": "/var/log/apache2/error.log",
      "mutexes": [
        {
          "name": "fcgid-proctbl",
          "using_defaults": true,
          "none": false,
          "directory": null,
          "mechanism": null,
          "omit_pid": false
        },
        ...
      ],
      "pid_file": "/var/run/apache2/apache2.pid",
      "defines": [
        "DUMP_VHOSTS",
        "DUMP_RUN_CFG"
      ],
      "user": {
        "name": "www-data",
        "id": 33,
        "not_used": false
      },
      "group": {
        "name": "www-data",
        "id": 33,
        "not_used": false
      },
      "virtual_hosts": [
        {
          "address": "127.0.0.1",
          "port": "80",
          "port_num": 80,
          "name": "localhost",
          "default": false,
          "aliases": [],
          "wild_aliases": [],
          "path": "/etc/apache2/sites-enabled/localhost.conf",
          "line": 4
        },
        ...
      ]
    }
"""
import re
from typing import Dict, List, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`apachectl -S` command parser'
    author = 'Tung Lam'
    author_email = '53996158+tunglambk@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['command']
    magic_commands = ['apachectl -S', 'apache2ctl -S', 'apache2 -S', 'httpd -S']


__version__ = info.version


_vhost_marker = re.compile(r'^VirtualHost configuration:\s*$')

_vhost_header = re.compile(
    r'^(?P<address>\S+)\s+'
    r'(?:is a NameVirtualHost|(?P<name>[^ \t]+)[ \t]+\((?P<path>.+):(?P<line>\d+)\))\s*$'
)

_default_server = re.compile(
    r'^\s*default server\s+(?P<name>[^ \t]+)[ \t]+\((?P<path>.+):(?P<line>\d+)\)\s*$'
)

_name_vhost = re.compile(
    r'^\s*port\s+(?P<port>\S+)\s+namevhost\s+(?P<name>[^ \t]+)[ \t]+'
    r'\((?P<path>.+):(?P<line>\d+)\)\s*$'
)

# trailing blanks are stripped from the name after matching. Apache separates
# the fields with spaces, so other whitespace (NBSP, U+3000) is part of a name.
_wild_alias = re.compile(r'^\s*wild alias[ \t]+(?P<name>[^ \t].*)$')
_alias = re.compile(r'^\s*alias[ \t]+(?P<name>[^ \t].*)$')

_quoted_value = re.compile(
    r'^[A-Za-z][A-Za-z ]*:\s*"(?P<value>[^"]*)"(?P<not_used>\s+not_used)?\s*$'
)

_user_group = re.compile(
    r'^[A-Za-z]+:\s+name="(?P<name>[^"]*)"\s+id=(?P<id>\d+)'
    r'(?P<not_used>\s+not_used)?\s*$'
)

# trailing whitespace is stripped from the value after matching
_mutex = re.compile(r'^Mutex\s+(?P<name>\S+):\s+(?P<value>.*)$')
_mutex_directory = re.compile(r'dir="(?P<directory>[^"]*)"')
_mutex_mechanism = re.compile(r'mechanism=(?P<mechanism>\S+)')

_run_config_prefixes = (
    'ServerRoot:',
    'Main DocumentRoot:',
    'Main ErrorLog:',
    'ScoreBoardFile:',
    'Mutex ',
    'PidFile:',
    'Define:',
    'User:',
    'Group:',
    'ChrootDir:'
)


def _is_run_config(line: str) -> bool:
    """Return `True` when the line belongs to the run configuration block."""
    return line.startswith(_run_config_prefixes)


def _split_address_port(text: str) -> Optional[Tuple[str, str]]:
    """
    Split an `address:port` token from a virtual host line. IPv6 addresses
    are bracketed by the command, so the brackets are removed. Returns
    `None` when the token has no usable address or port.
    """
    if not text:
        return None

    if text.startswith('['):
        end = text.find(']')

        if end < 2 or end + 1 >= len(text) or text[end + 1] != ':':
            return None

        address = text[1:end]
        port = text[end + 2:]
    else:
        address, separator, port = text.rpartition(':')

        if not separator:
            return None

    if not address or not port:
        return None

    return address, port


def _new_vhost(address: str, port: str, name: str, path: str, line: str) -> JSONDictType:
    """Create a virtual host object."""
    return {
        'address': address,
        'port': port,
        'name': name,
        'default': False,
        'aliases': [],
        'wild_aliases': [],
        'path': path,
        'line': line
    }


def _mark_default(
    group: Dict[Tuple[str, str, str], List[JSONDictType]],
    default_key: Tuple[str, str, str]
) -> None:
    """
    Mark the virtual hosts of the current address:port group that match a
    `default server` line. Marked entries are dropped from the group index so
    each entry is visited once.
    """
    for vhost in group.pop(default_key, []):
        vhost['default'] = True


def _add_to_group(
    group: Dict[Tuple[str, str, str], List[JSONDictType]],
    vhost: JSONDictType
) -> None:
    """Record a virtual host in the index of the current address:port group."""
    key = (vhost['name'], vhost['path'], vhost['line'])
    group.setdefault(key, []).append(vhost)


def _parse_mutex(line: str) -> Optional[JSONDictType]:
    """
    Parse a `Mutex <name>: ...` line. The command prints one of
    `using_defaults`, `none`, or `dir="..." mechanism=... [OmitPid]`.
    Returns `None` for a line that matches none of those.
    """
    match = _mutex.match(line)

    if not match:
        return None

    value = match.group('value').rstrip()
    mutex: JSONDictType = {
        'name': match.group('name'),
        'using_defaults': False,
        'none': False,
        'directory': None,
        'mechanism': None,
        'omit_pid': False
    }

    if value == 'using_defaults':
        mutex['using_defaults'] = True
        return mutex

    if value == 'none':
        mutex['none'] = True
        return mutex

    directory_match = _mutex_directory.search(value)
    mechanism_match = _mutex_mechanism.search(value)

    if not directory_match and not mechanism_match:
        return None

    if directory_match:
        mutex['directory'] = directory_match.group('directory')

    if mechanism_match:
        mutex['mechanism'] = mechanism_match.group('mechanism')

    mutex['omit_pid'] = '[OmitPid]' in value

    return mutex


def _parse_user_group(line: str) -> Optional[JSONDictType]:
    """Parse a `User:` or `Group:` line."""
    match = _user_group.match(line)

    if not match:
        return None

    return {
        'name': match.group('name'),
        'id': match.group('id'),
        'not_used': bool(match.group('not_used'))
    }


def _parse_quoted_value(line: str) -> Optional[str]:
    """Return the quoted value from a run configuration line."""
    match = _quoted_value.match(line)

    if not match:
        return None

    return match.group('value')


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    for vhost in proc_data.get('virtual_hosts', []):
        vhost['line'] = jc.utils.convert_to_int(vhost['line'])
        port_num = jc.utils.convert_to_int(vhost['port'])

        if port_num is not None:
            vhost['port_num'] = port_num

    for key in ('user', 'group'):
        if key in proc_data:
            proc_data[key]['id'] = jc.utils.convert_to_int(proc_data[key]['id'])

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> JSONDictType:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        Dictionary. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: JSONDictType = {}
    virtual_hosts: List[JSONDictType] = []
    mutexes: List[JSONDictType] = []
    defines: List[str] = []

    if jc.utils.has_data(data):
        in_vhosts = False
        address: Optional[str] = None
        current_vhost: Optional[JSONDictType] = None
        default_key: Optional[Tuple[str, str, str]] = None
        group: Dict[Tuple[str, str, str], List[JSONDictType]] = {}

        for line in jc.utils.splitlines(data):
            if _vhost_marker.match(line):
                in_vhosts = True
                address = None
                current_vhost = None
                default_key = None
                group = {}
                continue

            if not line.strip():
                continue

            if in_vhosts and not _is_run_config(line):
                default_match = _default_server.match(line)

                if default_match:
                    default_key = (
                        default_match.group('name'),
                        default_match.group('path'),
                        default_match.group('line')
                    )
                    _mark_default(group, default_key)
                    continue

                name_vhost_match = _name_vhost.match(line)

                if name_vhost_match:
                    if address is None:
                        # namevhost without a group header
                        current_vhost = None
                        continue

                    vhost = _new_vhost(
                        address,
                        name_vhost_match.group('port'),
                        name_vhost_match.group('name'),
                        name_vhost_match.group('path'),
                        name_vhost_match.group('line')
                    )
                    virtual_hosts.append(vhost)
                    current_vhost = vhost
                    _add_to_group(group, vhost)

                    if default_key:
                        _mark_default(group, default_key)

                    continue

                wild_alias_match = _wild_alias.match(line)

                if wild_alias_match:
                    if current_vhost is not None:
                        current_vhost['wild_aliases'].append(wild_alias_match.group('name').rstrip(' \t'))
                    continue

                alias_match = _alias.match(line)

                if alias_match:
                    if current_vhost is not None:
                        current_vhost['aliases'].append(alias_match.group('name').rstrip(' \t'))
                    continue

                header_match = _vhost_header.match(line)

                if header_match:
                    split = _split_address_port(header_match.group('address'))
                    current_vhost = None
                    default_key = None
                    group = {}

                    if split is None:
                        continue

                    if header_match.group('name') is None:
                        # NameVirtualHost group: the address applies to the
                        # `namevhost` lines that follow
                        address = split[0]
                    else:
                        address = None
                        header_vhost = _new_vhost(
                            split[0],
                            split[1],
                            header_match.group('name'),
                            header_match.group('path'),
                            header_match.group('line')
                        )
                        virtual_hosts.append(header_vhost)
                        _add_to_group(group, header_vhost)

                    continue

                # a virtual host line we cannot parse
                current_vhost = None
                continue

            in_vhosts = False

            if line.startswith('Mutex '):
                mutex = _parse_mutex(line)

                if mutex is not None:
                    mutexes.append(mutex)

            elif line.startswith('Define:'):
                defines.append(line.split(':', 1)[1].strip())

            elif line.startswith('User:') or line.startswith('Group:'):
                user_group = _parse_user_group(line)

                if user_group is not None:
                    raw_output['user' if line.startswith('User:') else 'group'] = user_group

            else:
                quoted_value = _parse_quoted_value(line)

                if quoted_value is None:
                    continue

                if line.startswith('ServerRoot:'):
                    raw_output['server_root'] = quoted_value

                elif line.startswith('Main DocumentRoot:'):
                    raw_output['main_document_root'] = quoted_value

                elif line.startswith('Main ErrorLog:'):
                    raw_output['main_error_log'] = quoted_value

                elif line.startswith('ScoreBoardFile:'):
                    raw_output['scoreboard_file'] = quoted_value

                elif line.startswith('PidFile:'):
                    raw_output['pid_file'] = quoted_value

                elif line.startswith('ChrootDir:'):
                    raw_output['chroot_dir'] = quoted_value

        raw_output['virtual_hosts'] = virtual_hosts
        raw_output['mutexes'] = mutexes
        raw_output['defines'] = defines

    return raw_output if raw else _process(raw_output)
