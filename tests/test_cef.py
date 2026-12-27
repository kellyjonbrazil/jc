import os
import unittest
import json
import jc.parsers.cef

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef.out'), 'r', encoding='utf-8') as f:
        cef = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef.json'), 'r', encoding='utf-8') as f:
        cef_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-unescaped-equals.out'), 'r', encoding='utf-8') as f:
        cef_unescaped_equals = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-unescaped-equals.json'), 'r', encoding='utf-8') as f:
        cef_unescaped_equals_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-equals-in-header.out'), 'r', encoding='utf-8') as f:
        cef_equals_in_header = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-equals-in-header.json'), 'r', encoding='utf-8') as f:
        cef_equals_in_header_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-custom-labels.out'), 'r', encoding='utf-8') as f:
        cef_custom_labels = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-custom-labels.json'), 'r', encoding='utf-8') as f:
        cef_custom_labels_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-escaped-backslash.out'), 'r', encoding='utf-8') as f:
        cef_escaped_backslash = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cef-escaped-backslash.json'), 'r', encoding='utf-8') as f:
        cef_escaped_backslash_json = json.loads(f.read())

    def test_cef_nodata(self):
        """
        Test 'cef' with no data
        """
        self.assertEqual(jc.parsers.cef.parse('', quiet=True), [])

    def test_cef_sample(self):
        """
        Test with sample cef log
        """
        self.assertEqual(jc.parsers.cef.parse(self.cef, quiet=True), self.cef_json)

    def test_cef_unescaped_equals(self):
        """
        Test cef lines with tokens that are not part of a key=value pair
        (unescaped '=' in values, no '=' at all)
        """
        self.assertEqual(jc.parsers.cef.parse(self.cef_unescaped_equals, quiet=True), self.cef_unescaped_equals_json)

    def test_cef_long_token_without_value(self):
        """
        Test that long tokens that are not part of a key=value pair are
        parsed in linear time
        """
        header = 'CEF:0|Vendor|Product|1.0|100|Name|5|'
        for msg in ('c' * 35000 + '=', 'c\\=' * 12000 + '='):
            data = header + 'src=10.0.0.1 msg=' + msg + ' dst=2.1.2.2'
            result = jc.parsers.cef.parse(data, quiet=True)
            self.assertEqual(result[0]['src'], '10.0.0.1')
            self.assertEqual(result[0]['dst'], '2.1.2.2')


    def test_cef_line_separator(self):
        """
        Test 'cef' with a line-break character other than LF inside a field
        """
        data = 'CEF:0|V|P|1|100|name|5|msg=hi\u2028CEF:0|V|P|1|999|other|10|msg=x\n'
        result = jc.parsers.cef.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['deviceEventClassId'], '100')
        self.assertEqual(result[0]['agentSeverity'], '5')
        self.assertEqual(result[0]['name'], 'name')

        data = 'CEF:0|V|P|1|100|name|5|msg=hi\u2028there src=1.2.3.4\n'
        result = jc.parsers.cef.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['msg'], 'hi\u2028there')
        self.assertEqual(result[0]['src'], '1.2.3.4')

    def test_cef_equals_in_header(self):
        """
        Test cef lines with '=' and escaped pipes in the header fields
        """
        self.assertEqual(jc.parsers.cef.parse(self.cef_equals_in_header, quiet=True), self.cef_equals_in_header_json)

    def test_cef_custom_labels(self):
        """
        Test cef lines with custom field labels, including epoch fields and unmatched labels
        """
        self.assertEqual(jc.parsers.cef.parse(self.cef_custom_labels, quiet=True), self.cef_custom_labels_json)

    def test_cef_escaped_backslash(self):
        """
        Test cef lines with escaped backslashes followed by escapable characters
        """
        self.assertEqual(jc.parsers.cef.parse(self.cef_escaped_backslash, quiet=True), self.cef_escaped_backslash_json)

    def test_cef_float_non_finite(self):
        """
        Test 'cef' with float fields of inf, nan and 1e999: the text is kept
        """
        data = 'CEF:0|Acme|Sensor|1|100|heartbeat|3|cfp1=1e999 cfp2=nan cfp3=-inf cfp4=2.5\n'
        result = jc.parsers.cef.parse(data, quiet=True)
        self.assertEqual(result[0]['cfp1'], '1e999')
        self.assertEqual(result[0]['cfp2'], 'nan')
        self.assertEqual(result[0]['cfp3'], '-inf')
        self.assertEqual(result[0]['cfp4'], 2.5)

    header = {
        'deviceVendor': 'Acme', 'deviceProduct': 'Sensor', 'deviceVersion': '1',
        'deviceEventClassId': '100', 'name': 'login', 'agentSeverity': '5',
        'CEFVersion': 0, 'agentSeverityString': 'Medium', 'agentSeverityNum': 5,
        'deviceEventClassIdNum': 100
    }

    def _parse_one(self, extension, raw=False):
        data = 'CEF:0|Acme|Sensor|1|100|login|5|' + extension + '\n'
        return jc.parsers.cef.parse(data, raw=raw, quiet=True)[0]

    def test_cef_field_not_overwritten(self):
        """
        Test that an extension key, a custom field label, and a key name that
        normalizes onto another field do not replace that field: the value
        is kept as extension_<name>
        """
        # an extension key that repeats a header field name
        self.assertEqual(self._parse_one('src=10.0.0.1 deviceVendor=Other'),
                         dict(self.header, src='10.0.0.1', extension_deviceVendor='Other'))

        # a key name that normalizes onto a header field name
        self.assertEqual(self._parse_one('src=10.0.0.1 .deviceVendor=Other'),
                         dict(self.header, src='10.0.0.1', extension_deviceVendor='Other'))

        # a custom field label that names a field already in the output
        self.assertEqual(self._parse_one('src=10.0.0.1 cs1Label=src cs1=9.9.9.9'),
                         dict(self.header, src='10.0.0.1', extension_src='9.9.9.9'))

        # two labels with the same name: the first one is relabeled
        self.assertEqual(self._parse_one('cs1=a cs1Label=Zone cs2=b cs2Label=Zone'),
                         dict(self.header, Zone='a', extension_Zone='b'))

        # a label that names its own field
        self.assertEqual(self._parse_one('cs1=a cs1Label=cs1'),
                         dict(self.header, cs1='a', cs1Label='cs1'))

        # a label that names a field that is relabeled after it
        self.assertEqual(self._parse_one('cs1Label=cs2 cs1=a cs2Label=X cs2=b'),
                         dict(self.header, extension_cs2='a', X='b'))

        # a date label: the epoch fields follow the new name
        self.assertEqual(self._parse_one('deviceCustomDate1Label=deviceVersion deviceCustomDate1=1604867400000'),
                         dict(self.header, extension_deviceVersion='1604867400000',
                              extension_deviceVersion_epoch=1604867400,
                              extension_deviceVersion_epoch_utc=None))

        # a converted custom field keeps its type
        self.assertEqual(self._parse_one('cn1Label=name cn1=5'),
                         dict(self.header, extension_name=5))

        # key names that normalize onto the same name
        self.assertEqual(self._parse_one('a_b=1 a.b=2 .a_b=3'),
                         dict(self.header, a_b='1', extension_a_b='2', extension_a_b_2='3'))

    def test_cef_field_not_overwritten_derived(self):
        """
        Test that an extension key, a label or a key name that picks a field
        this parser adds later is kept as extension_<name>
        """
        for derived in ('agentSeverityString', 'agentSeverityNum', 'deviceEventClassIdNum'):
            expected = dict(self.header)
            expected['extension_' + derived] = 'Low'
            self.assertEqual(self._parse_one('cs1Label=' + derived + ' cs1=Low'), expected)
            self.assertEqual(self._parse_one('.' + derived + '=Low'), expected)
            self.assertEqual(self._parse_one(derived + '=Low'), expected)

        # a severity with no mapping: the label still does not take the name
        data = 'CEF:0|Acme|Sensor|1|100|login|11|cs1Label=agentSeverityString cs1=Low\n'
        result = jc.parsers.cef.parse(data, quiet=True)
        self.assertEqual(result[0]['extension_agentSeverityString'], 'Low')
        self.assertEqual(result[0]['agentSeverity'], '11')
        self.assertNotIn('agentSeverityString', result[0])
        self.assertNotIn('cs1', result[0])
        self.assertNotIn('cs1Label', result[0])

    def test_cef_field_not_overwritten_raw(self):
        """
        Test that an extension key with a header field name is kept as
        extension_<name> in raw output, and the next free name is used when
        extension_<name> is taken
        """
        raw_header = {
            'deviceVendor': 'Acme', 'deviceProduct': 'Sensor', 'deviceVersion': '1',
            'deviceEventClassId': '100', 'name': 'login', 'agentSeverity': '5',
            'CEFVersion': '0'
        }
        self.assertEqual(self._parse_one('name=Heartbeat agentSeverity=0 act=blocked', raw=True),
                         dict(raw_header, extension_name='Heartbeat',
                              extension_agentSeverity='0', act='blocked'))

        self.assertEqual(self._parse_one('extension_name=x name=y', raw=True),
                         dict(raw_header, extension_name='x', extension_name_2='y'))

        self.assertEqual(self._parse_one('name=y extension_name=x', raw=True),
                         dict(raw_header, extension_name='y', extension_extension_name='x'))

    def test_cef_repeated_extension_key(self):
        """
        Test that a repeated extension key keeps its last value
        """
        self.assertEqual(self._parse_one('act=a act=b'), dict(self.header, act='b'))
        self.assertEqual(self._parse_one('name=a name=b'), dict(self.header, extension_name='b'))

    def test_cef_header_label_not_relabeled(self):
        """
        Test that a <header field>Label key does not relabel the header field
        """
        self.assertEqual(self._parse_one('nameLabel=event agentSeverityLabel=level'),
                         dict(self.header, nameLabel='event', agentSeverityLabel='level'))


if __name__ == '__main__':
    unittest.main()
