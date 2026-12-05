import os
import unittest
import json
import jc.parsers.xml
from jc.exceptions import ParseError

# fix for whether tests are run directly or via runtests.sh
try:
    from ._vendor.packaging import version
except ImportError:
    from _vendor.packaging import version  # type: ignore

# check the version of installed xmltodict library
try:
    import xmltodict
    XMLTODICT_INSTALLED = True
    # xmltodict 1.0 and later have no __version__ attribute
    XMLTODICT_VERSION = getattr(xmltodict, '__version__', '1.0.0')
    XMLTODICT_0_13_0_OR_HIGHER = version.parse(XMLTODICT_VERSION) >= version.parse('0.13.0')  # type: ignore
except Exception:
    XMLTODICT_INSTALLED = False


THIS_DIR = os.path.dirname(os.path.abspath(__file__))

@unittest.skipIf(not XMLTODICT_INSTALLED, 'xmltodict library not installed')
class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-cd_catalog.xml'), 'r', encoding='utf-8') as f:
        generic_xml_cd_catalog = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-foodmenu.xml'), 'r', encoding='utf-8') as f:
        generic_xml_foodmenu = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-nmap.xml'), 'r', encoding='utf-8') as f:
        generic_xml_nmap = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-dtd-defaults.xml'), 'r', encoding='utf-8') as f:
        generic_xml_dtd_defaults = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-unicode-whitespace.xml'), 'r', encoding='utf-8') as f:
        generic_xml_unicode_whitespace = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-cd_catalog.json'), 'r', encoding='utf-8') as f:
        generic_xml_cd_catalog_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-foodmenu.json'), 'r', encoding='utf-8') as f:
        generic_xml_foodmenu_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-nmap.json'), 'r', encoding='utf-8') as f:
        generic_xml_nmap_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-nmap-nocomment.json'), 'r', encoding='utf-8') as f:
        generic_xml_nmap_nocomment_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-nmap-raw.json'), 'r', encoding='utf-8') as f:
        generic_xml_nmap_r_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-nmap-raw-nocomment.json'), 'r', encoding='utf-8') as f:
        generic_xml_nmap_r_nocomment_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-dtd-defaults.json'), 'r', encoding='utf-8') as f:
        generic_xml_dtd_defaults_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-dtd-defaults-raw.json'), 'r', encoding='utf-8') as f:
        generic_xml_dtd_defaults_r_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-unicode-whitespace.json'), 'r', encoding='utf-8') as f:
        generic_xml_unicode_whitespace_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/xml-unicode-whitespace-raw.json'), 'r', encoding='utf-8') as f:
        generic_xml_unicode_whitespace_r_json = json.loads(f.read())


    def test_xml_nodata(self):
        """
        Test xml parser with no data
        """
        self.assertEqual(jc.parsers.xml.parse('', quiet=True), [])

    def test_xml_nodata_r(self):
        """
        Test xml parser with no data and raw output
        """
        self.assertEqual(jc.parsers.xml.parse('', raw=True, quiet=True), [])

    def test_xml_cd_catalog(self):
        """
        Test the cd catalog xml file
        """
        self.assertEqual(jc.parsers.xml.parse(self.generic_xml_cd_catalog, quiet=True), self.generic_xml_cd_catalog_json)

    def test_xml_foodmenu(self):
        """
        Test the food menu xml file
        """
        self.assertEqual(jc.parsers.xml.parse(self.generic_xml_foodmenu, quiet=True), self.generic_xml_foodmenu_json)

    def test_xml_nmap(self):
        """
        Test nmap xml output
        """
        if XMLTODICT_0_13_0_OR_HIGHER:
            self.assertEqual(jc.parsers.xml.parse(self.generic_xml_nmap, quiet=True), self.generic_xml_nmap_json)
        else:
            print('\n### Using older version of xmltodict library. Testing without comment support. ### ... ')
            self.assertEqual(jc.parsers.xml.parse(self.generic_xml_nmap, quiet=True), self.generic_xml_nmap_nocomment_json)

    def test_xml_nmap_r(self):
        """
        Test nmap xml raw output
        """
        if XMLTODICT_0_13_0_OR_HIGHER:
            self.assertEqual(jc.parsers.xml.parse(self.generic_xml_nmap, raw=True, quiet=True), self.generic_xml_nmap_r_json)
        else:
            print('\n### Using older version of xmltodict library. Testing without comment support. ### ... ')
            self.assertEqual(jc.parsers.xml.parse(self.generic_xml_nmap, raw=True, quiet=True), self.generic_xml_nmap_r_nocomment_json)

    def test_xml_dtd_defaults(self):
        """
        Test xml file with attribute default values declared in its DTD
        """
        self.assertEqual(jc.parsers.xml.parse(self.generic_xml_dtd_defaults, quiet=True), self.generic_xml_dtd_defaults_json)

    def test_xml_dtd_defaults_r(self):
        """
        Test xml file with attribute default values declared in its DTD and raw output
        """
        self.assertEqual(jc.parsers.xml.parse(self.generic_xml_dtd_defaults, raw=True, quiet=True), self.generic_xml_dtd_defaults_r_json)

    def test_xml_dtd_defaults_many_elements(self):
        """
        Test xml file with attribute default values applied to many elements
        """
        data = '<!DOCTYPE a [<!ATTLIST b x CDATA "1" y CDATA "2">]><a>' + '<b/>' * 1000 + '<b x="3"/></a>'
        result = jc.parsers.xml.parse(data, quiet=True)
        self.assertEqual(len(result['a']['b']), 1001)
        self.assertEqual(result['a']['b'][0], {'@x': '1', '@y': '2'})
        self.assertEqual(result['a']['b'][1000], {'@x': '3', '@y': '2'})

    def test_xml_dtd_defaults_expansion_limit(self):
        """
        Test xml file with a long attribute default value applied to many elements
        """
        data = '<!DOCTYPE a [<!ATTLIST b x CDATA "' + 'v' * 100000 + '">]><a>' + '<b/>' * 2000 + '</a>'
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, quiet=True)
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, raw=True, quiet=True)

    def test_xml_dtd_defaults_escapes_expansion_limit(self):
        """
        Test xml file with an attribute default value that is longer in the
        output, where each of its characters is written as an escape
        """
        data = '<!DOCTYPE a [<!ATTLIST b x CDATA "' + '\x7f' * 20000 + '">]><a>' + '<b/>' * 1000 + '</a>'
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, quiet=True)
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, raw=True, quiet=True)
        # the same file with a default value of letters is within the limit
        result = jc.parsers.xml.parse(data.replace('\x7f', 'v'), quiet=True)
        self.assertEqual(len(result['a']['b']), 1000)

    def test_xml_dtd_defaults_expansion_limit_utf16(self):
        """
        Test UTF-16 xml file with a long attribute default value applied to many elements
        """
        data = '<!DOCTYPE a [<!ATTLIST b x CDATA "' + 'v' * 100000 + '">]><a>' + '<b/>' * 4000 + '</a>'
        for encoding in ('utf-16-le', 'utf-16-be'):
            # ASCII text in UTF-16 without a byte order mark is also valid UTF-8
            utf16 = data.encode(encoding).decode('utf-8')
            self.assertRaises(ParseError, jc.parsers.xml.parse, utf16, quiet=True)
            self.assertRaises(ParseError, jc.parsers.xml.parse, utf16, raw=True, quiet=True)

    def test_xml_dtd_many_defaults_expansion_limit(self):
        """
        Test xml file with many attribute default values applied to many elements
        """
        attrs = ''.join(' a%d CDATA ""' % i for i in range(2000))
        data = '<!DOCTYPE a [<!ATTLIST b' + attrs + '>]><a>' + '<b/>' * 6000 + '</a>'
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, quiet=True)

    def test_xml_dtd_long_element_name(self):
        """
        Test xml file with many attributes declared for a long element name
        """
        data = '<!DOCTYPE a [<!ATTLIST ' + '\u0436' * 25000 + " b ID ''" * 10000 + '>]><a/>'
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, quiet=True)
        self.assertRaises(ParseError, jc.parsers.xml.parse, data, raw=True, quiet=True)

    def test_xml_unicode_whitespace(self):
        """
        Test xml file with Unicode whitespace at the ends of element text
        """
        self.assertEqual(jc.parsers.xml.parse(self.generic_xml_unicode_whitespace, quiet=True), self.generic_xml_unicode_whitespace_json)

    def test_xml_unicode_whitespace_r(self):
        """
        Test xml file with Unicode whitespace at the ends of element text and raw output
        """
        self.assertEqual(jc.parsers.xml.parse(self.generic_xml_unicode_whitespace, raw=True, quiet=True), self.generic_xml_unicode_whitespace_r_json)

    def test_xml_unicode_whitespace_distinct_values(self):
        """
        Test that element text that differs only in Unicode whitespace stays distinct
        """
        data = '<a><b>admin</b><b>admin\u00a0</b><b>\u3000admin</b><b>\u2028</b><b> \t\r\n</b><b>\n  admin\n</b></a>'
        expected = {'a': {'b': ['admin', 'admin\u00a0', '\u3000admin', '\u2028', None, 'admin']}}
        self.assertEqual(jc.parsers.xml.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.xml.parse(data, raw=True, quiet=True), expected)

    def test_xml_whitespace_attribute_values(self):
        """
        Test that attribute values keep their whitespace, also when a raw attribute key looks like the element name
        """
        data = '<a><_b b=" x "> y </_b><_b> z </_b><c d="\u00a0">\u00a0<e/> </c></a>'
        self.assertEqual(jc.parsers.xml.parse(data, quiet=True), {'a': {'_b': [{'@b': ' x ', '#text': 'y'}, 'z'], 'c': {'@d': '\u00a0', 'e': None, '#text': '\u00a0'}}})
        self.assertEqual(jc.parsers.xml.parse(data, raw=True, quiet=True), {'a': {'_b': [{'_b': ' x ', '#text': 'y'}, 'z'], 'c': {'_d': '\u00a0', 'e': None, '#text': '\u00a0'}}})

    def test_xml_unicode_whitespace_comments(self):
        """
        Test that comments only lose XML whitespace at their ends
        """
        data = '<a><!-- \u00a0one\u00a0 --><b>1</b><!--\ntwo\n--></a>'
        if XMLTODICT_0_13_0_OR_HIGHER:
            self.assertEqual(jc.parsers.xml.parse(data, quiet=True), {'a': {'#comment': ['\u00a0one\u00a0', 'two'], 'b': '1'}})
        else:
            print('\n### Using older version of xmltodict library. Testing without comment support. ### ... ')
            self.assertEqual(jc.parsers.xml.parse(data, quiet=True), {'a': {'b': '1'}})


if __name__ == '__main__':
    unittest.main()
