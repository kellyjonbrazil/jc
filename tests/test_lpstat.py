import contextlib
import io
import os
import sys
import time
import unittest
from unittest import mock
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
NOV29_EPOCH = 1796015702
DEC22_EPOCH = 1797926823

PRINTER_KEYS = [
    'printer',
    'members',
    'device',
    'accepting',
    'accepting_requests_since',
    'accepting_requests_since_epoch',
    'status',
    'printing_job',
    'enabled_since',
    'enabled_since_epoch',
    'disabled_since',
    'disabled_since_epoch',
    'reasons'
]

JOB_KEYS = [
    'job',
    'printer',
    'user',
    'size',
    'submitted',
    'submitted_epoch'
]


def _read_fixture(name):
    with open(os.path.join(THIS_DIR, 'fixtures', 'generic', name), 'r', encoding='utf-8') as f:
        return f.read()


def _printer(name, **fields):
    """Return an expected printer entry with every schema key present."""
    printer = {
        'printer': name,
        'members': [],
        'device': None,
        'accepting': None,
        'accepting_requests_since': None,
        'accepting_requests_since_epoch': None,
        'status': None,
        'printing_job': None,
        'enabled_since': None,
        'enabled_since_epoch': None,
        'disabled_since': None,
        'disabled_since_epoch': None,
        'reasons': []
    }
    printer.update(fields)
    return printer


def _job(job, printer, user, size, submitted, submitted_epoch):
    """Return an expected job entry with every schema key present."""
    return {
        'job': job,
        'printer': printer,
        'user': user,
        'size': size,
        'submitted': submitted,
        'submitted_epoch': submitted_epoch
    }


def _output(**kwargs):
    """Processed output with empty lists for what lpstat did not print."""
    return dict({'printers': [], 'jobs': []}, **kwargs)


class MyTests(unittest.TestCase):

    def test_lpstat_nodata(self):
        """
        Test 'lpstat' with no data
        """
        test_utils.run_no_data(self, __file__, {})

    def test_lpstat_all_fixtures(self):
        """
        Test 'lpstat' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_lpstat_parser_order(self):
        """
        Test 'lpstat' is registered before 'ls' in the parser registry
        """
        self.assertLess(jc.lib.parsers.index('lpstat'), jc.lib.parsers.index('ls'))

    def test_lpstat_individual_options(self):
        """
        Test 'lpstat' with output from the individual information options
        """
        cases = {
            'scheduler is running\n': {
                'scheduler_running': True
            },
            'scheduler is not running\n': {
                'scheduler_running': False
            },
            'system default destination: Office_Printer\n': {
                'default_destination': 'Office_Printer'
            },
            'no system default destination\n': {
                'default_destination': None
            },
            'members of class All_Printers:\n\tLab_Printer\n\tFront_Desk\n': {
                'printers': [
                    _printer('All_Printers', members=['Lab_Printer', 'Front_Desk'])
                ]
            },
            'device for Office_Printer: ipp://127.0.0.1:631/ipp/print\n': {
                'printers': [
                    _printer('Office_Printer', device='ipp://127.0.0.1:631/ipp/print')
                ]
            },
            'Office_Printer accepting requests since Sun Nov 29 21:15:02 2026\n': {
                'printers': [
                    _printer(
                        'Office_Printer',
                        accepting=True,
                        accepting_requests_since='Sun Nov 29 21:15:02 2026',
                        accepting_requests_since_epoch=NOV29_EPOCH
                    )
                ]
            },
            'Basement not accepting requests since Sun Nov 29 21:15:02 2026 -\n\tMoving to the new office\n': {
                'printers': [
                    _printer(
                        'Basement',
                        accepting=False,
                        accepting_requests_since='Sun Nov 29 21:15:02 2026',
                        accepting_requests_since_epoch=NOV29_EPOCH,
                        reasons=['Moving to the new office']
                    )
                ]
            },
            'printer Office_Printer is idle.  enabled since Sun Nov 29 21:15:02 2026\n': {
                'printers': [
                    _printer(
                        'Office_Printer',
                        status='idle',
                        enabled_since='Sun Nov 29 21:15:02 2026',
                        enabled_since_epoch=NOV29_EPOCH
                    )
                ]
            },
            'printer Office_Printer now printing Office_Printer-1.  enabled since Sun Nov 29 21:15:02 2026\n': {
                'printers': [
                    _printer(
                        'Office_Printer',
                        status='printing',
                        printing_job='Office_Printer-1',
                        enabled_since='Sun Nov 29 21:15:02 2026',
                        enabled_since_epoch=NOV29_EPOCH
                    )
                ]
            },
            'printer Front_Desk disabled since Sun Nov 29 21:15:02 2026 -\n\tOut of toner\n': {
                'printers': [
                    _printer(
                        'Front_Desk',
                        status='disabled',
                        disabled_since='Sun Nov 29 21:15:02 2026',
                        disabled_since_epoch=NOV29_EPOCH,
                        reasons=['Out of toner']
                    )
                ]
            },
            'Lab_Printer-1           root              1024   Sun Nov 29 21:15:02 2026\n': {
                'jobs': [
                    _job(
                        'Lab_Printer-1',
                        'Lab_Printer',
                        'root',
                        1024,
                        'Sun Nov 29 21:15:02 2026',
                        NOV29_EPOCH
                    )
                ]
            }
        }

        for data, expected in cases.items():
            with self.subTest(data=data):
                self.assertEqual(jc.parse('lpstat', data, quiet=True), _output(**expected))

    def test_lpstat_no_jobs(self):
        """
        Test 'lpstat -t' without queued jobs has an empty jobs list
        """
        data = (
            'scheduler is running\n'
            'system default destination: Lab_Printer\n'
            'printer Lab_Printer is idle.  enabled since Sun Nov 29 21:15:02 2026\n'
        )
        for raw in (False, True):
            with self.subTest(raw=raw):
                result = jc.parse('lpstat', data, raw=raw, quiet=True)
                self.assertEqual(len(result['printers']), 1)
                self.assertEqual(result['jobs'], [])

    def test_lpstat_job_user_with_spaces(self):
        """
        Test job lines with requesting user names that contain spaces
        """
        cases = (
            (
                'Lab_Printer-2           eve 999999        1024   Tue Dec 22 00:07:03 2026\n',
                _job(
                    'Lab_Printer-2',
                    'Lab_Printer',
                    'eve 999999',
                    1024,
                    'Tue Dec 22 00:07:03 2026',
                    DEC22_EPOCH
                )
            ),
            (
                'Lab_Printer-3           root 5            1024   Tue Dec 22 00:07:03 2026\n',
                _job(
                    'Lab_Printer-3',
                    'Lab_Printer',
                    'root 5',
                    1024,
                    'Tue Dec 22 00:07:03 2026',
                    DEC22_EPOCH
                )
            ),
            (
                'Lab_Printer-2           eve 999999        1024   Tue 22 Dec 2026 12:07:03 AM PST\n',
                _job(
                    'Lab_Printer-2',
                    'Lab_Printer',
                    'eve 999999',
                    1024,
                    'Tue 22 Dec 2026 12:07:03 AM PST',
                    DEC22_EPOCH
                )
            )
        )

        for data, expected in cases:
            with self.subTest(data=data):
                self.assertEqual(jc.parse('lpstat', data, quiet=True), _output(jobs=[expected]))

    def test_lpstat_schema_keys(self):
        """
        Test every printer and job includes every schema key with null/[] defaults
        """
        result = jc.parse('lpstat', _read_fixture('lpstat--t-C.out'), quiet=True)

        self.assertEqual(
            [printer['printer'] for printer in result['printers']],
            ['All_Printers', 'Basement', 'Front_Desk', 'Lab_Printer', 'Office_Printer']
        )
        for printer in result['printers']:
            with self.subTest(printer=printer['printer']):
                self.assertEqual(list(printer.keys()), PRINTER_KEYS)
                self.assertIsInstance(printer['members'], list)
                self.assertIsInstance(printer['reasons'], list)

        for job in result['jobs']:
            with self.subTest(job=job['job']):
                self.assertEqual(list(job.keys()), JOB_KEYS)

        printers = {printer['printer']: printer for printer in result['printers']}
        all_printers = printers['All_Printers']
        self.assertEqual(all_printers['members'], ['Lab_Printer', 'Front_Desk'])
        self.assertEqual(all_printers['reasons'], [])
        self.assertIsNone(all_printers['printing_job'])
        self.assertIsNone(all_printers['disabled_since'])
        self.assertIsNone(all_printers['disabled_since_epoch'])
        self.assertEqual(printers['Office_Printer']['printing_job'], 'Office_Printer-4')
        self.assertIsNone(printers['Office_Printer']['disabled_since'])
        self.assertEqual(
            printers['Office_Printer']['reasons'],
            ['The printer may not exist or is unavailable at this time.']
        )

        self.assertEqual(
            jc.parse('lpstat', 'device for Foo: file:///dev/null\n', quiet=True),
            _output(printers=[_printer('Foo', device='file:///dev/null')])
        )

        self.assertEqual(
            jc.parse('lpstat', 'device for Foo: file:///dev/null\n', raw=True, quiet=True),
            {
                'printers': [
                    {
                        'printer': 'Foo',
                        'members': [],
                        'device': 'file:///dev/null',
                        'accepting': None,
                        'accepting_requests_since': None,
                        'status': None,
                        'printing_job': None,
                        'enabled_since': None,
                        'disabled_since': None,
                        'reasons': []
                    }
                ],
                'jobs': []
            }
        )

    def test_lpstat_raw(self):
        """
        Test 'lpstat' raw output keeps the strings from the command output
        """
        data = (
            'scheduler is running\n'
            'system default destination: Office_Printer\n'
            'Office_Printer accepting requests since Sun Nov 29 21:15:02 2026\n'
            'Office_Printer-1           root              1024   Sun Nov 29 21:15:02 2026\n'
        )
        expected = {
            'scheduler_running': 'running',
            'default_destination': 'Office_Printer',
            'printers': [
                {
                    'printer': 'Office_Printer',
                    'members': [],
                    'device': None,
                    'accepting': 'accepting',
                    'accepting_requests_since': 'Sun Nov 29 21:15:02 2026',
                    'status': None,
                    'printing_job': None,
                    'enabled_since': None,
                    'disabled_since': None,
                    'reasons': []
                }
            ],
            'jobs': [
                {
                    'job': 'Office_Printer-1',
                    'printer': 'Office_Printer',
                    'user': 'root',
                    'size': '1024',
                    'submitted': 'Sun Nov 29 21:15:02 2026'
                }
            ]
        }
        self.assertEqual(jc.parse('lpstat', data, raw=True, quiet=True), expected)

    def test_lpstat_skipped_lines_warning(self):
        """
        Test unrecognized lines are skipped with a warning unless quiet is set
        """
        cases = (
            (
                'Drucker Foo ist im Leerlauf.\n',
                {},
                'jc:  Warning - Skipping unrecognized line: Drucker Foo ist im Leerlauf.\n'
            ),
            (
                '\tAlerts: paused\n',
                {},
                'jc:  Warning - Skipping unrecognized line: Alerts: paused\n'
            ),
            (
                'printer Foo is idle.  enabled since Sun Nov 29 21:15:02 2026\n'
                '\tDescription: Foo\n'
                '\tMake and Model: Bar\n',
                {
                    'printers': [
                        _printer(
                            'Foo',
                            status='idle',
                            enabled_since='Sun Nov 29 21:15:02 2026',
                            enabled_since_epoch=NOV29_EPOCH
                        )
                    ]
                },
                'jc:  Warning - Skipping unrecognized line: Description: Foo\n'
                'jc:  Warning - Skipping unrecognized line: Make and Model: Bar\n'
            )
        )

        for data, printed, warnings in cases:
            expected = _output(**printed)
            with self.subTest(data=data):
                stderr = io.StringIO()
                with mock.patch('shutil.get_terminal_size', return_value=os.terminal_size((500, 24))), \
                     contextlib.redirect_stderr(stderr):
                    self.assertEqual(jc.parse('lpstat', data), expected)
                self.assertEqual(stderr.getvalue(), warnings)

                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(jc.parse('lpstat', data, quiet=True), expected)
                self.assertEqual(stderr.getvalue(), '')

    def test_lpstat_valid_output_has_no_warnings(self):
        """
        Test the real captures parse without warnings
        """
        for name in ('lpstat--t-C.out', 'lpstat--t-en_US.out', 'lpstat--t-not-running.out'):
            with self.subTest(fixture=name):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    result = jc.parse('lpstat', _read_fixture(name))
                self.assertEqual(stderr.getvalue(), '')
                self.assertTrue(result)

    def test_lpstat_long_details_are_not_reasons(self):
        """
        Test 'lpstat -l -p', which prints the printer details after the reason
        """
        data = (
            'printer Lab_Printer disabled since Wed Dec 23 17:09:51 2026 -\n'
            '\tPaused\n'
            '\tForm mounted:\n'
            '\tContent types: any\n'
            '\tPrinter types: unknown\n'
            '\tDescription: Lab printer\n'
            '\tAlerts: paused\n'
            '\tUsers allowed:\n'
            '\t\t(all)\n'
            'printer Office_Printer is idle.  enabled since Wed Dec 23 17:09:51 2026\n'
            '\tForm mounted:\n'
            '\tContent types: any\n'
        )
        result = jc.parse('lpstat', data, quiet=True)
        self.assertEqual(
            [(x['printer'], x['reasons']) for x in result['printers']],
            [('Lab_Printer', ['Paused']), ('Office_Printer', [])]
        )

    def test_lpstat_reasons_deduplicated(self):
        """
        Test repeated reason lines are collected once, keeping their order
        """
        reasons = ['Reason {}'.format(i) for i in range(30000)]
        lines = ['printer Foo disabled since Sun Nov 29 21:15:02 2026 -']
        lines.extend('\t' + reason for reason in reasons)
        lines.extend('\t' + reason for reason in reasons)
        data = '\n'.join(lines) + '\n'

        start = time.monotonic()
        result = jc.parse('lpstat', data, quiet=True)
        elapsed = time.monotonic() - start

        self.assertEqual(result['printers'][0]['reasons'], reasons)
        self.assertLess(elapsed, 2.0)

    def test_lpstat_long_lines(self):
        """
        Test very long job and unrecognized lines parse in linear time
        """
        user = 'eve ' + '999999 ' * 19999 + '999999'
        padding = ' ' * 100000
        data = 'Lab_Printer-9' + padding + user + padding + '1024   Tue Dec 22 00:07:03 2026\n'

        start = time.monotonic()
        result = jc.parse('lpstat', data, quiet=True)
        elapsed = time.monotonic() - start

        self.assertEqual(result['jobs'][0]['user'], user)
        self.assertEqual(result['jobs'][0]['size'], 1024)
        self.assertEqual(result['jobs'][0]['submitted_epoch'], DEC22_EPOCH)
        self.assertLess(elapsed, 2.0)

        start = time.monotonic()
        self.assertEqual(jc.parse('lpstat', 'not a real line ' * 20000, quiet=True), _output())
        self.assertLess(time.monotonic() - start, 2.0)


if __name__ == '__main__':
    unittest.main()
