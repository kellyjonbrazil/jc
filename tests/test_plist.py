import os
import time
import sys
import pathlib
import importlib
import collections
import unittest
import json
import struct
import plistlib
from datetime import datetime
import tempfile
from unittest import mock
import jc.parsers.plist
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-garageband-info.plist'), 'rb') as f:
        generic_garageband = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-safari-info.plist'), 'r', encoding='utf-8') as f:
        generic_safari = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-alltypes.plist'), 'r', encoding='utf-8') as f:
        generic_alltypes = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-alltypes-bin.plist'), 'rb') as f:
        generic_alltypes_bin = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-nextstep.plist'), 'rb') as f:
        nextstep = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-nextstep2.plist'), 'rb') as f:
        nextstep2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-shared-refs-bin.plist'), 'rb') as f:
        shared_refs_bin = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-array-objects.plist'), 'rb') as f:
        array_objects = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-nextstep-data.plist'), 'rb') as f:
        nextstep_data = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-uid-bin.plist'), 'rb') as f:
        uid_bin = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-overlapping-objects-bin.plist'), 'rb') as f:
        overlapping_objects_bin = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-garageband-info.json'), 'r', encoding='utf-8') as f:
        generic_garageband_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-safari-info.json'), 'r', encoding='utf-8') as f:
        generic_safari_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-alltypes.json'), 'r', encoding='utf-8') as f:
        generic_alltypes_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-alltypes-bin.json'), 'r', encoding='utf-8') as f:
        generic_alltypes_bin_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-nextstep.json'), 'r', encoding='utf-8') as f:
        nextstep_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-nextstep2.json'), 'r', encoding='utf-8') as f:
        nextstep2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-shared-refs-bin.json'), 'r', encoding='utf-8') as f:
        shared_refs_bin_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-array-objects.json'), 'r', encoding='utf-8') as f:
        array_objects_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-nextstep-data.json'), 'r', encoding='utf-8') as f:
        nextstep_data_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/plist-uid-bin.json'), 'r', encoding='utf-8') as f:
        uid_bin_json = json.loads(f.read())


    def test_plist_nodata(self):
        """
        Test 'plist' with no data
        """
        self.assertEqual(jc.parsers.plist.parse('', quiet=True), {})


    def test_plist_binary(self):
        """
        Test binary plist file (garage band)
        """
        self.assertEqual(jc.parsers.plist.parse(self.generic_garageband, quiet=True), self.generic_garageband_json)


    def test_plist_xml(self):
        """
        Test XML plist file (safari)
        """
        self.assertEqual(jc.parsers.plist.parse(self.generic_safari, quiet=True), self.generic_safari_json)


    def test_plist_xml_alltypes(self):
        """
        Test XML plist file with all object types
        """
        self.assertEqual(jc.parsers.plist.parse(self.generic_alltypes, quiet=True), self.generic_alltypes_json)


    def test_plist_bin_alltypes(self):
        """
        Test binary plist file with all object types
        """
        self.assertEqual(jc.parsers.plist.parse(self.generic_alltypes_bin, quiet=True), self.generic_alltypes_bin_json)


    def test_plist_nextstep(self):
        """
        Test NeXTSTEP style plist file
        """
        self.assertEqual(jc.parsers.plist.parse(self.nextstep, quiet=True), self.nextstep_json)

    def test_plist_nextstep2(self):
        """
        Test NeXTSTEP style plist file simple
        """
        self.assertEqual(jc.parsers.plist.parse(self.nextstep2, quiet=True), self.nextstep2_json)

    def test_plist_nextstep_octal_escapes(self):
        """
        Test NeXTSTEP style plist strings with octal escapes: each escape is
        one byte written as one to three octal digits
        """
        cases = {
            '{ a = "\\101"; }': 'A',
            '{ a = "\\1013"; }': 'A3',
            '{ a = "\\0101"; }': '\x081',
            '{ a = "\\057bin\\057sh"; }': '/bin/sh',
            '{ a = "\\12"; }': '\n',
            '{ a = "\\1"; }': '\x01',
            '{ a = "\\200"; }': '\xa0',
            '{ a = "\\400"; }': '\x00'
        }

        for data, expected in cases.items():
            with self.subTest(data):
                self.assertEqual(jc.parsers.plist.parse(data, quiet=True), {'a': expected})

    @unittest.skipUnless(sys.version_info >= (3, 10), 'collections has MutableMapping before python 3.10')
    def test_plist_nextstep_collections_module(self):
        """
        Test that NeXTSTEP input does not change the standard library
        """
        jc.parsers.plist.parse(self.nextstep, quiet=True)
        self.assertFalse(hasattr(collections, 'MutableMapping'))

    def test_plist_bin_shared_refs(self):
        """
        Test binary plist file with objects referenced more than once
        """
        self.assertEqual(jc.parsers.plist.parse(self.shared_refs_bin, quiet=True), self.shared_refs_bin_json)

    def test_plist_bin_shared_array_expansion_limit(self):
        """
        Test binary plist with nested shared arrays that expand far beyond the input size
        """
        node = ['x']
        for _ in range(10):
            node = [node] * 10
        data = plistlib.dumps({'a': node}, fmt=plistlib.FMT_BINARY)
        self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_bin_shared_data_expansion_limit(self):
        """
        Test binary plist with one data value referenced by many keys
        """
        data = plistlib.dumps(dict.fromkeys(map(str, range(4000)), b'\xaa' * 50000), fmt=plistlib.FMT_BINARY)
        self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_bin_shared_string_escapes_expansion_limit(self):
        """
        Test binary plist with a shared string that is longer in the output,
        where each of its characters is written as an escape
        """
        data = plistlib.dumps({'k': [[['\x7f' * 200] * 100] * 100] * 24}, fmt=plistlib.FMT_BINARY)
        self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)
        # the same plist with a string of letters is within the limit
        data = plistlib.dumps({'k': [[['x' * 200] * 100] * 100] * 24}, fmt=plistlib.FMT_BINARY)
        self.assertEqual(len(jc.parsers.plist.parse(data, quiet=True)['k']), 24)

    def test_plist_bin_overlapping_objects(self):
        """
        Test binary plist file with many offset table entries that point to the same data object
        """
        self.assertRaisesRegex(ParseError, 'objects overlap', jc.parsers.plist.parse, self.overlapping_objects_bin, quiet=True)

    @staticmethod
    def _bin_plist_array(objects, offsets):
        """
        Binary plist of one array that lists the object numbers 1 to
        len(offsets). `objects` are the bytes after the array and `offsets`
        the positions in `objects` that the offset table gives those numbers.
        """
        count = len(offsets)
        array = b'\xaf\x11' + count.to_bytes(2, 'big') + b''.join(n.to_bytes(2, 'big') for n in range(1, count + 1))
        start = 8 + len(array)
        table = (8).to_bytes(2, 'big') + b''.join((start + n).to_bytes(2, 'big') for n in offsets)
        trailer = bytes(6) + bytes([2, 2]) + (count + 1).to_bytes(8, 'big') + bytes(8) \
            + (start + len(objects)).to_bytes(8, 'big')
        return b'bplist00' + array + objects + table + trailer

    def test_plist_bin_overlapping_object_types(self):
        """
        Test binary plist with offset table entries that point to the same
        bytes, for each object type that has a variable size
        """
        # arrays and dictionaries hold object number 301, a boolean
        objects = {
            'data': b'\x4f\x11' + (2000).to_bytes(2, 'big') + bytes(2000),
            'ascii string': b'\x5f\x11' + (2000).to_bytes(2, 'big') + b'a' * 2000,
            'utf-16 string': b'\x6f\x11' + (1000).to_bytes(2, 'big') + b'\x00a' * 1000,
            'array': b'\xaf\x11' + (1000).to_bytes(2, 'big') + (301).to_bytes(2, 'big') * 1000,
            'dictionary': b'\xdf\x11' + (500).to_bytes(2, 'big') + (301).to_bytes(2, 'big') * 1000,
            'integer': b'\x1b' + bytes(2048)
        }
        for name, shared_object in objects.items():
            data = self._bin_plist_array(shared_object + b'\x08', [0] * 300 + [len(shared_object)])
            with self.subTest(name):
                self.assertRaisesRegex(ParseError, 'objects overlap', jc.parsers.plist.parse, data, quiet=True)

    def test_plist_bin_partly_overlapping_objects(self):
        """
        Test binary plist with data objects at different offsets that each
        include the objects after them
        """
        objects = (b'\x4f\x11' + (2000).to_bytes(2, 'big')) * 600
        data = self._bin_plist_array(objects, range(0, 400, 4))
        self.assertRaisesRegex(ParseError, 'objects overlap', jc.parsers.plist.parse, data, quiet=True)

    def test_plist_bin_shared_offset_small(self):
        """
        Test binary plist with offset table entries that point to the same
        bytes, where the objects are not larger than the file in total
        """
        data = self._bin_plist_array(b'\x42\xaa\xbb', [0, 0, 0])
        self.assertEqual(jc.parsers.plist.parse(data, quiet=True), ['aa:bb'] * 3)

    def test_plist_bin_circular_reference(self):
        """
        Test binary plist with an array that contains itself
        """
        # header, one array object holding a reference to itself, offset table, trailer
        data = b'bplist00' + bytes([0xA1, 0x00, 0x08]) + bytes(6) + bytes([1, 1]) \
            + (1).to_bytes(8, 'big') + (0).to_bytes(8, 'big') + (10).to_bytes(8, 'big')
        self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_xml_dtd_defaults(self):
        """
        Test XML plist with attribute default values declared in its DTD
        """
        data = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE plist [<!ATTLIST plist version CDATA "1.0"><!ATTLIST string lang CDATA "en">]>\n'
            '<plist><dict><key>Name</key><string>Example</string>'
            '<key>Items</key><array><string>a</string><integer>3</integer><true/></array></dict></plist>\n'
        )
        expected = {'Name': 'Example', 'Items': ['a', 3, True]}
        self.assertEqual(jc.parsers.plist.parse(data, quiet=True), expected)

    def test_plist_xml_dtd_defaults_expansion_limit(self):
        """
        Test XML plist with a long attribute default value applied to many elements
        """
        data = (
            '<?xml version="1.0"?><!DOCTYPE plist [<!ATTLIST true x CDATA "' + 'v' * 100000 + '">]>'
            '<plist><array>' + '<true/>' * 2000 + '</array></plist>'
        )
        self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_xml_dtd_defaults_utf16(self):
        """
        Test UTF-16 XML plist with attribute default values declared in its DTD
        """
        data = (
            '\ufeff<?xml version="1.0" encoding="UTF-16"?>\n'
            '<!DOCTYPE plist [<!ATTLIST plist version CDATA "1.0"><!ATTLIST string lang CDATA "en">]>\n'
            '<plist><dict><key>Name</key><string>Example</string>'
            '<key>Items</key><array><string>a</string><integer>3</integer><true/></array></dict></plist>\n'
        )
        expected = {'Name': 'Example', 'Items': ['a', 3, True]}
        self.assertEqual(jc.parsers.plist.parse(data.encode('utf-16-le'), quiet=True), expected)
        self.assertEqual(jc.parsers.plist.parse(data.encode('utf-16-be'), quiet=True), expected)

    def test_plist_xml_dtd_defaults_expansion_limit_utf16(self):
        """
        Test UTF-16 XML plist with a long attribute default value applied to many elements
        """
        data = (
            '\ufeff<?xml version="1.0"?><!DOCTYPE plist [<!ATTLIST true x CDATA "' + 'v' * 100000 + '">]>'
            '<plist><array>' + '<true/>' * 4000 + '</array></plist>'
        )
        self.assertRaises(ParseError, jc.parsers.plist.parse, data.encode('utf-16-le'), quiet=True)
        self.assertRaises(ParseError, jc.parsers.plist.parse, data.encode('utf-16-be'), quiet=True)

    def test_plist_xml_dtd_long_element_name(self):
        """
        Test XML plist with many attributes declared for a long element name
        """
        data = (
            '<?xml version="1.0"?><!DOCTYPE plist [<!ATTLIST ' + 'a' * 50000 + " b ID ''" * 6250 + '>]>'
            '<plist><true/></plist>'
        )
        self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)


    def test_plist_nextstep_temp_file_removed(self):
        """
        Test that the temporary file used for NeXTSTEP input is removed
        after both a successful and a failed parse
        """
        with tempfile.TemporaryDirectory() as tmp_dir:
            with mock.patch.object(tempfile, 'tempdir', tmp_dir):
                jc.parsers.plist.parse(self.nextstep, quiet=True)
                self.assertEqual([], os.listdir(tmp_dir))

                with self.assertRaises(Exception):
                    jc.parsers.plist.parse('{', quiet=True)
                self.assertEqual([], os.listdir(tmp_dir))

    def test_plist_existing_iso_key(self):
        """
        Test 'plist' with a key that has the same name as a generated _iso key
        """
        data = {
            'built': datetime(1979, 5, 27, 7, 32, 0),
            'built_iso': 'my own value',
            'nested': {'when_iso': 5, 'when': datetime(2020, 1, 1, 0, 0, 0)},
            'other': datetime(2021, 1, 1, 0, 0, 0)
        }
        result = jc.parsers.plist.parse(plistlib.dumps(data), quiet=True)
        self.assertEqual(result['built_iso'], 'my own value')
        self.assertEqual(result['nested']['when_iso'], 5)
        self.assertIsInstance(result['nested']['when'], int)
        self.assertEqual(result['other_iso'], '2021-01-01T00:00:00')

    def test_plist_array_objects(self):
        """
        Test 'plist' with data and date values inside arrays
        """
        self.assertEqual(jc.parsers.plist.parse(self.array_objects, quiet=True), self.array_objects_json)

    def test_plist_array_objects_serializable(self):
        """
        Test 'plist' with data and date values inside arrays and as the root object
        """
        data = plistlib.dumps({'a': [b'\x00\xff', datetime(2020, 1, 1, 0, 0, 0)]}, fmt=plistlib.FMT_BINARY)
        result = jc.parsers.plist.parse(data, quiet=True)
        self.assertEqual(result, {'a': ['00:ff', '2020-01-01T00:00:00']})
        self.assertEqual(json.dumps(result), '{"a": ["00:ff", "2020-01-01T00:00:00"]}')
        self.assertEqual(jc.parsers.plist.parse(plistlib.dumps(b'\x01\x02'), quiet=True), '01:02')

    def test_plist_nextstep_data(self):
        """
        Test 'plist' with NeXTSTEP data values as a dictionary value and inside an array
        """
        self.assertEqual(jc.parsers.plist.parse(self.nextstep_data, quiet=True), self.nextstep_data_json)

    @unittest.skipUnless(hasattr(plistlib, 'UID'), 'plistlib.UID needs python 3.8 or newer')
    def test_plist_bin_uid(self):
        """
        Test 'plist' with binary UID values as dictionary values and inside an array
        """
        self.assertEqual(jc.parsers.plist.parse(self.uid_bin, quiet=True), self.uid_bin_json)

    def test_plist_non_finite(self):
        """
        Test 'plist' with nan and inf reals: they are null
        """
        data = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<plist version="1.0"><dict>'
            '<key>a</key><real>nan</real>'
            '<key>b</key><array><real>inf</real><real>1.5</real></array>'
            '<key>c</key><real>-inf</real>'
            '<key>d</key><real>2.5</real>'
            '</dict></plist>\n'
        )
        expected = {'a': None, 'b': [None, 1.5], 'c': None, 'd': 2.5}
        self.assertEqual(jc.parsers.plist.parse(data, quiet=True), expected)

    @staticmethod
    def _bin_plist(objects):
        """
        Binary plist of the given encoded objects, with 1-byte offsets and
        object references. Object 0 is the root.
        """
        data = b'bplist00'
        offsets = []
        for obj in objects:
            offsets.append(len(data))
            data += obj
        trailer = bytes(6) + bytes([1, 1]) + len(objects).to_bytes(8, 'big') + bytes(8) \
            + len(data).to_bytes(8, 'big')
        return data + bytes(offsets) + trailer

    def test_plist_bin_number_keys(self):
        """
        Test binary 'plist' with integer, real and boolean dictionary keys:
        they become their names in JSON
        """
        # {501: 'a', 1.5: 'b', True: 'c', False: 'd', nan: 'e', '502': 'f'}
        data = self._bin_plist([
            b'\xd6\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0a\x0b\x0c',
            b'\x11\x01\xf5',
            b'\x23' + struct.pack('>d', 1.5),
            b'\x09',
            b'\x08',
            b'\x23' + struct.pack('>d', float('nan')),
            b'\x53502',
            b'\x51a', b'\x51b', b'\x51c', b'\x51d', b'\x51e', b'\x51f'
        ])
        expected = {'501': 'a', '1.5': 'b', 'true': 'c', 'false': 'd', 'NaN': 'e', '502': 'f'}
        result = jc.parsers.plist.parse(data, quiet=True)
        self.assertEqual(result, expected)
        self.assertEqual(list(result), list(expected))

    def test_plist_bin_number_key_date_value(self):
        """
        Test binary 'plist' with an integer key that has a date value
        """
        # {501: <date 2001-01-01T00:00:00>}
        data = self._bin_plist([b'\xd1\x01\x02', b'\x11\x01\xf5', b'\x33' + bytes(8)])
        result = jc.parsers.plist.parse(data, quiet=True)
        self.assertEqual(list(result), ['501', '501_iso'])
        self.assertIsInstance(result['501'], int)
        self.assertEqual(result['501_iso'], '2001-01-01T00:00:00')

    def test_plist_bin_same_name_keys(self):
        """
        Test binary 'plist' with two keys of one dictionary that have the
        same name in JSON, in the root dictionary and inside an array
        """
        keys = {
            'integer': (b'\x11\x01\xf5', b'\x53501', "Keys 501 and '501'"),
            'real': (b'\x23' + struct.pack('>d', 1.5), b'\x531.5', "Keys 1.5 and '1.5'"),
            'boolean': (b'\x54true', b'\x09', "Keys 'true' and True"),
            'nan': (b'\x23' + struct.pack('>d', float('nan')), b'\x23' + struct.pack('>d', float('nan')), 'Keys nan and nan')
        }
        for name, (key1, key2, message) in keys.items():
            with self.subTest(name):
                # {<key1>: 'a', <key2>: 'b'}
                data = self._bin_plist([b'\xd2\x01\x02\x03\x04', key1, key2, b'\x51a', b'\x51b'])
                self.assertRaisesRegex(ParseError, '^' + message + ' of a dictionary have the same name in JSON',
                                       jc.parsers.plist.parse, data, quiet=True)

                # [{<key1>: 'a', <key2>: 'b'}]
                data = self._bin_plist([b'\xa1\x01', b'\xd2\x02\x03\x04\x05', key1, key2, b'\x51a', b'\x51b'])
                self.assertRaisesRegex(ParseError, '^' + message, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_bin_equal_number_keys(self):
        """
        Test binary 'plist' with keys that Python treats as equal (1, 1.0,
        True): each keeps its value under its own name
        """
        # {1: 'a', 1.0: 'b', True: 'c'}
        data = self._bin_plist([
            b'\xd3\x01\x02\x03\x04\x05\x06',
            b'\x10\x01',
            b'\x23' + struct.pack('>d', 1.0),
            b'\x09',
            b'\x51a', b'\x51b', b'\x51c'
        ])
        self.assertEqual(jc.parsers.plist.parse(data, quiet=True), {'1': 'a', '1.0': 'b', 'true': 'c'})

    def test_plist_repeated_keys(self):
        """
        Test 'plist' with a key repeated as it is: the last value is kept, as
        before
        """
        # binary {501: 'a', 501: 'b'}
        data = self._bin_plist([b'\xd2\x01\x01\x02\x03', b'\x11\x01\xf5', b'\x51a', b'\x51b'])
        self.assertEqual(jc.parsers.plist.parse(data, quiet=True), {'501': 'b'})

        data = ('<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict>'
                '<key>k</key><string>a</string><key>k</key><string>b</string></dict></plist>\n')
        self.assertEqual(jc.parsers.plist.parse(data, quiet=True), {'k': 'b'})

    def test_plist_bin_same_hash_keys_speed(self):
        """
        Test binary 'plist' with many 16-byte integer keys that have the same
        hash value: loading stays linear
        """
        count = 20000
        keys = [5 + n * ((1 << 61) - 1) for n in range(count)]
        objects = [b'\xdf\x12' + struct.pack('>I', count)
                   + b''.join(struct.pack('>I', 1 + n) for n in range(count))
                   + struct.pack('>I', count + 1) * count]
        objects += [b'\x14' + key.to_bytes(16, 'big', signed=True) for key in keys]
        objects.append(b'\x10\x00')

        data = b'bplist00'
        offsets = []
        for obj in objects:
            offsets.append(len(data))
            data += obj
        table = len(data)
        data += b''.join(struct.pack('>I', offset) for offset in offsets)
        data += struct.pack('>6xBBQQQ', 4, 4, len(objects), 0, table)

        start = time.time()
        result = jc.parsers.plist.parse(data, quiet=True)
        self.assertLess(time.time() - start, 2)
        self.assertEqual(len(result), count)
        self.assertEqual(result[str(keys[-1])], 0)

    def test_plist_bin_unnamed_keys(self):
        """
        Test binary 'plist' with data, date and UID dictionary keys, which
        have no name in JSON
        """
        keys = {
            'data': (b'\x41\x00', 'bytes'),
            'date': (b'\x33' + bytes(8), 'datetime')
        }
        if hasattr(plistlib, 'UID'):
            keys['uid'] = (b'\x80\x05', 'UID')

        for name, (key, type_name) in keys.items():
            with self.subTest(name):
                message = f'^Plist contains a dictionary key of type {type_name}, which has no name in JSON'

                # {'a': 'b', <key>: 'c'}
                data = self._bin_plist([b'\xd2\x01\x02\x03\x04', b'\x51a', key, b'\x51b', b'\x51c'])
                self.assertRaisesRegex(ParseError, message, jc.parsers.plist.parse, data, quiet=True)

                # [{<key>: 'c'}]
                data = self._bin_plist([b'\xa1\x01', b'\xd1\x02\x03', key, b'\x51c'])
                self.assertRaisesRegex(ParseError, message, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_import_keeps_sys_path(self):
        """
        Test that loading the plist parser does not replace sys.path or
        remove entries from it
        """
        entries = sys.path + ['/opt/acme/jc/jc/parsers_extra', pathlib.Path('/opt/acme/plugins')]
        expected = entries.copy()

        with mock.patch.object(sys, 'path', entries):
            importlib.reload(jc.parsers.plist)
            self.assertIs(sys.path, entries)
            self.assertEqual(sys.path, expected)

    def test_plist_xml_deep_nesting(self):
        """
        Test XML plist nested deeper than the Python recursion limit
        """
        depth = 1200
        array_data = (
            '<?xml version="1.0"?><plist version="1.0">'
            + '<array>' * depth + '<data>AP8=</data><real>nan</real><string>ok</string>' + '</array>' * depth
            + '</plist>'
        )
        node = jc.parsers.plist.parse(array_data, quiet=True)
        for _ in range(depth - 1):
            self.assertIsInstance(node, list)
            self.assertEqual(len(node), 1)
            node = node[0]
        self.assertEqual(node, ['00:ff', None, 'ok'])

        dict_data = (
            '<?xml version="1.0"?><plist version="1.0">'
            + '<dict><key>a</key>' * depth + '<string>ok</string>' + '</dict>' * depth
            + '</plist>'
        )
        node = jc.parsers.plist.parse(dict_data, quiet=True)
        for _ in range(depth):
            self.assertIsInstance(node, dict)
            self.assertIn('a', node)
            node = node['a']
        self.assertEqual(node, 'ok')

    def test_plist_bin_deep_nesting(self):
        """
        Test binary plist nested deeper than the Python recursion limit
        """
        depth = 1200
        buf = bytearray(b'bplist00')
        offsets = []
        for i in range(depth - 1):
            offsets.append(len(buf))
            buf.append(0xA1)
            buf.extend(struct.pack('>H', i + 1))
        offsets.append(len(buf))
        buf.append(0xA0)
        table_start = len(buf)
        for off in offsets:
            buf.extend(struct.pack('>H', off))
        buf.extend(struct.pack('>6xBBQQQ', 2, 2, depth, 0, table_start))
        self.assertRaisesRegex(ParseError, 'nested too deeply', jc.parsers.plist.parse, bytes(buf), quiet=True)

    def test_plist_nextstep_deep_nesting(self):
        """
        Test NeXTSTEP plists nested deeper than the Python recursion limit
        """
        depth = 1200
        with tempfile.TemporaryDirectory() as tmp_dir:
            with mock.patch.object(tempfile, 'tempdir', tmp_dir):
                for data in ('(' * depth + ')' * depth, '{a=' * depth + '1' + ';}' * depth):
                    with self.subTest(data[:3]):
                        self.assertRaisesRegex(ParseError, 'nested too deeply', jc.parsers.plist.parse, data, quiet=True)
                self.assertEqual([], os.listdir(tmp_dir))

    def test_plist_malformed_xml_and_binary(self):
        """
        Test malformed XML and binary plists report ParseError instead of
        crashing in the NeXTSTEP fallback
        """
        for data in ('<?xml version="1.0"?><plist><bad', b'bplist00invalid'):
            with self.subTest(data):
                self.assertRaises(ParseError, jc.parsers.plist.parse, data, quiet=True)

    def test_plist_bin_circular_dict_reference(self):
        """
        Test binary plist with a multi-hop circular reference (array -> dict -> array)
        """
        # object 0: [1], object 1: {'k': 0}, object 2: 'k'
        data = self._bin_plist([b'\xa1\x01', b'\xd1\x02\x00', b'\x51k'])
        self.assertRaisesRegex(ParseError, 'circular reference', jc.parsers.plist.parse, data, quiet=True)


if __name__ == '__main__':
    unittest.main()
