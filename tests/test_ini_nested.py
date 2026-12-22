import os
import sys
import unittest
from pathlib import Path
from jc.exceptions import ParseError
import jc.parsers.ini
import jc.parsers.ini_nested

sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    def test_ini_nested_nodata(self):
        """
        Test 'ini_nested' with no data, whitespace, and comments only
        """
        test_utils.run_no_data(self, __file__, {})
        self.assertEqual(jc.parsers.ini_nested.parse('   \n\t\n', quiet=True), {})
        self.assertEqual(jc.parsers.ini_nested.parse('# comment\n; comment\n', quiet=True), {})
        self.assertEqual(jc.parsers.ini_nested.parse('\ufeff', quiet=True), {})

    def test_ini_nested_all_fixtures(self):
        """
        Test 'ini_nested' with all generic fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_ini_nested_matches_ini_on_flat_fixtures(self):
        """
        Test 'ini_nested' matches 'ini' on standard flat INI fixtures (raw and processed)
        """
        fixtures_dir = Path(THIS_DIR) / 'fixtures' / 'generic'
        ini_files = sorted(fixtures_dir.glob('ini-*.ini'))
        self.assertTrue(ini_files)
        for path in ini_files:
            data = path.read_text(encoding='utf-8')
            with self.subTest(fixture=path.name):
                self.assertEqual(
                    jc.parsers.ini_nested.parse(data, quiet=True),
                    jc.parsers.ini.parse(data, quiet=True)
                )
                self.assertEqual(
                    jc.parsers.ini_nested.parse(data, raw=True, quiet=True),
                    jc.parsers.ini.parse(data, raw=True, quiet=True)
                )

    def test_ini_nested_order_and_merging(self):
        """
        Test child sections before parent sections, repeated sections, and duplicate keys
        """
        data = '''
[Containments][1][Applets][26]
plugin = org.kde.plasma_applet_dict

[Containments][1]
plugin = org.kde.plasma.folder
immutability = 1

[Containments][1][Applets][26]
immutability = 1
plugin = org.kde.plasma_applet_dict_v2
'''
        expected = {
            'Containments': {
                '1': {
                    'Applets': {
                        '26': {
                            'plugin': 'org.kde.plasma_applet_dict_v2',
                            'immutability': '1'
                        }
                    },
                    'plugin': 'org.kde.plasma.folder',
                    'immutability': '1'
                }
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_key_section_collision(self):
        """
        Test section data takes precedence over a same-named key in either order
        """
        data_key_first = '''
top = scalar
[top][sub]
k = v

[a]
b = scalar
keep = yes
[a][b]
c = nested
'''
        data_section_first = '''
[top][sub]
k = v

[a][b]
c = nested
[a]
b = scalar
keep = yes
'''
        expected = {
            'top': {'sub': {'k': 'v'}},
            'a': {'b': {'c': 'nested'}, 'keep': 'yes'}
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data_key_first, quiet=True), expected)
        self.assertEqual(jc.parsers.ini_nested.parse(data_section_first, quiet=True), expected)

    def test_ini_nested_top_level_key_with_brackets(self):
        """
        Test top-level keys containing '][' are not split into nested sections
        """
        data = 'foo][bar = baz\n[a][b]\nx = 1\n'
        expected = {
            'foo][bar': 'baz',
            'a': {'b': {'x': '1'}}
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_raw_vs_processed(self):
        """
        Test raw=True preserves quotes and None values at nested depths,
        while raw=False strips outer quotes and converts None to empty string
        """
        data = '''
top = "quoted"
top_novalue
[a][b][c]
dq = "double"
sq = 'single'
empty =
novalue
'''
        expected_raw = {
            'top': '"quoted"',
            'top_novalue': None,
            'a': {
                'b': {
                    'c': {
                        'dq': '"double"',
                        'sq': "'single'",
                        'empty': '',
                        'novalue': None
                    }
                }
            }
        }
        expected_proc = {
            'top': 'quoted',
            'top_novalue': '',
            'a': {
                'b': {
                    'c': {
                        'dq': 'double',
                        'sq': 'single',
                        'empty': '',
                        'novalue': ''
                    }
                }
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, raw=True, quiet=True), expected_raw)
        self.assertEqual(jc.parsers.ini_nested.parse(data, raw=False, quiet=True), expected_proc)

    def test_ini_nested_delimiters(self):
        """
        Test '=' and ':' delimiters, including keys containing ':' before '='
        """
        data = '''
[ActionPlugins][0]
RightButton;NoModifier=org.kde.contextmenu
wheel:Vertical;NoModifier=org.kde.switchdesktop
url = http://example.com:8080/path
port: 8000
query: a=b
spaced : c=d
occupation:"Engineer"
x=
y:
z
'''
        expected = {
            'ActionPlugins': {
                '0': {
                    'RightButton;NoModifier': 'org.kde.contextmenu',
                    'wheel:Vertical;NoModifier': 'org.kde.switchdesktop',
                    'url': 'http://example.com:8080/path',
                    'port': '8000',
                    'query': 'a=b',
                    'spaced': 'c=d',
                    'occupation': 'Engineer',
                    'x': '',
                    'y': '',
                    'z': ''
                }
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_multiline_values(self):
        """
        Test multi-line values with blank lines, comments, indented section-like
        lines, uniform key indentation, and indented lines after valueless keys
        """
        data = (
            '[user][1]\n'
            'bio = first line\n'
            '\t#\n'
            '\t[user][2]\n'
            '\trole = admin\n'
            '\n'
            '\tlast line\n'
            '\n'
            '[user][2]\n'
            '  a = 1\n'
            '  b = 2\n'
            '    cont\n'
            '  flag\n'
            '    after_flag = ok\n'
        )
        expected = {
            'user': {
                '1': {
                    'bio': 'first line\n[user][2]\nrole = admin\n\nlast line'
                },
                '2': {
                    'a': '1',
                    'b': '2\ncont',
                    'flag': '',
                    'after_flag': 'ok'
                }
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_empty_key_errors(self):
        """
        Test lines with a delimiter and no key raise ParseError immediately
        """
        for data in ('[a][b]\nx=1\n=oops\n y\n: z\n', 'x=1\n=oops\n', '[a]\n  = oops\n', '[a]\n: z\n'):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.ini_nested.parse(data, quiet=True)

        many_bad = '[a][b]\nx=1\n' + '=oops\n' * 20000
        with self.assertRaises(ParseError):
            jc.parsers.ini_nested.parse(many_bad, quiet=True)

    def test_ini_nested_empty_section_errors(self):
        """
        Test empty section headers and empty nested segments raise ParseError
        """
        for data in ('[]\nx=1\n', '[a][]\nx=1\n', '[][a]\nx=1\n', '[a][][b]\nx=1\n'):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.ini_nested.parse(data, quiet=True)

    def test_ini_nested_utf8_bom_and_crlf(self):
        """
        Test UTF-8 BOM stripping and CRLF line endings
        """
        data = '\ufeff[Top][Sub]\r\nkey = "val"\r\n[Top][Other]\r\nx = 1\r\n'
        expected = {
            'Top': {
                'Sub': {'key': 'val'},
                'Other': {'x': '1'}
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_non_ascii_whitespace(self):
        """
        Test non-ASCII whitespace and U+2028 are preserved inside values
        """
        data = '[a][b]\nnbsp = \u00a0hello\u00a0\nsep = first\u2028second\n'
        expected = {
            'a': {
                'b': {
                    'nbsp': '\u00a0hello\u00a0',
                    'sep': 'first\u2028second'
                }
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_immutable_group_flag(self):
        """
        Test trailing [$i] group flags are stripped and lone [$i] headers are ignored
        """
        data = '''
[$i]
top = 1

[Group][$i]
a = 1

[Top][Middle][$i]
b = 2

[Group]
c = 3

[EmptyImmutable][$i]
'''
        expected = {
            'top': '1',
            'Group': {'a': '1', 'c': '3'},
            'Top': {'Middle': {'b': '2'}},
            'EmptyImmutable': {}
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.ini_nested.parse('[$i]\n', quiet=True), {})
        self.assertEqual(
            jc.parsers.ini_nested.parse('[$i]\n[Group]\nk = v\n', quiet=True),
            {'Group': {'k': 'v'}}
        )
        with self.assertRaises(ParseError):
            jc.parsers.ini_nested.parse('[][$i]\nx=1\n', quiet=True)

    def test_ini_nested_key_flags_locales_and_escapes(self):
        """
        Test KConfig key flags and locale suffixes stay in key names and
        KConfig escape sequences are kept literal
        """
        data = (
            '[Desktop Entry]\n'
            'Exec[$e]=/usr/bin/app\n'
            'Name[de]=Hauptfenster\n'
            'Name[pt_BR]=Janela Principal\n'
            'Label=a\\sb\\tc\\nd\\x20\n'
        )
        expected = {
            'Desktop Entry': {
                'Exec[$e]': '/usr/bin/app',
                'Name[de]': 'Hauptfenster',
                'Name[pt_BR]': 'Janela Principal',
                'Label': r'a\sb\tc\nd\x20'
            }
        }
        self.assertEqual(jc.parsers.ini_nested.parse(data, quiet=True), expected)

    def test_ini_nested_delimiter_differs_from_ini(self):
        """
        Test colon-and-equals delimiter precedence differs from --ini
        """
        data = '[s]\nkey:value=1\n'
        self.assertEqual(
            jc.parsers.ini_nested.parse(data, quiet=True),
            {'s': {'key:value': '1'}}
        )
        self.assertEqual(
            jc.parsers.ini.parse(data, quiet=True),
            {'s': {'key': 'value=1'}}
        )

    def test_ini_nested_deep_nesting_no_recursion_error(self):
        """
        Test deeply nested sections do not hit Python's recursion limit
        """
        header = ''.join(f'[s{i}]' for i in range(1500))
        data = f'{header}\nk = "v"\n'
        result = jc.parsers.ini_nested.parse(data, quiet=True)
        node = result
        for i in range(1500):
            node = node[f's{i}']
        self.assertEqual(node, {'k': 'v'})


if __name__ == '__main__':
    unittest.main()
