import os
import unittest
import json
from typing import Dict
from jc.parsers.ssh_conf import parse

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'ssh_config1': (
                'fixtures/generic/ssh_config1',
                'fixtures/generic/ssh_config1.json'),
            'ssh_config2': (
                'fixtures/generic/ssh_config2',
                'fixtures/generic/ssh_config2.json'),
            'ssh_config3': (
                'fixtures/generic/ssh_config3',
                'fixtures/generic/ssh_config3.json'),
            'ssh_config4': (
                'fixtures/generic/ssh_config4',
                'fixtures/generic/ssh_config4.json'),
            'ssh_config5': (
                'fixtures/generic/ssh_config5',
                'fixtures/generic/ssh_config5.json'),
            'ssh_config6': (
                'fixtures/generic/ssh_config6',
                'fixtures/generic/ssh_config6.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_ssh_conf_line_separators(self):
        """
        Test 'ssh config file' with line-break characters other than LF in a value
        """
        data = 'Host x\n  IdentityFile ~/.ssh/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\n  Port 22\n'
        result = parse(data, quiet=True)
        self.assertEqual(result[0]['identityfile'], ['~/.ssh/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j'])
        self.assertEqual(result[0]['port'], 22)

    def test_ssh_nodata(self):
        """
        Test 'ssh' with no data
        """
        self.assertEqual(parse('', quiet=True), [])


    def test_ssh_config1(self):
        """
        Test 'ssh' config 1
        """
        self.assertEqual(
            parse(self.f_in['ssh_config1'], quiet=True),
            self.f_json['ssh_config1']
        )

    def test_ssh_config2(self):
        """
        Test 'ssh' config 2
        """
        self.assertEqual(
            parse(self.f_in['ssh_config2'], quiet=True),
            self.f_json['ssh_config2']
        )

    def test_ssh_config3(self):
        """
        Test 'ssh' config 3
        """
        self.assertEqual(
            parse(self.f_in['ssh_config3'], quiet=True),
            self.f_json['ssh_config3']
        )

    def test_ssh_config4(self):
        """
        Test 'ssh' config 4
        """
        self.assertEqual(
            parse(self.f_in['ssh_config4'], quiet=True),
            self.f_json['ssh_config4']
        )

    def test_ssh_config5(self):
        """
        Test 'ssh' config 5
        """
        self.assertEqual(
            parse(self.f_in['ssh_config5'], quiet=True),
            self.f_json['ssh_config5']
        )

    def test_ssh_config6(self):
        """
        Test 'ssh' config 6: CanonicalizePermittedCNAMEs and LogVerbose
        arguments are separated by whitespace and keep their commas
        """
        self.assertEqual(
            parse(self.f_in['ssh_config6'], quiet=True),
            self.f_json['ssh_config6']
        )

    def test_ssh_conf_permitted_cnames_ssh_g(self):
        """
        Test 'ssh_conf' with `ssh -G` style canonicalizepermittedcnames and
        logverbose lines
        """
        data = (
            'canonicalizepermittedcnames *.a.example.com:*.b.example.com,* *.c.example.com:*.d.example.com\n'
            'logverbose kex.c:*:1000,packet.c:* sshconnect.c:*\n'
            'ciphers aes128-ctr,aes256-ctr\n'
        )
        expected = [
            {
                'canonicalizepermittedcnames': [
                    '*.a.example.com:*.b.example.com,*',
                    '*.c.example.com:*.d.example.com'
                ],
                'logverbose': ['kex.c:*:1000,packet.c:*', 'sshconnect.c:*'],
                'ciphers': ['aes128-ctr', 'aes256-ctr']
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_match_case_insensitive(self):
        """
        Test 'ssh_conf' with lowercase and mixed case Match keywords
        """
        data = (
            'Host a\n'
            '    User one\n'
            'match host bastion\n'
            '    User two\n'
            '    Port 2222\n'
            'MATCH   ALL\n'
            '    Compression yes\n'
            'Match host other\n'
            '    Compression no\n'
            'mAtCh\tAll\n'
            '    ForwardAgent no\n'
        )
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'user': 'one'
            },
            {
                'compression': 'yes',
                'forwardagent': 'no'
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_match_all_after_host(self):
        """
        Test 'ssh_conf' with Match all blocks after Host blocks: their options
        are in an object without host, not in the Host block above
        """
        data = (
            'Compression yes\n'
            'Match all\n'
            '    Port 2222\n'
            'Host web\n'
            '    User deploy\n'
            '    StrictHostKeyChecking yes\n'
            'Match all\n'
            '    ForwardAgent yes\n'
            '    StrictHostKeyChecking no\n'
            '    IdentityFile ~/.ssh/id_all\n'
            'Host db\n'
            '    User admin\n'
            'Match host other\n'
            '    User nobody\n'
            'Match all\n'
            '    ForwardX11 yes\n'
        )
        expected = [
            {
                'compression': 'yes',
                'port': 2222
            },
            {
                'host': 'web',
                'host_list': ['web'],
                'user': 'deploy',
                'stricthostkeychecking': 'yes'
            },
            {
                'forwardagent': 'yes',
                'stricthostkeychecking': 'no',
                'identityfile': ['~/.ssh/id_all']
            },
            {
                'host': 'db',
                'host_list': ['db'],
                'user': 'admin'
            },
            {
                'forwardx11': 'yes'
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_host_ends_match_block(self):
        """
        Test 'ssh_conf' with Host blocks after a Match block
        """
        data = (
            'Match host bastion\n'
            '    ProxyJump jump.example.com\n'
            '\n'
            'Host prod-*\n'
            '    User root\n'
            '    IdentityFile ~/.ssh/prod_key\n'
            '    StrictHostKeyChecking no\n'
            '\n'
            'Match user admin\n'
            '    Port 2222\n'
            'host *\n'
            '    ServerAliveInterval 60\n'
        )
        expected = [
            {
                'host': 'prod-*',
                'host_list': ['prod-*'],
                'user': 'root',
                'identityfile': ['~/.ssh/prod_key'],
                'stricthostkeychecking': 'no'
            },
            {
                'host': '*',
                'host_list': ['*'],
                'serveraliveinterval': 60
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_first_value_wins(self):
        """
        Test 'ssh_conf' with repeated keywords
        """
        data = (
            'Host a\n'
            '    User one\n'
            '    User two\n'
            '    StrictHostKeyChecking no\n'
            '    StrictHostKeyChecking yes\n'
            '    IdentityFile ~/.ssh/k1\n'
            '    IdentityFile ~/.ssh/k2\n'
            '    LocalForward 8080 localhost:80\n'
            '    LocalForward 8443 localhost:443\n'
            '    Ciphers +aes128-ctr\n'
            '    Ciphers aes256-ctr\n'
            'Host b\n'
            '    User three\n'
        )
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'user': 'one',
                'stricthostkeychecking': 'no',
                'identityfile': ['~/.ssh/k1', '~/.ssh/k2'],
                'localforward': ['8080 localhost:80', '8443 localhost:443'],
                'ciphers': ['aes128-ctr'],
                'ciphers_strategy': '+'
            },
            {
                'host': 'b',
                'host_list': ['b'],
                'user': 'three'
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_time_suffixes(self):
        """
        Test 'ssh_conf' with time suffixes
        """
        data = (
            'Host a\n'
            '    ServerAliveInterval 1m30s\n'
            '    ConnectTimeout 10\n'
            '    ForwardX11Timeout 20M\n'
            '    ControlPersist 10m\n'
            '    RekeyLimit 1G 1h\n'
            'Host b\n'
            '    ServerAliveInterval 1.5h\n'
            '    ConnectTimeout none\n'
            '    ForwardX11Timeout 1d\n'
            '    ControlPersist yes\n'
        )
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'serveraliveinterval': 90,
                'connecttimeout': 10,
                'forwardx11timeout': 1200,
                'controlpersist': '10m',
                'rekeylimit': '1G 1h',
                'controlpersist_seconds': 600,
                'rekeylimit_bytes': 1073741824,
                'rekeylimit_seconds': 3600
            },
            {
                'host': 'b',
                'host_list': ['b'],
                'serveraliveinterval': None,
                'connecttimeout': None,
                'forwardx11timeout': 86400,
                'controlpersist': 'yes',
                'controlpersist_seconds': None
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_forwards_are_lists(self):
        """
        Test 'ssh_conf' with repeated RemoteForward and DynamicForward
        """
        data = (
            'Host a\n'
            '    RemoteForward 9000 localhost:9000\n'
            '    RemoteForward 9001 localhost:9001\n'
            '    DynamicForward 1080\n'
            '    DynamicForward 127.0.0.1:1081\n'
        )
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'remoteforward': ['9000 localhost:9000', '9001 localhost:9001'],
                'dynamicforward': ['1080', '127.0.0.1:1081']
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_rekeylimit_controlpersist(self):
        """
        Test 'ssh_conf' with RekeyLimit and ControlPersist values
        """
        cases = [
            ('RekeyLimit 0 0', 0, 0),
            ('RekeyLimit 4G', 4294967296, None),
            ('RekeyLimit 512m 2h', 536870912, 7200),
            ('RekeyLimit default none', None, None),
            ('RekeyLimit 1G none', 1073741824, None),
            ('RekeyLimit 1GB 1.5h', None, None)
        ]
        for line, size, seconds in cases:
            with self.subTest(line=line):
                expected = [{
                    'rekeylimit': line.split(maxsplit=1)[1],
                    'rekeylimit_bytes': size,
                    'rekeylimit_seconds': seconds
                }]
                self.assertEqual(parse(line, quiet=True), expected)
                self.assertEqual(
                    parse(line, raw=True, quiet=True),
                    [{'rekeylimit': line.split(maxsplit=1)[1]}]
                )

        cases = [
            ('yes', None),
            ('no', None),
            ('0', 0),
            ('4h', 14400),
            ('1h30m', 5400),
            ('soon', None)
        ]
        for value, seconds in cases:
            with self.subTest(controlpersist=value):
                self.assertEqual(
                    parse('ControlPersist ' + value, quiet=True),
                    [{'controlpersist': value, 'controlpersist_seconds': seconds}]
                )
                self.assertEqual(
                    parse('ControlPersist ' + value, raw=True, quiet=True),
                    [{'controlpersist': value}]
                )

    def test_ssh_conf_hostkeyalgorithms_modifier(self):
        """
        Test 'ssh_conf' with a HostKeyAlgorithms modifier
        """
        data = 'Host a\n    HostKeyAlgorithms +ssh-rsa,ssh-dss\n'
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'hostkeyalgorithms': ['ssh-rsa', 'ssh-dss'],
                'hostkeyalgorithms_strategy': '+'
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_quoted_arguments(self):
        """
        Test 'ssh_conf' with quoted keywords and arguments
        """
        data = (
            'Host "x prod y"\n'
            '    StrictHostKeyChecking yes\n'
            '"Host" "web 1" \'web 2\' web\\ 3 web4\n'
            '    "HostName" "web.example.com"\n'
            '    User \'admin\'\n'
            '    Port "2222"\n'
            '    IdentityFile "~/my keys/id_ed25519"\n'
            '    IdentityFile C:\\Users\\me\\id_rsa\n'
            '    UserKnownHostsFile "/home/a b/known_hosts" ~/.ssh/known_hosts2\n'
            '    SetEnv "MSG=x y" B=2\n'
            '    SendEnv "LANG" LC_*\n'
            '    Ciphers "+3des-cbc,aes128-ctr"\n'
            '    RekeyLimit "1G" "1h"\n'
            '    LocalForward 8080 "localhost:80"\n'
            '    ProxyCommand sh -c "nc -w 300 %h %p"\n'
            '    User "unclosed\n'
        )
        expected = [
            {
                'host': 'x prod y',
                'host_list': ['x prod y'],
                'stricthostkeychecking': 'yes'
            },
            {
                'host': '"web 1" \'web 2\' web\\ 3 web4',
                'host_list': ['web 1', 'web 2', 'web 3', 'web4'],
                'hostname': 'web.example.com',
                'user': 'admin',
                'port': 2222,
                'identityfile': ['~/my keys/id_ed25519', 'C:\\Users\\me\\id_rsa'],
                'userknownhostsfile': ['/home/a b/known_hosts', '~/.ssh/known_hosts2'],
                'setenv': ['MSG=x y', 'B=2'],
                'sendenv': ['LANG', 'LC_*'],
                'ciphers': ['3des-cbc', 'aes128-ctr'],
                'ciphers_strategy': '+',
                'rekeylimit': '"1G" "1h"',
                'localforward': ['8080 "localhost:80"'],
                'proxycommand': 'sh -c "nc -w 300 %h %p"',
                'rekeylimit_bytes': 1073741824,
                'rekeylimit_seconds': 3600
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_equals_separator(self):
        """
        Test 'ssh_conf' with keywords separated from their arguments by '='
        """
        data = (
            'Host staging\n'
            '    HostName 10.0.0.9\n'
            'Host=prod\n'
            '    User=root\n'
            '    Ciphers = +3des-cbc\n'
            '    ProxyCommand=/opt/relay %h %p\n'
            '    LocalCommand = = echo hi\n'
            '=Port 2222\n'
            'Host = dev\n'
            'Match=host other\n'
            '    User nobody\n'
        )
        expected = [
            {
                'host': 'staging',
                'host_list': ['staging'],
                'hostname': '10.0.0.9'
            },
            {
                'host': 'prod',
                'host_list': ['prod'],
                'user': 'root',
                'ciphers': ['3des-cbc'],
                'ciphers_strategy': '+',
                'proxycommand': '/opt/relay %h %p',
                'localcommand': 'echo hi',
                'port': 2222
            },
            {
                'host': 'dev',
                'host_list': ['dev']
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_trailing_comments(self):
        """
        Test 'ssh_conf' with comments after the arguments
        """
        data = (
            'Host lab # like prod\n'
            '    StrictHostKeyChecking yes\n'
            'Host prod\n'
            '    Port 22 # was 2222\n'
            '    StrictHostKeyChecking no # temporary\n'
            '    SendEnv LANG # not LC_ALL\n'
            '    IdentityFile ~/.ssh/id#1\n'
            '    RemoteCommand tmux attach # keep this\n'
        )
        expected = [
            {
                'host': 'lab',
                'host_list': ['lab'],
                'stricthostkeychecking': 'yes'
            },
            {
                'host': 'prod',
                'host_list': ['prod'],
                'port': 22,
                'stricthostkeychecking': 'no',
                'sendenv': ['LANG'],
                'identityfile': ['~/.ssh/id#1'],
                'remotecommand': 'tmux attach # keep this'
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_space_and_tab_separators(self):
        """
        Test 'ssh_conf' separates arguments at spaces and tabs only and
        ignores trailing whitespace
        """
        data = (
            'Host lab\u3000prod\n'
            '    \u00a0StrictHostKeyChecking yes\n'
            '    SendEnv LANG\u00a0SECRET\n'
            '    Ciphers aes256-ctr,3des-cbc \t\n'
            '    User root\r\n'
            '    ConnectTimeout 10\u00a0\n'
        )
        expected = [
            {
                'host': 'lab\u3000prod',
                'host_list': ['lab\u3000prod'],
                '\u00a0stricthostkeychecking': 'yes',
                'sendenv': ['LANG\u00a0SECRET'],
                'ciphers': ['aes256-ctr', '3des-cbc'],
                'user': 'root',
                'connecttimeout': None
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_integer_values(self):
        """
        Test 'ssh_conf' converts integers only when the whole value is a
        number
        """
        data = (
            'Host a\n'
            '    Port 22x\n'
            '    Protocol 2,1\n'
            '    ConnectionAttempts 3\n'
            '    NumberOfPasswordPrompts -1\n'
            'Host b\n'
            '    Port pop3\n'
        )
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'port': None,
                'protocol': None,
                'connectionattempts': 3,
                'numberofpasswordprompts': None
            },
            {
                'host': 'b',
                'host_list': ['b'],
                'port': None
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_keyword_aliases(self):
        """
        Test 'ssh_conf' uses the first value of an option that has several
        keywords, and keeps the keyword as written
        """
        data = (
            'Host a\n'
            '    PubkeyAcceptedKeyTypes +ssh-rsa\n'
            '    PubkeyAcceptedAlgorithms ssh-ed25519\n'
            '    KeepAlive no\n'
            '    TCPKeepAlive yes\n'
            'Host b\n'
            '    PubkeyAcceptedAlgorithms ssh-ed25519\n'
            '    HostbasedKeyTypes ssh-rsa\n'
            '    HostbasedAcceptedAlgorithms ssh-ed25519\n'
        )
        expected = [
            {
                'host': 'a',
                'host_list': ['a'],
                'pubkeyacceptedkeytypes': '+ssh-rsa',
                'keepalive': 'no'
            },
            {
                'host': 'b',
                'host_list': ['b'],
                'pubkeyacceptedalgorithms': ['ssh-ed25519'],
                'hostbasedkeytypes': 'ssh-rsa'
            }
        ]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_keyword_without_value(self):
        """
        Test 'ssh_conf' with lines that have only one word
        """
        data = 'Host\nPort\nHost a\n    Port\n    User one\n    Compression\n'
        expected = [{'host': 'a', 'host_list': ['a'], 'user': 'one'}]
        self.assertEqual(parse(data, quiet=True), expected)

    def test_ssh_conf_non_ascii_keyword(self):
        """
        Test 'ssh_conf' lower-cases ASCII letters only, so a keyword with
        U+212A (Kelvin sign) is not the same as a real keyword
        """
        data = 'Host a\n    StrictHostKeyChec\u212aing yes\n    StrictHostKeyChecking no\n'
        self.assertEqual(parse(data, quiet=True), [{
            'host': 'a',
            'host_list': ['a'],
            'stricthostkeychec\u212aing': 'yes',
            'stricthostkeychecking': 'no'
        }])


if __name__ == '__main__':
    unittest.main()
