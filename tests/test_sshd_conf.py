import os
import unittest
import json
from typing import Dict
import jc.parsers.sshd_conf

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'sshd_t': (
                'fixtures/generic/sshd-T.out',
                'fixtures/generic/sshd-T.json'),
            'sshd_t_2': (
                'fixtures/generic/sshd-T-2.out',
                'fixtures/generic/sshd-T-2.json'),
            'sshd_config': (
                'fixtures/generic/sshd_config',
                'fixtures/generic/sshd_config.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_sshd_conf_line_separators(self):
        """
        Test 'sshd config file' with line-break characters other than LF in a value
        """
        data = 'Banner /etc/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\nPort 22\n'
        result = jc.parsers.sshd_conf.parse(data, quiet=True)
        self.assertEqual(result['banner'], '/etc/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result['port'], [22])

    def test_sshd_conf_nodata(self):
        """
        Test 'sshd_conf' with no data
        """
        self.assertEqual(jc.parsers.sshd_conf.parse('', quiet=True), {})

    def test_sshd_T(self):
        """
        Test 'sshd -T'
        """
        self.assertEqual(jc.parsers.sshd_conf.parse(self.f_in['sshd_t'], quiet=True),
                                                    self.f_json['sshd_t'])

    def test_sshd_T_2(self):
        """
        Test 'sshd -T' with another sample
        """
        self.assertEqual(jc.parsers.sshd_conf.parse(self.f_in['sshd_t_2'], quiet=True),
                                                    self.f_json['sshd_t_2'])

    def test_sshd_config(self):
        """
        Test 'cat sshd_config'
        """
        self.assertEqual(jc.parsers.sshd_conf.parse(self.f_in['sshd_config'], quiet=True),
                                                    self.f_json['sshd_config'])

    def test_sshd_conf_match_case_insensitive(self):
        """
        Test 'sshd_conf' with lowercase and mixed case Match keywords
        """
        data = (
            'PermitRootLogin yes\n'
            'match User nobody\n'
            '    PermitRootLogin no\n'
            '    Banner none\n'
            'MATCH   ALL\n'
            'PasswordAuthentication yes\n'
            'Match user other\n'
            '    PasswordAuthentication no\n'
            'mAtCh\tAll\n'
            'X11Forwarding no\n'
        )
        expected = {
            'permitrootlogin': 'yes',
            'passwordauthentication': 'yes',
            'x11forwarding': 'no'
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_match_all_overrides_global(self):
        """
        Test 'sshd_conf' with keywords set in the global section and below
        Match all
        """
        data = (
            'PermitRootLogin no\n'
            'Ciphers +aes128-ctr\n'
            'CASignatureAlgorithms +ssh-ed25519\n'
            'DenyUsers frank\n'
            'AcceptEnv LANG\n'
            'UsePAM yes\n'
            'Port 22\n'
            'Match User backup\n'
            '    PermitRootLogin forced-commands-only\n'
            'Match all # site settings\n'
            '    PermitRootLogin yes\n'
            '    PermitRootLogin prohibit-password\n'
            '    CASignatureAlgorithms ssh-ed25519,rsa-sha2-512\n'
            '    DenyUsers trent\n'
            '    DenyUsers oscar\n'
            '    AcceptEnv FOO\n'
            '    AcceptEnv BAR\n'
            '    X11Forwarding yes\n'
            '    UsePAM no\n'
            '    Port 2222\n'
            'Match Group staff\n'
            '    DenyUsers dave\n'
            'Match all\n'
            '    PermitRootLogin no\n'
            '    DenyUsers victor\n'
        )
        expected = {
            'permitrootlogin': 'yes',
            'ciphers': ['aes128-ctr'],
            'ciphers_strategy': '+',
            'casignaturealgorithms': ['ssh-ed25519', 'rsa-sha2-512'],
            'denyusers': 'trent oscar victor',
            'acceptenv': ['FOO', 'BAR'],
            'usepam': 'yes',
            'port': [22, 2222],
            'x11forwarding': 'yes'
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_first_value_wins(self):
        """
        Test 'sshd_conf' with repeated keywords
        """
        data = (
            'Port 22\n'
            'PermitRootLogin yes\n'
            'PasswordAuthentication yes\n'
            'Ciphers +aes128-ctr\n'
            'Subsystem sftp /usr/lib/openssh/sftp-server\n'
            'AllowUsers alice bob\n'
            'AllowUsers carol\n'
            'DenyUsers dave\n'
            'AllowGroups staff\n'
            'DenyGroups guests\n'
            'DenyGroups temps\n'
            'Port 2222\n'
            'PermitRootLogin no\n'
            'PasswordAuthentication no\n'
            'Ciphers aes256-ctr\n'
            'Subsystem sftp internal-sftp\n'
            'HostKey /etc/ssh/ssh_host_rsa_key\n'
            'HostKey /etc/ssh/ssh_host_ed25519_key\n'
            'ListenAddress 0.0.0.0\n'
            'ListenAddress ::\n'
            'AcceptEnv LANG\n'
            'AcceptEnv LC_*\n'
        )
        expected = {
            'port': [22, 2222],
            'permitrootlogin': 'yes',
            'passwordauthentication': 'yes',
            'ciphers': ['aes128-ctr'],
            'ciphers_strategy': '+',
            'subsystem': 'sftp',
            'subsystem_list': [
                {'name': 'sftp', 'command': '/usr/lib/openssh/sftp-server'}
            ],
            'subsystem_command': '/usr/lib/openssh/sftp-server',
            'allowusers': 'alice bob carol',
            'denyusers': 'dave',
            'allowgroups': 'staff',
            'denygroups': 'guests temps',
            'hostkey': ['/etc/ssh/ssh_host_rsa_key', '/etc/ssh/ssh_host_ed25519_key'],
            'listenaddress': ['0.0.0.0', '::'],
            'acceptenv': ['LANG', 'LC_*']
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_sshd_T_repeated_lists(self):
        """
        Test 'sshd -T' output with one line per setenv, hostcertificate and
        subsystem value
        """
        data = (
            'hostcertificate /etc/ssh/ssh_host_rsa_key-cert.pub\n'
            'hostcertificate /etc/ssh/ssh_host_ed25519_key-cert.pub\n'
            'setenv LANG=C.UTF-8\n'
            'setenv TZ=UTC\n'
            'subsystem sftp internal-sftp\n'
            'subsystem shell /bin/bash -i\n'
            'subsystem sftp /usr/lib/openssh/sftp-server\n'
            'subsystem_list x y\n'
        )
        expected = {
            'hostcertificate': [
                '/etc/ssh/ssh_host_rsa_key-cert.pub',
                '/etc/ssh/ssh_host_ed25519_key-cert.pub'
            ],
            'setenv': ['LANG=C.UTF-8', 'TZ=UTC'],
            'subsystem': 'sftp',
            'subsystem_list': [
                {'name': 'sftp', 'command': 'internal-sftp'},
                {'name': 'shell', 'command': '/bin/bash -i'}
            ],
            'subsystem_command': 'internal-sftp'
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_match_all_subsystems(self):
        """
        Test 'sshd_conf' with Subsystem and SetEnv lines below Match all
        """
        data = (
            'Subsystem sftp /usr/lib/openssh/sftp-server\n'
            'Subsystem shell /bin/sh\n'
            'SetEnv A=1 "B=2 3"\n'
            'Match all\n'
            '    Subsystem sftp internal-sftp -l INFO\n'
            '    SetEnv C=4\n'
        )
        expected = {
            'subsystem': 'sftp',
            'subsystem_list': [
                {'name': 'sftp', 'command': 'internal-sftp -l INFO'}
            ],
            'setenv': ['C=4'],
            'subsystem_command': 'internal-sftp -l INFO'
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)
        self.assertEqual(
            jc.parsers.sshd_conf.parse(data.split('Match')[0], quiet=True)['setenv'],
            ['A=1', 'B=2 3']
        )

    def test_sshd_conf_keyword_aliases(self):
        """
        Test 'sshd_conf' uses the first value of an option that has several
        keywords, and keeps the keyword as written
        """
        data = (
            'PubkeyAcceptedKeyTypes +ssh-rsa\n'
            'PubkeyAcceptedAlgorithms ssh-ed25519\n'
            'TCPKeepAlive no\n'
            'KeepAlive yes\n'
            'HostbasedAcceptedAlgorithms ssh-ed25519\n'
            'Match all\n'
            '    HostbasedAcceptedKeyTypes rsa-sha2-512\n'
            '    HostbasedAcceptedAlgorithms rsa-sha2-256\n'
        )
        expected = {
            'pubkeyacceptedkeytypes': ['+ssh-rsa'],
            'tcpkeepalive': 'no',
            'hostbasedacceptedkeytypes': ['rsa-sha2-512']
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_sshd_T_challengeresponse(self):
        """
        Test 'sshd -T' output of OpenSSH before 8.7 keeps both
        kbdinteractiveauthentication and challengeresponseauthentication
        """
        data = (
            'kbdinteractiveauthentication no\n'
            'challengeresponseauthentication yes\n'
        )
        expected = {
            'kbdinteractiveauthentication': 'no',
            'challengeresponseauthentication': 'yes'
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_sshd_T_repeated_allow_deny(self):
        """
        Test 'sshd -T' output with one AllowUsers line per user
        """
        data = (
            'allowusers alice\n'
            'allowusers bob\n'
            'denygroups guests\n'
            'denygroups temps\n'
        )
        expected = {'allowusers': 'alice bob', 'denygroups': 'guests temps'}
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_time_and_size_suffixes(self):
        """
        Test 'sshd_conf' with time and size suffixes
        """
        data = (
            'LoginGraceTime 2m\n'
            'ClientAliveInterval 1h30m\n'
            'RekeyLimit 1G 1H\n'
        )
        expected = {
            'logingracetime': 120,
            'clientaliveinterval': 5400,
            'rekeylimit': 1073741824,
            'rekeylimit_time': 3600
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_time_formats(self):
        """
        Test 'sshd_conf' with each time qualifier, upper case qualifiers and invalid times
        """
        cases = [
            ('90', 90),
            ('0', 0),
            ('1s', 1),
            ('2m', 120),
            ('1h', 3600),
            ('1d', 86400),
            ('1w', 604800),
            ('1W2D3H4M5S', 604800 + 2 * 86400 + 3 * 3600 + 4 * 60 + 5),
            ('1m30s', 90),
            ('1h30', 3630),
            ('300 # keepalive', 300),
            ('1.5h', None),
            ('-1', None),
            ('2x', None),
            ('m', None),
            ('1m 30s', 60),
            ('99999999999w', None),
            ('9' * 5000, None)
        ]
        for value, seconds in cases:
            with self.subTest(value=value):
                result = jc.parsers.sshd_conf.parse('LoginGraceTime ' + value, quiet=True)
                self.assertEqual(result, {'logingracetime': seconds})

    def test_sshd_conf_rekeylimit_formats(self):
        """
        Test 'sshd_conf' with RekeyLimit sizes and times
        """
        cases = [
            ('0 0', 0, 0),
            ('4096', 4096, None),
            ('1K', 1024, None),
            ('2m 10m', 2097152, 600),
            ('1g 1d', 1073741824, 86400),
            ('1.5G', 1610612736, None),
            ('default none', None, None),
            ('1GB 1h', None, 3600),
            ('1G 1.5h', 1073741824, None)
        ]
        for value, size, seconds in cases:
            with self.subTest(value=value):
                result = jc.parsers.sshd_conf.parse('RekeyLimit ' + value, quiet=True)
                expected = {'rekeylimit': size}
                if seconds is not None or ' ' in value:
                    expected['rekeylimit_time'] = seconds
                self.assertEqual(result, expected)

    def test_sshd_conf_time_suffixes_raw(self):
        """
        Test 'sshd_conf' raw output keeps time and size strings
        """
        data = 'LoginGraceTime 2m\nRekeyLimit 1G 1h\n'
        expected = {'logingracetime': '2m', 'rekeylimit': '1G 1h'}
        self.assertEqual(jc.parsers.sshd_conf.parse(data, raw=True, quiet=True), expected)

    def test_sshd_conf_equals_quotes_and_comments(self):
        """
        Test 'sshd_conf' with '=' separators, quoted arguments and comments
        after the arguments
        """
        data = (
            'PermitRootLogin=yes\n'
            'PermitRootLogin no\n'
            'PasswordAuthentication = "no"\n'
            'AuthorizedKeysFile = /x "/y z" # two files\n'
            'MaxAuthTries 3 # was 10\n'
            'MaxSessions 500 # was 10-20\n'
            'Port 22 # was 2222\n'
            'AllowUsers "alice bob" carol # one more\n'
            'AcceptEnv LANG SECRET\n'
            'Subsystem sftp /bin/sh -c "exec sftp-server" # quoted\n'
            'ForceCommand /bin/run "a b" # kept\n'
            'Banner "/etc/issue\n'
            'X11Forwarding yes \t\n'
            'Match all # everyone\n'
            'UseDNS no\n'
        )
        expected = {
            'permitrootlogin': 'yes',
            'passwordauthentication': 'no',
            'authorizedkeysfile': ['/x', '/y z'],
            'maxauthtries': 3,
            'maxsessions': 500,
            'port': [22],
            'allowusers': '"alice bob" carol',
            'acceptenv': ['LANG SECRET'],
            'subsystem': 'sftp',
            'subsystem_list': [
                {'name': 'sftp', 'command': '/bin/sh -c "exec sftp-server"'}
            ],
            'subsystem_command': '/bin/sh -c "exec sftp-server"',
            'forcecommand': '/bin/run "a b" # kept',
            'x11forwarding': 'yes',
            'usedns': 'no'
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_integer_values(self):
        """
        Test 'sshd_conf' converts integers only when the whole value is a
        number
        """
        data = (
            'Port 22x\n'
            'Port pop3\n'
            'Port 2222\n'
            'MaxSessions 1,0\n'
            'MaxAuthTries -3\n'
            'ClientAliveCountMax 3\n'
            'MaxStartups 10:3x:100\n'
            'X11DisplayOffset ten\n'
        )
        expected = {
            'port': [None, None, 2222],
            'maxsessions': None,
            'maxauthtries': None,
            'clientalivecountmax': 3,
            'maxstartups': 10,
            'maxstartups_rate': None,
            'maxstartups_full': 100,
            'x11displayoffset': None
        }
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), expected)

    def test_sshd_conf_keyword_without_value(self):
        """
        Test 'sshd_conf' with lines that have only one word
        """
        data = 'Port\nBanner\nPermitRootLogin no\nAllowUsers\n'
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), {'permitrootlogin': 'no'})

    def test_sshd_conf_non_ascii_keyword(self):
        """
        Test 'sshd_conf' lower-cases ASCII letters only, so a keyword with
        U+212A (Kelvin sign) is not the same as a real keyword
        """
        data = 'KbdInteractiveAuthentication no\n\u212abdInteractiveAuthentication yes\nMatch User \u212aim\n    PermitRootLogin yes\nMatch All\n'
        self.assertEqual(jc.parsers.sshd_conf.parse(data, quiet=True), {
            'kbdinteractiveauthentication': 'no',
            '\u212abdinteractiveauthentication': 'yes'
        })


if __name__ == '__main__':
    unittest.main()
