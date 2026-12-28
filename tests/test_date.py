import os
import sys
import json
import time
import unittest
from datetime import datetime
from unittest import mock
import jc.parsers.date
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/date.out'), 'r', encoding='utf-8') as f:
        generic_date = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/date-before-midnight.out'), 'r', encoding='utf-8') as f:
        generic_date_before_midnight = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/date-after-midnight.out'), 'r', encoding='utf-8') as f:
        generic_date_after_midnight = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/date.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_04_date = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/date2.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_04_date2 = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/date.json'), 'r', encoding='utf-8') as f:
        generic_date_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/date-before-midnight.json'), 'r', encoding='utf-8') as f:
        generic_date_before_midnight_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/date-after-midnight.json'), 'r', encoding='utf-8') as f:
        generic_date_after_midnight_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/date.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_04_date_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.04/date2.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_04_date2_json = json.loads(f.read())


    def test_date_nodata(self):
        """
        Test 'date' with no data
        """
        self.assertEqual(jc.parsers.date.parse('', quiet=True), {})

    def test_date(self):
        """
        Test 'date'
        """
        self.assertEqual(jc.parsers.date.parse(self.generic_date, quiet=True), self.generic_date_json)

    def test_date_before_midnight(self):
        """
        Test 'date' 24-hour conversion just before midnight
        """
        self.assertEqual(jc.parsers.date.parse(self.generic_date_before_midnight, quiet=True), self.generic_date_before_midnight_json)

    def test_date_after_midnight(self):
        """
        Test 'date' 24-hour conversion just after midnight
        """
        self.assertEqual(jc.parsers.date.parse(self.generic_date_after_midnight, quiet=True), self.generic_date_after_midnight_json)

    def test_date_am_ubuntu_20_04(self):
        """
        Test 'date' on Ubuntu 20.4 with LANG=en_US.UTF-8 (uses 12-hour clock) with AM time
        """
        self.assertEqual(jc.parsers.date.parse(self.ubuntu_20_04_date, quiet=True), self.ubuntu_20_04_date_json)

    def test_date_pm_ubuntu_20_04(self):
        """
        Test 'date' on Ubuntu 20.4 with LANG=en_US.UTF-8 (uses 12-hour clock) with PM time
        """
        self.assertEqual(jc.parsers.date.parse(self.ubuntu_20_04_date2, quiet=True), self.ubuntu_20_04_date2_json)

    @unittest.skipIf(
        sys.platform == 'win32',
        'Windows timestamp() does not support these epoch boundary dates'
    )
    def test_date_utc_epoch_zero(self):
        result = jc.parsers.date.parse(
            'Thu Jan  1 00:00:00 UTC 1970', quiet=True
        )
        self.assertEqual(result['epoch_utc'], 0)
        self.assertTrue(result['timezone_aware'])
        self.assertEqual(result['iso'], '1970-01-01T00:00:00+00:00')

    @unittest.skipIf(
        sys.platform == 'win32',
        'Windows timestamp() does not support these epoch boundary dates'
    )
    def test_date_local_epoch_zero(self):
        local_epoch = datetime.fromtimestamp(0)
        result = jc.parsers.date.parse(
            local_epoch.strftime('%a %b %d %H:%M:%S %Y'), quiet=True
        )
        self.assertEqual(result['epoch'], 0)
        self.assertEqual(result['iso'], local_epoch.isoformat())
        self.assertFalse(result['timezone_aware'])

    def test_date_rfc_email(self):
        """
        Test 'date -R' and 'date -R -u'
        """
        result = jc.parsers.date.parse('Fri, 25 Dec 2026 18:17:30 +0530\n', quiet=True)
        self.assertEqual(result['iso'], '2026-12-25T18:17:30')
        self.assertEqual(result['epoch'], 1798251450)
        self.assertIsNone(result['epoch_utc'])
        self.assertFalse(result['timezone_aware'])

        result = jc.parsers.date.parse('Fri, 25 Dec 2026 12:47:30 +0000\n', quiet=True)
        self.assertEqual(result['iso'], '2026-12-25T12:47:30+00:00')
        self.assertEqual(result['epoch'], 1798231650)
        self.assertEqual(result['epoch_utc'], 1798202850)
        self.assertEqual(result['utc_offset'], '+0000')
        self.assertTrue(result['timezone_aware'])

    def test_date_new_zealand(self):
        """
        Test 'date' in New Zealand. The timezone contains a Z, which must not
        be read as UTC.
        """
        for tz in ('NZST', 'NZDT'):
            with self.subTest(tz=tz):
                result = jc.parsers.date.parse(f'Fri Dec 25 17:49:10 {tz} 2026\n', quiet=True)
                self.assertEqual(result['timezone'], tz)
                self.assertEqual(result['iso'], '2026-12-25T17:49:10')
                self.assertIsNone(result['epoch_utc'])
                self.assertFalse(result['timezone_aware'])

    @unittest.skipUnless(hasattr(time, 'tzset'), 'needs time.tzset()')
    def test_date_offset_as_timezone(self):
        """
        Test 'date' in local timezones without an abbreviation, which print
        their UTC offset instead (e.g. America/Sao_Paulo and Asia/Kathmandu)
        """
        outputs = {
            '-03': ('<-03>3', 'Fri Dec 25 17:49:10 -03 2026\n'),
            '+0545': ('<+0545>-5:45', 'Fri Dec 25 17:49:10 +0545 2026\n'),
            '+04': ('<+04>-4', 'Fri Dec 25 05:49:10 PM +04 2026\n')
        }
        self.addCleanup(time.tzset)
        for tz, (local_tz, output) in outputs.items():
            with self.subTest(tz=tz), mock.patch.dict(os.environ, {'TZ': local_tz}):
                time.tzset()
                result = jc.parsers.date.parse(output, quiet=True)
                self.assertEqual(result['timezone'], tz)
                self.assertEqual(result['iso'], '2026-12-25T17:49:10')
                self.assertIsNone(result['epoch_utc'])
                self.assertFalse(result['timezone_aware'])

    def test_date_unparsable_raises_parseerror(self):
        """
        An unparseable date string used to crash with AttributeError on
        dt.year; it should raise ParseError instead. Empty input stays {}.
        """
        for data in ('2026-10-28\n', 'garbage not a date\n'):
            with self.assertRaises(ParseError):
                jc.parsers.date.parse(data, quiet=True)
        self.assertEqual(jc.parsers.date.parse('', quiet=True), {})


if __name__ == '__main__':
    unittest.main()
