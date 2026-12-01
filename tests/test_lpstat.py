import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc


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
                    {'printer': 'All_Printers', 'members': ['Lab_Printer', 'Front_Desk']}
                ]
            },
            'device for Office_Printer: ipp://127.0.0.1:631/ipp/print\n': {
                'printers': [
                    {'printer': 'Office_Printer', 'device': 'ipp://127.0.0.1:631/ipp/print'}
                ]
            },
            'Office_Printer accepting requests since Sun Nov 29 21:15:02 2026\n': {
                'printers': [
                    {
                        'printer': 'Office_Printer',
                        'accepting': True,
                        'accepting_requests_since': 'Sun Nov 29 21:15:02 2026',
                        'accepting_requests_since_epoch': 1796015702
                    }
                ]
            },
            'Basement not accepting requests since Sun Nov 29 21:15:02 2026 -\n\tMoving to the new office\n': {
                'printers': [
                    {
                        'printer': 'Basement',
                        'accepting': False,
                        'accepting_requests_since': 'Sun Nov 29 21:15:02 2026',
                        'accepting_requests_since_epoch': 1796015702,
                        'reasons': ['Moving to the new office']
                    }
                ]
            },
            'printer Office_Printer is idle.  enabled since Sun Nov 29 21:15:02 2026\n': {
                'printers': [
                    {
                        'printer': 'Office_Printer',
                        'status': 'idle',
                        'enabled_since': 'Sun Nov 29 21:15:02 2026',
                        'enabled_since_epoch': 1796015702
                    }
                ]
            },
            'printer Office_Printer now printing Office_Printer-1.  enabled since Sun Nov 29 21:15:02 2026\n': {
                'printers': [
                    {
                        'printer': 'Office_Printer',
                        'status': 'printing',
                        'printing_job': 'Office_Printer-1',
                        'enabled_since': 'Sun Nov 29 21:15:02 2026',
                        'enabled_since_epoch': 1796015702
                    }
                ]
            },
            'printer Front_Desk disabled since Sun Nov 29 21:15:02 2026 -\n\tOut of toner\n': {
                'printers': [
                    {
                        'printer': 'Front_Desk',
                        'status': 'disabled',
                        'disabled_since': 'Sun Nov 29 21:15:02 2026',
                        'disabled_since_epoch': 1796015702,
                        'reasons': ['Out of toner']
                    }
                ]
            },
            'Lab_Printer-1           root              1024   Sun Nov 29 21:15:02 2026\n': {
                'jobs': [
                    {
                        'job': 'Lab_Printer-1',
                        'printer': 'Lab_Printer',
                        'user': 'root',
                        'size': 1024,
                        'submitted': 'Sun Nov 29 21:15:02 2026',
                        'submitted_epoch': 1796015702
                    }
                ]
            }
        }

        for data, expected in cases.items():
            with self.subTest(data=data):
                self.assertEqual(jc.parse('lpstat', data, quiet=True), expected)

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
                    'accepting': 'accepting',
                    'accepting_requests_since': 'Sun Nov 29 21:15:02 2026'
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


if __name__ == '__main__':
    unittest.main()
