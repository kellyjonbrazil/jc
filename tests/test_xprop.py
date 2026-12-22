import os
import sys
import unittest
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc


class MyTests(unittest.TestCase):

    def test_xprop_nodata(self):
        """
        Test 'xprop' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_xprop_all_fixtures(self):
        """
        Test 'xprop' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_xprop_raw(self):
        """
        Test 'xprop' raw output preserves unprocessed values
        """
        data = (
            'WM_PROTOCOLS(ATOM): protocols  WM_DELETE_WINDOW, _NET_WM_PING\n'
            'WM_CLIENT_LEADER(WINDOW): window id # 0x20000a\n'
            'WM_CLASS(STRING) = "xeyes", "XEyes"\n'
            '_NET_WM_PID(CARDINAL) = 1089\n'
            '_NET_WM_STATE(ATOM) = \n'
            'MY_MISSING:  not found.\n'
        )
        expected = [
            {'name': 'WM_PROTOCOLS', 'type': 'ATOM', 'value': 'protocols  WM_DELETE_WINDOW, _NET_WM_PING'},
            {'name': 'WM_CLIENT_LEADER', 'type': 'WINDOW', 'value': 'window id # 0x20000a'},
            {'name': 'WM_CLASS', 'type': 'STRING', 'value': '"xeyes", "XEyes"'},
            {'name': '_NET_WM_PID', 'type': 'CARDINAL', 'value': '1089'},
            {'name': '_NET_WM_STATE', 'type': 'ATOM', 'value': ''},
            {'name': 'MY_MISSING', 'type': None, 'value': 'not found.'},
        ]
        self.assertEqual(jc.parse('xprop', data, raw=True, quiet=True), expected)

    def test_xprop_edge_cases(self):
        """
        Test 'xprop' escapes, multiline values, CRLF, missing and unknown lines
        """
        data = (
            'ignored banner line\r\n'
            'ESC_STR(STRING) = "a\\nb\\tc\\\\d\\"\\101"\r\n'
            'EMPTY_LIST(STRING) = { }\r\n'
            'DEFINED_NONE(ATOM):  not defined.\r\n'
            'UNICODE_SEP(UTF8_STRING) = "before\u2028after"\r\n'
            '_NET_WM_ICON(CARDINAL) = \r\n'
            '\tIcon (2 x 2):\r\n'
            '\t##\r\n'
            'WM_HINTS(WM_HINTS):\r\n'
            '\t\tSome custom flag\r\n'
            '\t\tClient accepts input or input focus: True\r\n'
        )
        expected = [
            {'name': 'ESC_STR', 'type': 'STRING', 'value': ['a\nb\tc\\d"A'], 'properties': {}, 'message': ''},
            {'name': 'EMPTY_LIST', 'type': 'STRING', 'value': [], 'properties': {}, 'message': ''},
            {'name': 'DEFINED_NONE', 'type': 'ATOM', 'value': [], 'properties': {}, 'message': 'not defined.'},
            {'name': 'UNICODE_SEP', 'type': 'UTF8_STRING', 'value': ['before\u2028after'], 'properties': {}, 'message': ''},
            {'name': '_NET_WM_ICON', 'type': 'CARDINAL', 'value': ['\tIcon (2 x 2):\n\t##'], 'properties': {}, 'message': ''},
            {'name': 'WM_HINTS', 'type': 'WM_HINTS', 'value': [],
             'properties': {'client_accepts_input_or_input_focus': True,
                            'details': ['Some custom flag']}, 'message': ''},
        ]
        self.assertEqual(jc.parse('xprop', data, quiet=True), expected)

    def test_xprop_schema_and_notype(self):
        data = ('NUMBER(CARDINAL) = 42\nEMPTY(ATOM) = \n'
                'WINDOWS(WINDOW): window id # 0x400003, 0x20000a\n'
                'MY_INT = 42\nNO_TYPE: protocols  A, B\nTEXT = not found.\n')
        result = jc.parse('xprop', data, quiet=True)
        self.assertEqual([entry['value'] for entry in result],
                         [[42], [], ['0x400003', '0x20000a'], ['42'], ['A', 'B'], ['not found.']])
        self.assertIsNone(result[3]['type'])
        self.assertIsNone(result[4]['type'])
        for entry in result:
            self.assertIsInstance(entry['value'], list)
            self.assertIsInstance(entry['properties'], dict)
            self.assertIsInstance(entry['message'], str)


if __name__ == '__main__':
    unittest.main()
