import unittest
import json
import jc.parsers.timestamp


class MyTests(unittest.TestCase):

    def test_timestamp_nodata(self):
        """
        Test 'timestamp' with no data
        """
        self.assertEqual(jc.parsers.timestamp.parse('', quiet=True), {})

    def test_10_digit_timestamp(self):
        """
        Test 10 digit timestamp string
        """
        data = r'1658599410'
        expected = json.loads(r"""{"naive":{"year":2022,"month":"Jul","month_num":7,"day":23,"weekday":"Sat","weekday_num":6,"hour":11,"hour_24":11,"minute":3,"second":30,"period":"AM","day_of_year":204,"week_of_year":29,"iso":"2022-07-23T11:03:30"},"utc":{"year":2022,"month":"Jul","month_num":7,"day":23,"weekday":"Sat","weekday_num":6,"hour":6,"hour_24":18,"minute":3,"second":30,"period":"PM","utc_offset":"+0000","day_of_year":204,"week_of_year":29,"iso":"2022-07-23T18:03:30+00:00"}}""")
        self.assertEqual(jc.parsers.timestamp.parse(data, quiet=True), expected)

    def test_13_digit_timestamp(self):
        """
        Test 13 digit timestamp string (with milliseconds)
        """
        data = r'1658604427154'
        expected = json.loads(r"""{"naive":{"year":2022,"month":"Jul","month_num":7,"day":23,"weekday":"Sat","weekday_num":6,"hour":12,"hour_24":12,"minute":27,"second":7,"period":"PM","day_of_year":204,"week_of_year":29,"iso":"2022-07-23T12:27:07"},"utc":{"year":2022,"month":"Jul","month_num":7,"day":23,"weekday":"Sat","weekday_num":6,"hour":7,"hour_24":19,"minute":27,"second":7,"period":"PM","utc_offset":"+0000","day_of_year":204,"week_of_year":29,"iso":"2022-07-23T19:27:07+00:00"}}""")
        self.assertEqual(jc.parsers.timestamp.parse(data, quiet=True), expected)


    def test_negative_10_digit_timestamp(self):
        """
        Test negative 10 digit timestamp string (before 1970). The sign
        must not count towards the 10 digits kept for the seconds value,
        or -1000000000 would be read as -100000000.
        """
        result = jc.parsers.timestamp.parse(r'-1000000000', quiet=True)
        self.assertEqual(result['utc']['iso'], '1938-04-24T22:13:20+00:00')
        self.assertEqual(result['utc']['year'], 1938)

    def test_negative_13_digit_timestamp(self):
        """
        Test negative 13 digit timestamp string (with milliseconds)
        """
        result = jc.parsers.timestamp.parse(r'-1658599410000', quiet=True)
        self.assertEqual(result['utc']['iso'], '1917-06-11T05:56:30+00:00')

    def test_timestamp_with_surrounding_whitespace(self):
        """
        Test that surrounding whitespace does not count towards the
        10 digits kept for the seconds value
        """
        result = jc.parsers.timestamp.parse(' 1658599410\n', quiet=True)
        self.assertEqual(result['utc']['iso'], '2022-07-23T18:03:30+00:00')

if __name__ == '__main__':
    unittest.main()
