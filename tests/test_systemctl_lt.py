import os
import sys
import unittest
import jc.parsers.systemctl
import jc.parsers.systemctl_lt
from jc.exceptions import ParseError
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()


class MyTests(unittest.TestCase):

    def test_systemctl_lt_nodata(self):
        """
        Test 'systemctl list-timers' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_systemctl_lt_all_fixtures(self):
        """
        Test 'systemctl list-timers' with various fixtures (systemd 245, 249,
        255, and 259)
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_systemctl_lt_raw(self):
        """
        Test 'systemctl list-timers' with raw output, which keeps the text of
        empty columns
        """
        data = (
            'NEXT LEFT LAST PASSED UNIT         ACTIVATES\n'
            '-       - -         - fstrim.timer fstrim.service\n'
            '\n'
            '1 timers listed.\n'
        )
        expected = [
            {'next': '-', 'left': '-', 'last': '-', 'passed': '-', 'unit': 'fstrim.timer', 'activates': 'fstrim.service'}
        ]
        self.assertEqual(jc.parsers.systemctl_lt.parse(data, raw=True, quiet=True), expected)

    def test_systemctl_lt_time_spans(self):
        """
        Test 'systemctl list-timers' with all the units of time spans
        """
        spans = [
            '1 year 2 months left', '2 years 0 months left', '1 month 3 days left',
            '3 weeks 0 days', '1 week 6 days', '1 day 2h', '23h', '1h 5min left',
            '4min 59s', '59s', '1.234s', '999ms', '12us', '0', 'now', '3s ago'
        ]
        for span in spans:
            with self.subTest(span=span):
                data = (
                    'NEXT LEFT LAST PASSED UNIT ACTIVATES\n'
                    f'Thu 2026-12-31 03:46:19 UTC {span} Wed 2026-12-09 07:42:51 UTC {span} a.timer a.service\n'
                )
                result = jc.parsers.systemctl_lt.parse(data, quiet=True)
                self.assertEqual(
                    [(x['left'], x['passed'], x['unit'], x['activates']) for x in result],
                    [(span, span, 'a.timer', 'a.service')]
                )

    def test_systemctl_lt_time_span_next_to_empty_column(self):
        """
        Test 'systemctl list-timers' with one space between a time span of
        several words and an empty column
        """
        data = (
            'NEXT                            LEFT LAST                         PASSED UNIT    ACTIVATES\n'
            'Thu 2026-12-31 03:46:19 UTC 2h 43min -                                 - a.timer a.service\n'
            '-                                  - Wed 2026-12-09 07:42:51 UTC 3 weeks 0 days ago b.timer b.service\n'
            'Thu 2026-12-31 03:46:19 UTC 1 month 3 days left n/a n/a c.timer c.service\n'
        )
        self.assertEqual(
            [tuple(x[k] for k in ('left', 'last', 'passed', 'unit')) for x in jc.parsers.systemctl_lt.parse(data, quiet=True)],
            [
                ('2h 43min', None, None, 'a.timer'),
                (None, 'Wed 2026-12-09 07:42:51 UTC', '3 weeks 0 days ago', 'b.timer'),
                ('1 month 3 days left', None, None, 'c.timer')
            ]
        )

    def test_systemctl_no_header(self):
        """
        Test `systemctl list-timers` and `systemctl` with nothing to list on
        older systemd versions, which print no header
        """
        self.assertEqual(
            jc.parsers.systemctl_lt.parse(
                '0 timers listed.\nPass --all to see loaded but inactive timers, too.\n', quiet=True),
            []
        )
        self.assertEqual(
            jc.parsers.systemctl.parse(
                '0 loaded units listed. Pass --all to see loaded but inactive units, too.\n'
                "To show all installed unit files use 'systemctl list-unit-files'.\n", quiet=True),
            []
        )

    def test_systemctl_lt_timezones(self):
        """
        Test 'systemctl list-timers' with local timezones, which only have
        naive timestamps
        """
        naive = 1798717579    # in America/Los_Angeles
        for tz, utc in (('UTC', 1798688779), ('GMT', 1798688779), ('PST', None), ('IST', None), ('-03', None), ('+0545', None)):
            with self.subTest(tz=tz):
                data = f'Thu 2026-12-31 03:46:19 {tz} 2h 30min left n/a n/a a.timer a.service\n'
                result = jc.parsers.systemctl_lt.parse(data, quiet=True)
                self.assertEqual(
                    [(x['next'], x['next_epoch'], x['next_epoch_utc'], x['last_epoch']) for x in result],
                    [(f'Thu 2026-12-31 03:46:19 {tz}', naive, utc, None)]
                )

    def test_systemctl_lt_other_table(self):
        """
        Test 'systemctl list-timers' with the output of `systemctl`
        """
        data = (
            '  UNIT         LOAD   ACTIVE SUB     DESCRIPTION\n'
            '  dbus.service loaded active running D-Bus System Message Bus\n'
        )
        with self.assertRaises(ParseError):
            jc.parsers.systemctl_lt.parse(data, quiet=True)

    def test_systemctl_with_list_timers(self):
        """
        Test the `systemctl` parser with the output of `list-timers`, which
        previously gave values from the wrong columns
        """
        with open('tests/fixtures/ubuntu-26.04/systemctl_lt--all.out', encoding='utf-8') as f:
            data = f.read()

        with self.assertRaisesRegex(ParseError, 'systemctl-lt'):
            jc.parsers.systemctl.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
