import os
import unittest
import warnings
from unittest import mock
import json
import datetime
import jc.parsers.yaml
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

try:
    import ruamel.yaml
    RUAMELYAML_INSTALLED = True
except ImportError:
    RUAMELYAML_INSTALLED = False


@unittest.skipIf(not RUAMELYAML_INSTALLED, 'ruamel.yaml library not installed')
class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-istio-sc.yaml'), 'r', encoding='utf-8') as f:
        generic_yaml_istio_sc = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-istio-sidecar.yaml'), 'r', encoding='utf-8') as f:
        generic_yaml_istio_sidecar = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-anchors.yaml'), 'r', encoding='utf-8') as f:
        generic_yaml_anchors = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-complex-keys.yaml'), 'r', encoding='utf-8') as f:
        generic_yaml_complex_keys = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-alias-escapes.yaml'), 'r', encoding='utf-8') as f:
        generic_yaml_alias_escapes = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-istio-sc.json'), 'r', encoding='utf-8') as f:
        generic_yaml_istio_sc_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-istio-sidecar.json'), 'r', encoding='utf-8') as f:
        generic_yaml_istio_sidecar_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/yaml-anchors.json'), 'r', encoding='utf-8') as f:
        generic_yaml_anchors_json = json.loads(f.read())


    def test_yaml_nodata(self):
        """
        Test the YAML parser with no data
        """
        self.assertEqual(jc.parsers.yaml.parse('', quiet=True), [])

    def test_yaml_istio_sc(self):
        """
        Test the Istio SC yaml file
        """
        self.assertEqual(jc.parsers.yaml.parse(self.generic_yaml_istio_sc, quiet=True), self.generic_yaml_istio_sc_json)

    def test_yaml_istio_sidecar(self):
        """
        Test the Istio Sidecar yaml file
        """
        self.assertEqual(jc.parsers.yaml.parse(self.generic_yaml_istio_sidecar, quiet=True), self.generic_yaml_istio_sidecar_json)

    def test_yaml_datetime(self):
        """
        Test yaml file with datetime object (should convert to a string)
        """
        data = 'deploymentTime: 2022-04-18T11:12:47'
        expected = [{"deploymentTime":"2022-04-18T11:12:47"}]
        self.assertEqual(jc.parsers.yaml.parse(data, quiet=True), expected)

    def test_yaml_equalsign(self):
        """
        Test yaml file with a value that starts with a literal equal sign "=" (should convert to a string)
        """
        data = 'key: ='
        expected = [{"key":"="}]
        self.assertEqual(jc.parsers.yaml.parse(data, quiet=True), expected)

    def test_yaml_anchors(self):
        """
        Test yaml file with anchors, aliases and merge keys
        """
        self.assertEqual(jc.parsers.yaml.parse(self.generic_yaml_anchors, quiet=True), self.generic_yaml_anchors_json)

    def test_yaml_repeated_aliases(self):
        """
        Test yaml file with a mapping referenced many times
        """
        data = 'd: &d {a: 1, b: [x, y]}\nl: [' + ', '.join(['*d'] * 500) + ']\n'
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(len(result[0]['l']), 500)
        self.assertEqual(result[0]['l'][499], {'a': 1, 'b': ['x', 'y']})

    def test_yaml_alias_expansion_limit(self):
        """
        Test yaml file with nested aliases that expand far beyond the input size
        """
        lines = ['a0: &a0 [x, x, x, x, x, x, x, x, x, x]']
        for i in range(1, 10):
            lines.append('a%d: &a%d [%s]' % (i, i, ', '.join(['*a%d' % (i - 1)] * 10)))
        data = '\n'.join(lines) + '\n'
        self.assertRaises(ParseError, jc.parsers.yaml.parse, data, quiet=True)
        self.assertRaises(ParseError, jc.parsers.yaml.parse, data, raw=True, quiet=True)

    def test_yaml_complex_keys(self):
        """
        Test yaml file with sequences and mappings used as keys and a set
        """
        result = jc.parsers.yaml.parse(self.generic_yaml_complex_keys, quiet=True)
        keys = list(result[0])
        self.assertEqual(keys[:3], ['name', 'env', ('web', 'prod')])
        self.assertEqual(dict(keys[3]), {'host': 'web', 'env': 'prod'})
        self.assertEqual(keys[4:], [('web', 'dev'), 'tags'])
        self.assertEqual(list(result[0].values())[:5], ['web', 'prod', '10.0.0.1', '10.0.0.2', '10.0.0.3'])
        self.assertEqual(list(result[0]['tags']), ['web', ('web', 'prod')])

    def test_yaml_alias_in_key_and_set_expansion_limit(self):
        """
        Test yaml file with many aliases of one string in a sequence or
        mapping that is used as a key and in a set. These are checked
        without building their text.
        """
        comments = ruamel.yaml.comments
        templates = (
            '? [{0}]\n: 1\n',
            '? {{{1}}}\n: 1\n',
            't: !!set {{? [{0}]}}\n'
        )
        for template in templates:
            for aliases, too_large in ((1000, False), (8000, True)):
                data = 's: &s ' + 'x' * 40000 + '\n' + template.format(
                    '*s , ' * aliases,
                    ''.join('k%d: *s , ' % i for i in range(aliases))
                )
                with self.subTest(template=template, aliases=aliases), \
                     mock.patch.object(comments.CommentedKeySeq, '__repr__', side_effect=AssertionError), \
                     mock.patch.object(comments.CommentedKeyMap, '__repr__', side_effect=AssertionError), \
                     mock.patch.object(comments.CommentedSet, '__repr__', side_effect=AssertionError):
                    if too_large:
                        self.assertRaises(ParseError, jc.parsers.yaml.parse, data, quiet=True)
                    else:
                        self.assertEqual(len(jc.parsers.yaml.parse(data, quiet=True)[0]), 2)

    def test_yaml_alias_expansion_limit_escapes(self):
        """
        Test yaml file with aliases to a string that is longer in the output,
        where each of its characters is written as an escape
        """
        data = self.generic_yaml_alias_escapes
        self.assertRaises(ParseError, jc.parsers.yaml.parse, data, quiet=True)
        self.assertRaises(ParseError, jc.parsers.yaml.parse, data, raw=True, quiet=True)
        # DEL, a C1 control and a double quote in place of NUL
        for escape in (r'\x7f', r'\N', r'\"'):
            escaped = data.replace(r'\0', escape)
            self.assertRaises(ParseError, jc.parsers.yaml.parse, escaped, quiet=True)
        # a string with a tag
        tagged = data.replace('&a "', '&a !t "')
        self.assertRaises(ParseError, jc.parsers.yaml.parse, tagged, quiet=True)
        # the same file with a string of letters is within the limit
        result = jc.parsers.yaml.parse(data.replace(r'\0', 'x'), quiet=True)
        self.assertEqual(result[0][0], 'x' * 200)
        self.assertEqual(len(result[0][3]), 24)

    def test_yaml_reused_anchor_no_warning(self):
        """
        Test yaml file that reuses an anchor name does not write a warning
        """
        data = 'a: &x 1\nb: &x 2\nc: *x\n'
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(result, [{'a': 1, 'b': 2, 'c': 2}])
        self.assertEqual([str(w.message) for w in caught], [])

    def test_yaml_no_side_effects(self):
        """
        Test 'yaml' leaves the ruamel.yaml classes unchanged for other code
        in the same process
        """
        data = 'a: 2022-04-18\nb: =\n'
        # official_plug_ins() was added in ruamel.yaml 0.15.x
        plug_ins = getattr(ruamel.yaml.YAML, 'official_plug_ins', None)
        constructors = ruamel.yaml.constructor.SafeConstructor.yaml_constructors.copy()
        self.assertEqual(jc.parsers.yaml.parse(data, quiet=True), [{'a': '2022-04-18', 'b': '='}])
        self.assertIs(getattr(ruamel.yaml.YAML, 'official_plug_ins', None), plug_ins)
        self.assertEqual(ruamel.yaml.constructor.SafeConstructor.yaml_constructors, constructors)
        self.assertEqual(ruamel.yaml.YAML().load('a: 2022-04-18\n')['a'], datetime.date(2022, 4, 18))

    def test_yaml_non_finite(self):
        """
        Test 'yaml' with nan and inf values: they are null
        """
        data = 'a: .nan\nb: -.inf\nc: [.inf, 1.5, 1e400]\nd: !!float .NaN\ne: 2.5\nf: nan\n'
        expected = [{'a': None, 'b': None, 'c': [None, 1.5, None], 'd': None, 'e': 2.5, 'f': 'nan'}]
        self.assertEqual(jc.parsers.yaml.parse(data, quiet=True), expected)


    def test_yaml_plain_types(self):
        """
        Test 'yaml' loads plain dictionaries and lists, keeps the mapping's
        own keys before merged keys, and loads anchored booleans as booleans
        """
        data = 'a: &a {x: 1, y: 2}\nb: {z: 3, y: 4, <<: *a}\nc: [&t true, *t, &f false, *f]\n'
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(result, [{'a': {'x': 1, 'y': 2}, 'b': {'z': 3, 'y': 4, 'x': 1}, 'c': [True, True, False, False]}])
        self.assertIs(type(result[0]), dict)
        self.assertIs(type(result[0]['b']), dict)
        self.assertIs(type(result[0]['c']), list)
        self.assertEqual(list(result[0]['b']), ['z', 'y', 'x'])
        self.assertEqual([type(x) for x in result[0]['c']], [bool, bool, bool, bool])

    def test_yaml_unknown_tags(self):
        """
        Test 'yaml' loads values with unknown tags as if they had no tag
        """
        data = 'a: !foo bar\nb: !foo [1, 2]\nc: !foo {x: 1}\n'
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(result, [{'a': 'bar', 'b': [1, 2], 'c': {'x': 1}}])
        self.assertIs(type(result[0]['a']), str)

    def test_yaml_many_merges_of_one_anchor(self):
        """
        Test 'yaml' with many mappings that merge one anchor (quadratic time
        with the round-trip loader)
        """
        data = 'a: &a {x: 1}\nb:\n' + '- <<: *a\n' * 8000
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(len(result[0]['b']), 8000)
        self.assertEqual(result[0]['b'][7999], {'x': 1})

    def test_yaml_comments_ending_in_nel(self):
        """
        Test 'yaml' with comments that end with NEL instead of a line feed
        """
        data = 'a: 1\n' + '#\x85' * 3200
        self.assertEqual(jc.parsers.yaml.parse(data, quiet=True), [{'a': 1}])

    def test_yaml_merge_chain_expansion_limit(self):
        """
        Test 'yaml' with a chain of mappings that each merge the one before
        it, which copies far more keys than the input size allows
        """
        keys = ', '.join('%s%d: 1' % ('k' * 1000, i) for i in range(200))
        data = 'm0: &m0 {' + keys + '}\n' + ''.join('m%d: &m%d {<<: *m%d}\n' % (i, i, i - 1) for i in range(1, 3001))
        # refused while the document loads, before the check of the output
        with mock.patch('jc.utils.expansion_check'):
            self.assertRaises(ParseError, jc.parsers.yaml.parse, data, quiet=True)

    def test_yaml_merge_repeated_source(self):
        """
        Test 'yaml' with a merge list that repeats one mapping many times
        """
        data = 'a: &a {' + ','.join(map(str, range(4000))) + '}\nb: {<<: [' + ','.join(['*a'] * 8000) + '], c: 1}\n'
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(len(result[0]['b']), 4001)
        self.assertEqual(list(result[0]['b'])[:2], ['c', '0'])

    def test_yaml_merge_within_expansion_limit(self):
        """
        Test 'yaml' with many merges of one anchor whose output is within
        the expansion limit
        """
        data = 'a: &a {' + ', '.join('key%d: v' % i for i in range(1500)) + '}\n' + ''.join('m%d: {<<: *a}\n' % i for i in range(700))
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(len(result[0]), 701)
        self.assertEqual(result[0]['m699'], result[0]['a'])
        self.assertEqual(result[0]['m699']['key1499'], 'v')

    def test_yaml_key_names(self):
        """
        Test 'yaml' loads number, boolean and null keys as their JSON names
        """
        data = '1: a\ntrue: b\nnull: c\n1.5: d\nx: {22: e, 0x10: f}\no: !!omap [3: g]\ns: !!set {? 4}\n'
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(result, [{'1': 'a', 'true': 'b', 'null': 'c', '1.5': 'd', 'x': {'22': 'e', '16': 'f'}, 'o': {'3': 'g'}, 's': {'4'}}])
        self.assertEqual([type(k) for k in result[0]], [str] * 7)

    def test_yaml_key_name_clash(self):
        """
        Test 'yaml' with two keys of one mapping that have the same JSON name
        """
        for data in ('22: a\n"22": b\n',
                     'a: {true: x, "true": y}\n',
                     '~: a\n"null": b\n',
                     'd: &d {22: allow}\nports: {<<: *d, "22": deny}\n',
                     'd: &d {22: allow}\ne: &e {"22": deny}\nports: {<<: [*d, *e]}\n',
                     'o: !!omap [22: a, "22": b]\n'):
            with self.subTest(data=data):
                self.assertRaises(ParseError, jc.parsers.yaml.parse, data, quiet=True)
        # the same key twice is a duplicate key, and a merged key is
        # replaced by the same key in the mapping
        self.assertRaises(ruamel.yaml.constructor.DuplicateKeyError, jc.parsers.yaml.parse, '22: a\n0x16: b\n', quiet=True)
        data = 'd: &d {22: allow, 23: allow}\nports: {<<: *d, 0x16: deny}\n'
        self.assertEqual(jc.parsers.yaml.parse(data, quiet=True)[0]['ports'], {'22': 'deny', '23': 'allow'})

    def test_yaml_integer_keys_same_hash(self):
        """
        Test 'yaml' with integer keys that all have the same hash value
        """
        data = 'a: &a {' + ', '.join(str((2**61 - 1) * i) for i in range(1, 8001)) + '}\nb: [' + ', '.join(['*a'] * 50) + ']\n'
        result = jc.parsers.yaml.parse(data, quiet=True)
        self.assertEqual(len(result[0]['a']), 8000)
        self.assertEqual(list(result[0]['a'])[:2], ['2305843009213693951', '4611686018427387902'])
        self.assertEqual(json.loads(json.dumps(result))[0]['b'][49], dict.fromkeys(result[0]['a']))


if __name__ == '__main__':
    unittest.main()
