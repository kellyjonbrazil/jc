r"""jc - JSON Convert `sshd` configuration file and `sshd -T` command output parser

This parser will work with `sshd` configuration files or the output of
`sshd -T`. Any `Match` blocks other than `Match all` in the `sshd`
configuration file will be ignored.

Usage (cli):

    $ sshd -T | jc --sshd-conf

or

    $ jc sshd -T

or

    $ cat sshd_conf | jc --sshd-conf

Usage (module):

    import jc
    result = jc.parse('sshd_conf', sshd_conf_output)

Schema:

    {
      "acceptenv": [
                                                  string
      ],
      "addressfamily":                            string,
      "allowagentforwarding":                     string,
      "allowstreamlocalforwarding":               string,
      "allowtcpforwarding":                       string,
      "authenticationmethods":                    string,
      "authorizedkeyscommand":                    string,
      "authorizedkeyscommanduser":                string,
      "authorizedkeysfile": [
                                                  string
      ],
      "authorizedprincipalscommand":              string,
      "authorizedprincipalscommanduser":          string,
      "authorizedprincipalsfile":                 string,
      "banner":                                   string,
      "casignaturealgorithms": [
                                                  string
      ],
      "chrootdirectory":                          string,
      "ciphers": [
                                                  string
      ],
      "ciphers_strategy":                         string,
      "clientalivecountmax":                      integer,
      "clientaliveinterval":                      integer,
      "compression":                              string,
      "disableforwarding":                        string,
      "exposeauthinfo":                           string,
      "fingerprinthash":                          string,
      "forcecommand":                             string,
      "gatewayports":                             string,
      "gssapiauthentication":                     string,
      "gssapicleanupcredentials":                 string,
      "gssapikexalgorithms": [
                                                  string
      ],
      "gssapikeyexchange":                        string,
      "gssapistorecredentialsonrekey":            string,
      "gssapistrictacceptorcheck":                string,
      "hostbasedacceptedalgorithms": [
                                                  string
      ],
      "hostbasedauthentication":                  string,
      "hostbasedusesnamefrompacketonly":          string,
      "hostcertificate": [
                                                  string
      ],
      "hostkeyagent":                             string,
      "hostkeyalgorithms": [
                                                  string
      ],
      "hostkey": [
                                                  string
      ],
      "ignorerhosts":                             string,
      "ignoreuserknownhosts":                     string,
      "include": [
                                                  string
      ],
      "ipqos": [
                                                  string
      ],
      "kbdinteractiveauthentication":             string,
      "kerberosauthentication":                   string,
      "kerberosorlocalpasswd":                    string,
      "kerberosticketcleanup":                    string,
      "kexalgorithms": [
                                                  string
      ],
      "listenaddress": [
                                                  string
      ],
      "logingracetime":                           integer,
      "loglevel":                                 string,
      "macs": [
                                                  string
      ],
      "macs_strategy":                            string,
      "maxauthtries":                             integer,
      "maxsessions":                              integer,
      "maxstartups":                              integer,
      "maxstartups_rate":                         integer,
      "maxstartups_full":                         integer,
      "modulifile":                               string,
      "passwordauthentication":                   string,
      "permitemptypasswords":                     string,
      "permitlisten": [
                                                  string
      ],
      "permitopen": [
                                                  string
      ],
      "permitrootlogin":                          string,
      "permittty":                                string,
      "permittunnel":                             string,
      "permituserenvironment":                    string,
      "permituserrc":                             string,
      "persourcemaxstartups":                     string,
      "persourcenetblocksize":                    string,
      "pidfile":                                  string,
      "port": [
                                                  integer
      ],
      "printlastlog":                             string,
      "printmotd":                                string,
      "pubkeyacceptedalgorithms": [
                                                  string
      ],
      "pubkeyauthentication":                     string,
      "pubkeyauthoptions":                        string,
      "rekeylimit":                               integer,
      "rekeylimit_time":                          integer,
      "revokedkeys":                              string,
      "securitykeyprovider":                      string,
      "setenv": [
                                                  string
      ],
      "streamlocalbindmask":                      string,
      "streamlocalbindunlink":                    string,
      "strictmodes":                              string,
      "subsystem":                                string,  # [0]
      "subsystem_command":                        string,  # [0]
      "subsystem_list": [
        {
          "name":                                 string,
          "command":                              string
        }
      ],
      "syslogfacility":                           string,
      "tcpkeepalive":                             string,
      "trustedusercakeys":                        string,
      "usedns":                                   string,
      "usepam":                                   string,
      "versionaddendum":                          string,
      "x11displayoffset":                         integer,
      "x11forwarding":                            string,
      "x11uselocalhost":                          string,
      "xauthlocation":                            string
    }

    [0] the first subsystem in subsystem_list

Examples:

    $ sshd -T | jc --sshd-conf -p
    {
      "acceptenv": [
        "LANG",
        "LC_*"
      ],
      "addressfamily": "any",
      "allowagentforwarding": "yes",
      "allowstreamlocalforwarding": "yes",
      "allowtcpforwarding": "yes",
      "authenticationmethods": "any",
      "authorizedkeyscommand": "none",
      "authorizedkeyscommanduser": "none",
      "authorizedkeysfile": [
        ".ssh/authorized_keys",
        ".ssh/authorized_keys2"
      ],
      "authorizedprincipalscommand": "none",
      "authorizedprincipalscommanduser": "none",
      "authorizedprincipalsfile": "none",
      "banner": "none",
      "casignaturealgorithms": [
        "ssh-ed25519",
        "ecdsa-sha2-nistp256",
        "ecdsa-sha2-nistp384",
        "ecdsa-sha2-nistp521",
        "sk-ssh-ed25519@openssh.com",
        "sk-ecdsa-sha2-nistp256@openssh.com",
        "rsa-sha2-512",
        "rsa-sha2-256"
      ],
      "chrootdirectory": "none",
      "ciphers": [
        "chacha20-poly1305@openssh.com",
        "aes128-ctr",
        "aes192-ctr",
        "aes256-ctr",
        "aes128-gcm@openssh.com",
        "aes256-gcm@openssh.com"
      ],
      "ciphers_strategy": "+",
      "clientalivecountmax": 3,
      "clientaliveinterval": 0,
      "compression": "yes",
      "disableforwarding": "no",
      "exposeauthinfo": "no",
      "fingerprinthash": "SHA256",
      "forcecommand": "none",
      "gatewayports": "no",
      "gssapiauthentication": "no",
      "gssapicleanupcredentials": "yes",
      "gssapikexalgorithms": [
        "gss-group14-sha256-",
        "gss-group16-sha512-",
        "gss-nistp256-sha256-",
        "gss-curve25519-sha256-",
        "gss-group14-sha1-",
        "gss-gex-sha1-"
      ],
      "gssapikeyexchange": "no",
      "gssapistorecredentialsonrekey": "no",
      "gssapistrictacceptorcheck": "yes",
      "hostbasedacceptedalgorithms": [
        "ssh-ed25519-cert-v01@openssh.com",
        "ecdsa-sha2-nistp256-cert-v01@openssh.com",
        "ecdsa-sha2-nistp384-cert-v01@openssh.com",
        "ecdsa-sha2-nistp521-cert-v01@openssh.com",
        "sk-ssh-ed25519-cert-v01@openssh.com",
        "sk-ecdsa-sha2-nistp256-cert-v01@openssh.com",
        "rsa-sha2-512-cert-v01@openssh.com",
        "rsa-sha2-256-cert-v01@openssh.com",
        "ssh-ed25519",
        "ecdsa-sha2-nistp256",
        "ecdsa-sha2-nistp384",
        "ecdsa-sha2-nistp521",
        "sk-ssh-ed25519@openssh.com",
        "sk-ecdsa-sha2-nistp256@openssh.com",
        "rsa-sha2-512",
        "rsa-sha2-256"
      ],
      "hostbasedauthentication": "no",
      "hostbasedusesnamefrompacketonly": "no",
      "hostkeyagent": "none",
      "hostkeyalgorithms": [
        "ssh-ed25519-cert-v01@openssh.com",
        "ecdsa-sha2-nistp256-cert-v01@openssh.com",
        "ecdsa-sha2-nistp384-cert-v01@openssh.com",
        "ecdsa-sha2-nistp521-cert-v01@openssh.com",
        "sk-ssh-ed25519-cert-v01@openssh.com",
        "sk-ecdsa-sha2-nistp256-cert-v01@openssh.com",
        "rsa-sha2-512-cert-v01@openssh.com",
        "rsa-sha2-256-cert-v01@openssh.com",
        "ssh-ed25519",
        "ecdsa-sha2-nistp256",
        "ecdsa-sha2-nistp384",
        "ecdsa-sha2-nistp521",
        "sk-ssh-ed25519@openssh.com",
        "sk-ecdsa-sha2-nistp256@openssh.com",
        "rsa-sha2-512",
        "rsa-sha2-256"
      ],
      "hostkey": [
        "/etc/ssh/ssh_host_ecdsa_key",
        "/etc/ssh/ssh_host_ed25519_key",
        "/etc/ssh/ssh_host_rsa_key"
      ],
      "ignorerhosts": "yes",
      "ignoreuserknownhosts": "no",
      "ipqos": [
        "lowdelay",
        "throughput"
      ],
      "kbdinteractiveauthentication": "no",
      "kerberosauthentication": "no",
      "kerberosorlocalpasswd": "yes",
      "kerberosticketcleanup": "yes",
      "kexalgorithms": [
        "sntrup761x25519-sha512@openssh.com",
        "curve25519-sha256",
        "curve25519-sha256@libssh.org",
        "ecdh-sha2-nistp256",
        "ecdh-sha2-nistp384",
        "ecdh-sha2-nistp521",
        "diffie-hellman-group-exchange-sha256",
        "diffie-hellman-group16-sha512",
        "diffie-hellman-group18-sha512",
        "diffie-hellman-group14-sha256"
      ],
      "listenaddress": [
        "0.0.0.0:22",
        "[::]:22"
      ],
      "logingracetime": 120,
      "loglevel": "INFO",
      "macs": [
        "umac-64-etm@openssh.com",
        "umac-128-etm@openssh.com",
        "hmac-sha2-256-etm@openssh.com",
        "hmac-sha2-512-etm@openssh.com",
        "hmac-sha1-etm@openssh.com",
        "umac-64@openssh.com",
        "umac-128@openssh.com",
        "hmac-sha2-256",
        "hmac-sha2-512",
        "hmac-sha1"
      ],
      "macs_strategy": "^",
      "maxauthtries": 6,
      "maxsessions": 10,
      "maxstartups": 10,
      "modulifile": "/etc/ssh/moduli",
      "passwordauthentication": "yes",
      "permitemptypasswords": "no",
      "permitlisten": [
        "any"
      ],
      "permitopen": [
        "any"
      ],
      "permitrootlogin": "without-password",
      "permittty": "yes",
      "permittunnel": "no",
      "permituserenvironment": "no",
      "permituserrc": "yes",
      "persourcemaxstartups": "none",
      "persourcenetblocksize": "32:128",
      "pidfile": "/run/sshd.pid",
      "port": [
        22
      ],
      "printlastlog": "yes",
      "printmotd": "no",
      "pubkeyacceptedalgorithms": [
        "ssh-ed25519-cert-v01@openssh.com",
        "ecdsa-sha2-nistp256-cert-v01@openssh.com",
        "ecdsa-sha2-nistp384-cert-v01@openssh.com",
        "ecdsa-sha2-nistp521-cert-v01@openssh.com",
        "sk-ssh-ed25519-cert-v01@openssh.com",
        "sk-ecdsa-sha2-nistp256-cert-v01@openssh.com",
        "rsa-sha2-512-cert-v01@openssh.com",
        "rsa-sha2-256-cert-v01@openssh.com",
        "ssh-ed25519",
        "ecdsa-sha2-nistp256",
        "ecdsa-sha2-nistp384",
        "ecdsa-sha2-nistp521",
        "sk-ssh-ed25519@openssh.com",
        "sk-ecdsa-sha2-nistp256@openssh.com",
        "rsa-sha2-512",
        "rsa-sha2-256"
      ],
      "pubkeyauthentication": "yes",
      "pubkeyauthoptions": "none",
      "rekeylimit": 0,
      "revokedkeys": "none",
      "securitykeyprovider": "internal",
      "streamlocalbindmask": "0177",
      "streamlocalbindunlink": "no",
      "strictmodes": "yes",
      "subsystem": "sftp",
      "subsystem_list": [
        {
          "name": "sftp",
          "command": "/usr/lib/openssh/sftp-server"
        }
      ],
      "syslogfacility": "AUTH",
      "tcpkeepalive": "yes",
      "trustedusercakeys": "none",
      "usedns": "no",
      "usepam": "yes",
      "versionaddendum": "none",
      "x11displayoffset": 10,
      "x11forwarding": "yes",
      "x11uselocalhost": "yes",
      "xauthlocation": "/usr/bin/xauth",
      "maxstartups_rate": 30,
      "maxstartups_full": 100,
      "rekeylimit_time": 0,
      "subsystem_command": "/usr/lib/openssh/sftp-server"
    }

    $ sshd -T | jc --sshd-conf -p -r
    {
      "acceptenv": [
        "LANG",
        "LC_*"
      ],
      "addressfamily": "any",
      "allowagentforwarding": "yes",
      "allowstreamlocalforwarding": "yes",
      "allowtcpforwarding": "yes",
      "authenticationmethods": "any",
      "authorizedkeyscommand": "none",
      "authorizedkeyscommanduser": "none",
      "authorizedkeysfile": ".ssh/authorized_keys .ssh/authorized_keys2",
      "authorizedprincipalscommand": "none",
      "authorizedprincipalscommanduser": "none",
      "authorizedprincipalsfile": "none",
      "banner": "none",
      "casignaturealgorithms": "ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-s...",
      "chrootdirectory": "none",
      "ciphers": "chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,...",
      "ciphers_strategy": "+",
      "clientalivecountmax": "3",
      "clientaliveinterval": "0",
      "compression": "yes",
      "disableforwarding": "no",
      "exposeauthinfo": "no",
      "fingerprinthash": "SHA256",
      "forcecommand": "none",
      "gatewayports": "no",
      "gssapiauthentication": "no",
      "gssapicleanupcredentials": "yes",
      "gssapikexalgorithms": "gss-group14-sha256-,gss-group16-sha512-,...",
      "gssapikeyexchange": "no",
      "gssapistorecredentialsonrekey": "no",
      "gssapistrictacceptorcheck": "yes",
      "hostbasedacceptedalgorithms": "ssh-ed25519-cert-v01@openssh.co...",
      "hostbasedauthentication": "no",
      "hostbasedusesnamefrompacketonly": "no",
      "hostkeyagent": "none",
      "hostkeyalgorithms": "ssh-ed25519-cert-v01@openssh.com,ecdsa-sha2...",
      "hostkey": [
        "/etc/ssh/ssh_host_ecdsa_key",
        "/etc/ssh/ssh_host_ed25519_key",
        "/etc/ssh/ssh_host_rsa_key"
      ],
      "ignorerhosts": "yes",
      "ignoreuserknownhosts": "no",
      "ipqos": "lowdelay throughput",
      "kbdinteractiveauthentication": "no",
      "kerberosauthentication": "no",
      "kerberosorlocalpasswd": "yes",
      "kerberosticketcleanup": "yes",
      "kexalgorithms": "sntrup761x25519-sha512@openssh.com,curve25519...",
      "listenaddress": [
        "0.0.0.0:22",
        "[::]:22"
      ],
      "logingracetime": "120",
      "loglevel": "INFO",
      "macs": "umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac...",
      "macs_strategy": "^",
      "maxauthtries": "6",
      "maxsessions": "10",
      "maxstartups": "10:30:100",
      "modulifile": "/etc/ssh/moduli",
      "passwordauthentication": "yes",
      "permitemptypasswords": "no",
      "permitlisten": "any",
      "permitopen": "any",
      "permitrootlogin": "without-password",
      "permittty": "yes",
      "permittunnel": "no",
      "permituserenvironment": "no",
      "permituserrc": "yes",
      "persourcemaxstartups": "none",
      "persourcenetblocksize": "32:128",
      "pidfile": "/run/sshd.pid",
      "port": [
        "22"
      ],
      "printlastlog": "yes",
      "printmotd": "no",
      "pubkeyacceptedalgorithms": "ssh-ed25519-cert-v01@openssh.com,...",
      "pubkeyauthentication": "yes",
      "pubkeyauthoptions": "none",
      "rekeylimit": "0 0",
      "revokedkeys": "none",
      "securitykeyprovider": "internal",
      "streamlocalbindmask": "0177",
      "streamlocalbindunlink": "no",
      "strictmodes": "yes",
      "subsystem": "sftp /usr/lib/openssh/sftp-server",
      "subsystem_list": [
        {
          "name": "sftp",
          "command": "/usr/lib/openssh/sftp-server"
        }
      ],
      "syslogfacility": "AUTH",
      "tcpkeepalive": "yes",
      "trustedusercakeys": "none",
      "usedns": "no",
      "usepam": "yes",
      "versionaddendum": "none",
      "x11displayoffset": "10",
      "x11forwarding": "yes",
      "x11uselocalhost": "yes",
      "xauthlocation": "/usr/bin/xauth"
    }
"""
import re
from typing import Set, List, Dict, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


_TIME_UNITS = {'': 1, 's': 1, 'm': 60, 'h': 3600, 'd': 86400, 'w': 604800}
_TIME_TERM = re.compile(r'([0-9]+)([smhdwSMHDW]?)')
_SIZE_VALUE = re.compile(r'[0-9]+(?:\.[0-9]+)?[kmgKMG]?')
_INT_VALUE = re.compile(r'[0-9]+')

# WHITESPACE in OpenSSH misc.c, readconf.c and servconf.c
_WHITESPACE = ' \t\r\n'

# an argument with its start and end position in the text after the keyword
_Arg = Tuple[str, int, int]

# values that are lists of arguments. parse() keeps them as written and
# _process() splits them.
_SPLIT_FIELDS_SPACE: Set[str] = {
    'acceptenv', 'authorizedkeysfile', 'include', 'ipqos', 'permitlisten',
    'permitopen', 'setenv'
}


def _strdelim(text: str) -> Tuple[Optional[str], Optional[str]]:
    """
    Take the next token off a configuration line as strdelim() in OpenSSH
    misc.c does: the token ends at whitespace, at a single '=' or at a
    double quote, and text in double quotes is part of the token. Returns
    the token (None if a quote is not closed) and the rest of the line
    (None if nothing follows the token).
    """
    end = len(text)
    for pos, char in enumerate(text):
        if char in _WHITESPACE or char in '"=':
            end = pos
            break

    if end == len(text):
        return text, None

    if text[end] == '"':
        close = text.find('"', end + 1)
        if close == -1:
            return None, None

        return text[:end] + text[end + 1:close], text[close + 1:].lstrip(_WHITESPACE)

    rest = text[end + 1:].lstrip(_WHITESPACE)
    if text[end] != '=' and rest.startswith('='):
        rest = rest[1:].lstrip(_WHITESPACE)

    return text[:end], rest


def _argv_split(text: str) -> Optional[List[_Arg]]:
    """
    Split the arguments of a configuration line as argv_split() in OpenSSH
    misc.c does: arguments are separated by spaces and tabs, single and
    double quotes enclose text, and a backslash escapes a quote, a
    backslash and (outside quotes) a space. Any other backslash is kept.
    A word that starts with '#' starts a comment. Returns the arguments
    with their start and end positions, or None if a quote is not closed.
    """
    args: List[_Arg] = []
    pos = 0
    length = len(text)

    while pos < length:
        if text[pos] in ' \t':
            pos += 1
            continue

        if text[pos] == '#':
            break

        start = pos
        quote = ''
        arg: List[str] = []
        while pos < length:
            char = text[pos]
            if char == '\\' and pos + 1 < length and (
                text[pos + 1] in '\'"\\' or (not quote and text[pos + 1] == ' ')
            ):
                arg.append(text[pos + 1])
                pos += 2
                continue

            if not quote and char in ' \t':
                break

            if not quote and char in '\'"':
                quote = char
            elif quote and char == quote:
                quote = ''
            else:
                arg.append(char)

            pos += 1

        if quote:
            return None

        args.append((''.join(arg), start, pos))

    return args


def _split_line(line: str) -> Optional[Tuple[str, str, Optional[List[_Arg]]]]:
    """
    Split a configuration line as OpenSSH does. Returns None for a blank or
    comment line. Otherwise returns the keyword in lower case, the text
    after the keyword and its separator without trailing whitespace, and
    the arguments in that text (see _argv_split). The text is empty if the
    keyword has no value.
    """
    line = line.rstrip(_WHITESPACE + '\f')

    key, rest = _strdelim(line)
    if key == '' and rest is not None:
        key, rest = _strdelim(rest)

    if not key or key.startswith('#'):
        return None

    rest = rest or ''
    return jc.utils.ascii_lower(key), rest, _argv_split(rest)


def _split_args(value: str) -> List[str]:
    """
    Split a value as written in a configuration file into its arguments
    (see _argv_split). A value with a quote that is not closed is split at
    spaces and tabs.
    """
    args = _argv_split(value)
    if args is None:
        return [word for word in re.split(r'[ \t]+', value) if word]

    return [arg[0] for arg in args]


def _line_value(
    key: str,
    rest: str,
    args: List[_Arg],
    verbatim_fields: Set[str],
    list_fields: Set[str]
) -> str:
    """
    Return the value of a configuration line. The keywords in
    verbatim_fields take the rest of the line as it is written. The
    keywords in list_fields and values with several arguments keep the
    text as written without a trailing comment. A single argument is
    returned without its quotes.
    """
    if key in verbatim_fields:
        return rest

    if not args:
        return ''

    if key in list_fields or len(args) > 1:
        return rest[:args[-1][2]]

    return args[0][0]


def _convert_int(value: Optional[str]) -> Optional[int]:
    """
    Convert a value to an integer only when the whole value is a number.
    Returns None otherwise.
    """
    if value and _INT_VALUE.fullmatch(value):
        return jc.utils.convert_to_int(value)

    return None


def _convert_time(value: Optional[str]) -> Optional[int]:
    """
    Convert an sshd_config(5) TIME FORMATS value (a sequence of
    number[qualifier] terms, e.g. 90, 2m, 1h30m) to integer seconds.
    Only the first word of the value is used. Returns None if the value is
    not in the documented format.
    """
    if not value:
        return None

    words = _split_args(value)
    if not words:
        return None

    word = words[0]
    pos = 0
    total = 0
    for term in _TIME_TERM.finditer(word):
        if term.start() != pos or len(term.group(1)) > 10:
            return None

        pos = term.end()
        total += int(term.group(1)) * _TIME_UNITS[term.group(2).lower()]

    if pos != len(word) or total > 2147483647:
        return None

    return total


def _convert_size(value: Optional[str]) -> Optional[int]:
    """
    Convert an sshd_config(5) RekeyLimit size (a number with an optional
    K, M or G suffix, 1024-based) to integer bytes. Only the first word of
    the value is used. Returns None if the value is not in that format.
    """
    if not value:
        return None

    words = _split_args(value)
    if not words or not _SIZE_VALUE.fullmatch(words[0]):
        return None

    return jc.utils.convert_size_to_int(words[0], posix_mode=True)


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.3'
    description = '`sshd` config file and `sshd -T` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    magic_commands = ['sshd -T']
    tags = ['command', 'file']


__version__ = info.version


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    split_fields_comma: Set[str] = {
        'casignaturealgorithms', 'ciphers', 'gssapikexalgorithms', 'hostbasedacceptedalgorithms',
        'hostbasedacceptedkeytypes', 'hostkeyalgorithms', 'kexalgorithms', 'macs',
        'pubkeyacceptedalgorithms', 'pubkeyacceptedkeytypes'
    }

    int_list: Set[str] = {'clientalivecountmax', 'maxauthtries', 'maxsessions',
        'maxstartups', 'maxstartups_rate', 'maxstartups_full', 'x11displayoffset',
        'x11maxdisplays'
    }

    # values in seconds that can use time qualifiers (2m, 1h30m)
    time_list: Set[str] = {'clientaliveinterval', 'logingracetime', 'rekeylimit_time'}

    dict_copy = proc_data.copy()
    for key, val in dict_copy.items():
        # these are list values
        if key == 'acceptenv' or key == 'setenv':
            new_list: List[str] = []
            for item in val:
                new_list.extend(_split_args(item))
            proc_data[key] = new_list
            continue

        # this is a list value
        if key == 'include':
            new_list = []
            for item in val:
                new_list.extend(_split_args(item))
            proc_data[key] = new_list
            continue

        if key == 'maxstartups':
            maxstart_split = val.split(':', maxsplit=2)
            proc_data[key] = maxstart_split[0]
            if len(maxstart_split) > 1:
                proc_data[key + '_rate'] = maxstart_split[1]
            if len(maxstart_split) > 2:
                proc_data[key + '_full'] = maxstart_split[2]
            continue

        if key == 'port':
            port_list: List[Optional[int]] = []
            for item in val:
                port_list.append(_convert_int(item))
            proc_data[key] = port_list
            continue

        if key == 'rekeylimit':
            rekey_split = _split_args(val) or [val]
            proc_data[key] = rekey_split[0]
            if len(rekey_split) > 1:
                proc_data[key + '_time'] = rekey_split[1]
            continue

        if key == 'subsystem':
            sub_split = re.split(r'[ \t]+', val, maxsplit=1)
            proc_data[key] = sub_split[0]
            if len(sub_split) > 1:
                proc_data[key + '_command'] = sub_split[1]
            continue

        if key in _SPLIT_FIELDS_SPACE:
            proc_data[key] = _split_args(val)
            continue

        if key in split_fields_comma:
            proc_data[key] = val.split(',')
            continue

    for key, val in proc_data.items():
        if key in int_list:
            proc_data[key] = _convert_int(val)

        if key in time_list:
            proc_data[key] = _convert_time(val)

        # size in bytes that can use K, M, G suffixes
        if key == 'rekeylimit':
            proc_data[key] = _convert_size(val)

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

    raw_output: Dict = {}

    multi_fields: Set[str] = {
        'acceptenv', 'hostcertificate', 'hostkey', 'include', 'listenaddress',
        'port', 'setenv'
    }

    accumulate_fields: Set[str] = {
        'allowgroups', 'allowusers', 'denygroups', 'denyusers'
    }

    modified_fields: Set[str] = {
        'casignaturealgorithms', 'ciphers', 'hostbasedacceptedalgorithms',
        'kexalgorithms', 'macs', 'pubkeyacceptedalgorithms'
    }

    modifiers: Set[str] = {'+', '-', '^'}

    # sshd uses the rest of the line as it is written for these keywords
    verbatim_fields: Set[str] = {
        'authorizedkeyscommand', 'authorizedprincipalscommand', 'forcecommand',
        'versionaddendum'
    }

    list_fields: Set[str] = _SPLIT_FIELDS_SPACE | accumulate_fields

    # keywords allowed in a Match block: the SSHCFG_ALL entries of the
    # keyword table in OpenSSH servconf.c / servconf.h (9.9 and 10.x),
    # without Include, Match and the deprecated keywords. A value set
    # below `Match all` replaces the value from the global section, as
    # copy_set_server_options() in servconf.c does. Lists such as
    # AllowUsers are replaced, not added to.
    match_fields: Set[str] = {
        'acceptenv', 'agentsocketpath', 'allowagentforwarding', 'allowgroups',
        'allowstreamlocalforwarding', 'allowtcpforwarding', 'allowusers',
        'authenticationmethods', 'authorizedkeyscommand',
        'authorizedkeyscommanduser', 'authorizedkeysfile',
        'authorizedprincipalscommand', 'authorizedprincipalscommanduser',
        'authorizedprincipalsfile', 'banner', 'casignaturealgorithms',
        'challengeresponseauthentication', 'channeltimeout',
        'chrootdirectory', 'clientalivecountmax', 'clientaliveinterval',
        'denygroups', 'denyusers', 'disableforwarding', 'exposeauthinfo',
        'forcecommand', 'gatewayports', 'gssapiauthentication',
        'hostbasedacceptedalgorithms', 'hostbasedacceptedkeytypes',
        'hostbasedauthentication', 'hostbasedusesnamefrompacketonly',
        'ignorerhosts', 'ipqos', 'kbdinteractiveauthentication',
        'kerberosauthentication', 'loglevel', 'logverbose', 'maxauthtries',
        'maxsessions', 'pamservicename', 'passwordauthentication',
        'permitemptypasswords', 'permitlisten', 'permitopen',
        'permitrootlogin', 'permittty', 'permittunnel', 'permituserrc',
        'pubkeyacceptedalgorithms', 'pubkeyacceptedkeytypes',
        'pubkeyauthentication', 'pubkeyauthoptions', 'rdomain',
        'refuseconnection', 'rekeylimit', 'requiredrsasize', 'revokedkeys',
        'setenv', 'skeyauthentication', 'streamlocalbindmask',
        'streamlocalbindunlink', 'subsystem', 'trustedusercakeys',
        'unusedconnectiontimeout', 'x11displayoffset', 'x11forwarding',
        'x11uselocalhost'
    }

    # other keywords for an option, from the keyword table in OpenSSH
    # servconf.c / servconf.h. sshd uses the first value of an option,
    # whichever of its keywords sets it. ChallengeResponseAuthentication and
    # SKeyAuthentication are left out: before OpenSSH 8.7 they were not the
    # same option as KbdInteractiveAuthentication, and older `sshd -T`
    # prints both. HostDSAKey adds to the HostKey list.
    aliases: Dict[str, str] = {
        'dsaauthentication': 'pubkeyauthentication',
        'hostbasedacceptedkeytypes': 'hostbasedacceptedalgorithms',
        'keepalive': 'tcpkeepalive',
        'pubkeyacceptedkeytypes': 'pubkeyacceptedalgorithms'
    }

    def other_keywords(key: str) -> List[str]:
        option = aliases.get(key, key)
        return [
            k for k in [option] + [a for a, o in aliases.items() if o == option]
            if k != key
        ]

    # values set below Match all
    match_output: Dict = {}

    # subsystem names in raw_output and match_output
    subsystem_names: Dict[bool, Set[str]] = {False: set(), True: set()}

    def add_value(
        output: Dict, key: str, val: str, rest: str, args: List[_Arg]
    ) -> None:
        if key in multi_fields:
            output.setdefault(key, []).append(val)

        # for each keyword the first obtained value is used. These
        # keywords add to the list.
        elif key in output:
            if key in accumulate_fields:
                output[key] += ' ' + val

        # the option was already set with another of its keywords
        elif any(k in output for k in other_keywords(key)):
            pass

        elif key in modified_fields and val[0] in modifiers:
            output[key] = val[1:]
            output[key + '_strategy'] = val[0]

        else:
            output[key] = val

        # every subsystem is in subsystem_list. sshd uses the first
        # command for a name.
        if key == 'subsystem' and len(args) > 1:
            name = args[0][0]
            subsystems = output.setdefault('subsystem_list', [])
            names = subsystem_names[output is match_output]
            if name not in names:
                names.add(name)
                subsystems.append({
                    'name': name,
                    'command': rest[args[1][1]:args[-1][2]]
                })

    match_block_found = False
    match_all_found = False

    if jc.utils.has_data(data):

        for line in filter(None, jc.utils.splitlines(data)):
            # support configuration file by skipping blank and commented
            # lines. Keywords are case-insensitive.
            split_line = _split_line(line)
            if split_line is None:
                continue

            key, rest, args = split_line

            # sshd rejects a line with a quote that is not closed
            if args is None:
                continue

            # support configuration file by ignoring all lines between
            # Match xxx and Match all
            if key == 'match':
                match_all_found = [
                    jc.utils.ascii_lower(arg[0]) for arg in args
                ] == ['all']
                match_block_found = not match_all_found
                continue

            if match_block_found:
                continue

            val = _line_value(key, rest, args, verbatim_fields, list_fields)

            # skip keywords with no value. subsystem_list is made from the
            # Subsystem lines.
            if not val or key == 'subsystem_list':
                continue

            if match_all_found and key in match_fields:
                add_value(match_output, key, val, rest, args)
                # keep the keywords in the order of the file
                if key in match_output:
                    raw_output.setdefault(key, None)
            else:
                add_value(raw_output, key, val, rest, args)

        for key, val in match_output.items():
            if key in match_fields or key == 'subsystem_list':
                for k in other_keywords(key):
                    raw_output.pop(k, None)
                    raw_output.pop(k + '_strategy', None)

                raw_output[key] = val
                raw_output.pop(key + '_strategy', None)
                if key + '_strategy' in match_output:
                    raw_output[key + '_strategy'] = match_output[key + '_strategy']

    return raw_output if raw else _process(raw_output)
