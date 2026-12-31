import os
import json
import unittest
import jc.parsers.systemctl

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/systemctl.out'), 'r', encoding='utf-8') as f:
        centos_7_7_systemctl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/systemctl.json'), 'r', encoding='utf-8') as f:
        centos_7_7_systemctl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/systemctl.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_systemctl_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/systemctl-description-load.out'), 'r', encoding='utf-8') as f:
        generic_systemctl_description_load = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/systemctl-description-load.json'), 'r', encoding='utf-8') as f:
        generic_systemctl_description_load_json = json.loads(f.read())

    def test_systemctl_line_separators(self):
        """
        Test 'systemctl' with line-break characters other than LF in a unit description
        """
        data = '  UNIT                                LOAD      ACTIVE   SUB       DESCRIPTION\n  dev-cdrom.device                    loaded    active   plugged   Drive a\rb\x0bc\x0cd\x1ce\x1df\x1eg CDROM\n  sshd.service                        loaded    active   running   OpenSSH\n'
        result = jc.parsers.systemctl.parse(data, quiet=True)
        self.assertEqual(result[0]['description'], 'Drive a\rb\x0bc\x0cd\x1ce\x1df\x1eg CDROM')
        self.assertEqual(result[1]['unit'], 'sshd.service')

    def test_systemctl_legend_footer(self):
        """
        Test 'systemctl --failed' with the 'Legend:' footer of newer systemd
        """
        data = (
            '  UNIT                      LOAD   ACTIVE SUB    DESCRIPTION\n'
            '\u25cf logrotate.service         loaded failed failed Rotate log files\n'
            '\n'
            'Legend: LOAD   \u2192 Reflects whether the unit definition was properly loaded.\n'
            '        ACTIVE \u2192 The high-level unit activation state, i.e. generalization of SUB.\n'
            '        SUB    \u2192 The low-level unit activation state, values depend on unit type.\n'
            '\n'
            '1 loaded units listed.\n'
        )
        self.assertEqual(jc.parsers.systemctl.parse(data, quiet=True), [{
            'unit': 'logrotate.service', 'load': 'loaded', 'active': 'failed',
            'sub': 'failed', 'job': None, 'description': 'Rotate log files'
        }])

    def test_systemctl_no_units_listed(self):
        """
        Test 'systemctl --failed' with no failed units
        """
        data = (
            '  UNIT LOAD ACTIVE SUB DESCRIPTION\n'
            '\n'
            '0 loaded units listed.\n'
        )
        self.assertEqual(jc.parsers.systemctl.parse(data, quiet=True), [])

    def test_systemctl_no_units_and_no_header(self):
        """
        Test 'systemctl --failed' with no failed units on systemd 237 and older,
        which print no header (written after the source of systemd 237)
        """
        data = (
            '0 loaded units listed. Pass --all to see loaded but inactive units, too.\n'
            "To show all installed unit files use 'systemctl list-unit-files'.\n"
        )
        self.assertEqual(jc.parsers.systemctl.parse(data, quiet=True), [])

    def test_systemctl_nodata(self):
        """
        Test 'systemctl' with no data
        """
        self.assertEqual(jc.parsers.systemctl.parse('', quiet=True), [])

    def test_systemctl_centos_7_7(self):
        """
        Test 'systemctl -a' on Centos 7.7
        """
        self.assertEqual(jc.parsers.systemctl.parse(self.centos_7_7_systemctl, quiet=True), self.centos_7_7_systemctl_json)

    def test_systemctl_ubuntu_18_4(self):
        """
        Test 'systemctl -a' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.systemctl.parse(self.ubuntu_18_4_systemctl, quiet=True), self.ubuntu_18_4_systemctl_json)

    def test_systemctl_description_load(self):
        """
        Test 'systemctl' with a unit description that contains the legend text
        """
        self.assertEqual(jc.parsers.systemctl.parse(self.generic_systemctl_description_load, quiet=True), self.generic_systemctl_description_load_json)

    def test_systemctl_markers_and_non_ascii(self):
        """
        Test 'systemctl' with the '*' marker of non-UTF-8 locales, the bullet
        marker and non-ASCII text in descriptions
        """
        data = (
            '  UNIT              LOAD      ACTIVE   SUB     DESCRIPTION\n'
            '  cron.service      loaded    active   running Caf\u00e9 \u30d0\u30c3\u30af\u30a2\u30c3\u30d7\n'
            '* auditd.service    loaded    failed   failed  Audit\u00a0Daemon Service\n'
            '\u25cf fwd.service      not-found inactive dead    fwd.service\n'
            '\n'
            '3 loaded units listed.\n'
        )
        expected = [
            {'unit': 'cron.service', 'load': 'loaded', 'active': 'active', 'sub': 'running', 'job': None, 'description': 'Caf\u00e9 \u30d0\u30c3\u30af\u30a2\u30c3\u30d7'},
            {'unit': 'auditd.service', 'load': 'loaded', 'active': 'failed', 'sub': 'failed', 'job': None, 'description': 'Audit\u00a0Daemon Service'},
            {'unit': 'fwd.service', 'load': 'not-found', 'active': 'inactive', 'sub': 'dead', 'job': None, 'description': 'fwd.service'}
        ]
        self.assertEqual(jc.parsers.systemctl.parse(data, quiet=True), expected)

    def test_systemctl_pending_job(self):
        """
        Test 'systemctl' (systemd 255) while a unit has a pending job, which
        adds a JOB column that is blank for the other units
        """
        data = (
            '  UNIT                LOAD      ACTIVE     SUB     JOB   DESCRIPTION\n'
            '  dbus.service        loaded    active     running       D-Bus User Message Bus\n'
            '\u25cf docker.service      not-found inactive   dead          docker.service\n'
            '  example-job.service loaded    activating start   start Example job\n'
            '  basic.target        loaded    active     active        Basic System\n'
            '\n'
            '4 loaded units listed.\n'
        )
        expected = [
            {'unit': 'dbus.service', 'load': 'loaded', 'active': 'active', 'sub': 'running', 'job': None, 'description': 'D-Bus User Message Bus'},
            {'unit': 'docker.service', 'load': 'not-found', 'active': 'inactive', 'sub': 'dead', 'job': None, 'description': 'docker.service'},
            {'unit': 'example-job.service', 'load': 'loaded', 'active': 'activating', 'sub': 'start', 'job': 'start', 'description': 'Example job'},
            {'unit': 'basic.target', 'load': 'loaded', 'active': 'active', 'sub': 'active', 'job': None, 'description': 'Basic System'}
        ]
        self.assertEqual(jc.parsers.systemctl.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
