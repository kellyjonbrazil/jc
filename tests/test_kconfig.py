import os
import sys
import unittest
from jc.exceptions import ParseError
import jc.parsers.kconfig

sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()


class MyTests(unittest.TestCase):

    def test_kconfig_nodata(self):
        """
        Test 'kconfig' with no data, whitespace, BOM, and # comments only
        """
        test_utils.run_no_data(self, __file__, {})
        self.assertEqual(jc.parsers.kconfig.parse('   \n\t\n', quiet=True), {})
        self.assertEqual(jc.parsers.kconfig.parse('# comment\n  # indented comment\n', quiet=True), {})
        self.assertEqual(jc.parsers.kconfig.parse('\ufeff', quiet=True), {})

    def test_kconfig_all_fixtures(self):
        """
        Test 'kconfig' with all generic fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_kconfig_order_and_merging(self):
        """
        Test child groups before parent groups, repeated groups, and duplicate keys
        """
        data = '''
[Containments][1][Applets][26]
plugin=org.kde.plasma_applet_dict

[Containments][1]
plugin=org.kde.plasma.folder
immutability=1

[Containments][1][Applets][26]
immutability=1
plugin=org.kde.plasma_applet_dict_v2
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
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_key_section_collision(self):
        """
        Test group data takes precedence over a same-named key in either order
        """
        data_key_first = '''
top=scalar
[top][sub]
k=v

[a]
b=scalar
keep=yes
[a][b]
c=nested
'''
        data_section_first = '''
[top][sub]
k=v

[a][b]
c=nested
[a]
b=scalar
keep=yes
'''
        expected = {
            'top': {'sub': {'k': 'v'}},
            'a': {'b': {'c': 'nested'}, 'keep': 'yes'}
        }
        self.assertEqual(jc.parsers.kconfig.parse(data_key_first, quiet=True), expected)
        self.assertEqual(jc.parsers.kconfig.parse(data_section_first, quiet=True), expected)

    def test_kconfig_top_level_key_with_brackets(self):
        """
        Test top-level keys containing '][' are not split into nested groups
        """
        data = 'foo][bar=baz\n[a][b]\nx=1\n'
        expected = {
            'foo][bar': 'baz',
            'a': {'b': {'x': '1'}}
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_split_only_on_first_equals(self):
        """
        Test key/value lines split only at the first '=' and never on ':'
        """
        data = (
            '[ActionPlugins][0]\n'
            'RightButton;NoModifier=org.kde.contextmenu\n'
            'wheel:Vertical;NoModifier=org.kde.switchdesktop\n'
            'key:value=1\n'
            'query: a=b=c\n'
            'url = http://example.com:8080/path\n'
            'colon_only: 8000\n'
            'x=\n'
            'bare_key\n'
        )
        expected_proc = {
            'ActionPlugins': {
                '0': {
                    'RightButton;NoModifier': 'org.kde.contextmenu',
                    'wheel:Vertical;NoModifier': 'org.kde.switchdesktop',
                    'key:value': '1',
                    'query: a': 'b=c',
                    'url': 'http://example.com:8080/path',
                    'colon_only: 8000': '',
                    'x': '',
                    'bare_key': ''
                }
            }
        }
        expected_raw = {
            'ActionPlugins': {
                '0': {
                    'RightButton;NoModifier': 'org.kde.contextmenu',
                    'wheel:Vertical;NoModifier': 'org.kde.switchdesktop',
                    'key:value': '1',
                    'query: a': 'b=c',
                    'url': 'http://example.com:8080/path',
                    'colon_only: 8000': None,
                    'x': '',
                    'bare_key': None
                }
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected_proc)
        self.assertEqual(jc.parsers.kconfig.parse(data, raw=True, quiet=True), expected_raw)

    def test_kconfig_only_hash_is_comment(self):
        """
        Test only '#' lines are comments and ';' lines are parsed as entries
        """
        data = (
            '# a real comment\n'
            '  # indented comment\n'
            '[General]\n'
            ';semi_key=val\n'
            ';semi_bare\n'
            'color=#ff0000\n'
        )
        expected = {
            'General': {
                ';semi_key': 'val',
                ';semi_bare': '',
                'color': '#ff0000'
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_no_continuation_lines(self):
        """
        Test indented lines are parsed as their own entries rather than continuations
        """
        data = (
            '[Group][1]\n'
            'first=one\n'
            '    second=two\n'
            '\t[Group][2]\n'
            '\tthird=three\n'
        )
        expected = {
            'Group': {
                '1': {
                    'first': 'one',
                    'second': 'two'
                },
                '2': {
                    'third': 'three'
                }
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_escapes_processed_vs_raw(self):
        """
        Test KConfig escapes are decoded in processed output and kept as-is in raw output
        """
        data = (
            '[Escapes][Sub]\n'
            'spaces=\\shello\\s\n'
            'controls=a\\tb\\nc\\rd\\\\e\n'
            'double_bs=\\\\n\\\\s\\\\x20\n'
            'triple_bs=\\\\\\n\\\\\\x20\n'
            'hex_ascii=\\x5bfoo\\x5d\\x20bar\n'
            'hex_utf8=caf\\xc3\\xa9 \\xe2\\x82\\xac100 \\xf0\\x9f\\x98\\x80\n'
            'hex_bad=\\x \\x2 \\xZZ \\x\\x20 \\x2\\x20 \\x20\\x\n'
            'hex_invalid_utf8=\\xff\n'
            'unknown_and_trailing=\\a\\"end\\\n'
            'quoted="keep quotes"\n'
            "single_quoted='keep single'\n"
            'novalue\n'
        )
        expected_raw = {
            'Escapes': {
                'Sub': {
                    'spaces': r'\shello\s',
                    'controls': r'a\tb\nc\rd\\e',
                    'double_bs': r'\\n\\s\\x20',
                    'triple_bs': r'\\\n\\\x20',
                    'hex_ascii': r'\x5bfoo\x5d\x20bar',
                    'hex_utf8': r'caf\xc3\xa9 \xe2\x82\xac100 \xf0\x9f\x98\x80',
                    'hex_bad': r'\x \x2 \xZZ \x\x20 \x2\x20 \x20\x',
                    'hex_invalid_utf8': r'\xff',
                    'unknown_and_trailing': '\\a\\"end\\',
                    'quoted': '"keep quotes"',
                    'single_quoted': "'keep single'",
                    'novalue': None
                }
            }
        }
        expected_proc = {
            'Escapes': {
                'Sub': {
                    'spaces': ' hello ',
                    'controls': 'a\tb\nc\rd\\e',
                    'double_bs': r'\n\s\x20',
                    'triple_bs': '\\\n\\ ',
                    'hex_ascii': '[foo] bar',
                    'hex_utf8': 'caf\u00e9 \u20ac100 \U0001f600',
                    'hex_bad': r'\x \x2 \xZZ \x  \x2   \x',
                    'hex_invalid_utf8': '\ufffd',
                    'unknown_and_trailing': '\\a\\"end\\',
                    'quoted': '"keep quotes"',
                    'single_quoted': "'keep single'",
                    'novalue': ''
                }
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, raw=True, quiet=True), expected_raw)
        self.assertEqual(jc.parsers.kconfig.parse(data, raw=False, quiet=True), expected_proc)

    def test_kconfig_group_and_key_escapes(self):
        """
        Test KConfig escapes in group and key names are decoded in processed
        output after splitting, and kept as-is in raw output
        """
        data = (
            '[file:///home/user/a\\x5b1\\x5d.txt]\n'
            'k=v4\n'
            '\n'
            '[General]\n'
            'key\\x3dwith\\x5bbr\\x5d=v1\n'
            '\\slead\\s=val\n'
            '\n'
            '[Outer\\x5d\\x5bInner][Sub\\s1]\n'
            'caf\\xc3\\xa9=\\xc3\\xa9\n'
            '\n'
            '[Same]\n'
            'a=1\n'
            '[Sam\\x65]\n'
            'b=2\n'
        )
        expected_raw = {
            r'file:///home/user/a\x5b1\x5d.txt': {'k': 'v4'},
            'General': {
                r'key\x3dwith\x5bbr\x5d': 'v1',
                r'\slead\s': 'val'
            },
            r'Outer\x5d\x5bInner': {
                r'Sub\s1': {
                    r'caf\xc3\xa9': r'\xc3\xa9'
                }
            },
            'Same': {'a': '1'},
            r'Sam\x65': {'b': '2'}
        }
        expected_proc = {
            'file:///home/user/a[1].txt': {'k': 'v4'},
            'General': {
                'key=with[br]': 'v1',
                ' lead ': 'val'
            },
            'Outer][Inner': {
                'Sub 1': {
                    'caf\u00e9': '\u00e9'
                }
            },
            'Same': {'a': '1', 'b': '2'}
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, raw=True, quiet=True), expected_raw)
        self.assertEqual(jc.parsers.kconfig.parse(data, raw=False, quiet=True), expected_proc)

    def test_kconfig_immutable_group_flag(self):
        """
        Test trailing [$i] group flags are stripped and lone [$i] headers are ignored
        """
        data = '''
[$i]
top=1

[Group][$i]
a=1

[Top][Middle][$i]
b=2

[Group]
c=3

[EmptyImmutable][$i]
'''
        expected = {
            'top': '1',
            'Group': {'a': '1', 'c': '3'},
            'Top': {'Middle': {'b': '2'}},
            'EmptyImmutable': {}
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)
        self.assertEqual(jc.parsers.kconfig.parse('[$i]\n', quiet=True), {})
        self.assertEqual(
            jc.parsers.kconfig.parse('[$i]\n[Group]\nk=v\n', quiet=True),
            {'Group': {'k': 'v'}}
        )
        with self.assertRaises(ParseError):
            jc.parsers.kconfig.parse('[][$i]\nx=1\n', quiet=True)

    def test_kconfig_key_flags_and_locales(self):
        """
        Test KConfig key flags and locale suffixes stay part of the key name
        """
        data = (
            '[Desktop Entry]\n'
            'Exec[$e]=/usr/bin/app\n'
            'Name[de]=Hauptfenster\n'
            'Name[pt_BR]=Janela Principal\n'
        )
        expected = {
            'Desktop Entry': {
                'Exec[$e]': '/usr/bin/app',
                'Name[de]': 'Hauptfenster',
                'Name[pt_BR]': 'Janela Principal'
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_empty_key_errors(self):
        """
        Test lines starting with '=' raise ParseError immediately
        """
        for data in ('[a][b]\nx=1\n=oops\n', 'x=1\n=oops\n', '[a]\n  = oops\n'):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.kconfig.parse(data, quiet=True)

        many_bad = '[a][b]\nx=1\n' + '=oops\n' * 20000
        with self.assertRaises(ParseError):
            jc.parsers.kconfig.parse(many_bad, quiet=True)

    def test_kconfig_empty_section_errors(self):
        """
        Test empty group headers and empty nested segments raise ParseError
        """
        for data in ('[]\nx=1\n', '[a][]\nx=1\n', '[][a]\nx=1\n', '[a][][b]\nx=1\n'):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.kconfig.parse(data, quiet=True)

    def test_kconfig_utf8_bom_and_crlf(self):
        """
        Test UTF-8 BOM stripping and CRLF line endings
        """
        data = '\ufeff[Top][Sub]\r\nkey=val\r\n[Top][Other]\r\nx=1\r\n'
        expected = {
            'Top': {
                'Sub': {'key': 'val'},
                'Other': {'x': '1'}
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_non_ascii_whitespace(self):
        """
        Test non-ASCII whitespace and U+2028 are preserved inside values
        """
        data = '[a][b]\nnbsp=\u00a0hello\u00a0\nsep=first\u2028second\n'
        expected = {
            'a': {
                'b': {
                    'nbsp': '\u00a0hello\u00a0',
                    'sep': 'first\u2028second'
                }
            }
        }
        self.assertEqual(jc.parsers.kconfig.parse(data, quiet=True), expected)

    def test_kconfig_deep_nesting_no_recursion_error(self):
        """
        Test deeply nested groups do not hit Python's recursion limit
        """
        header = ''.join(f'[s{i}]' for i in range(1500))
        data = f'{header}\nk=\\sv\\s\n'
        result = jc.parsers.kconfig.parse(data, quiet=True)
        node = result
        for i in range(1500):
            node = node[f's{i}']
        self.assertEqual(node, {'k': ' v '})


if __name__ == '__main__':
    unittest.main()
