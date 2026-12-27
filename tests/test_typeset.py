import unittest
import os
import sys
import json
import shlex
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc.parsers.typeset


THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# Execute these steps for standard tests:
# - Save this file as `test_{parser_name}.py` since the helper methods extract parser names from the filename.
# - Organize fixtures in `tests/fixtures` for optimal structure.
# - Format fixtures as follows (using double dashes):
#     - `{parser_name}--{some_test_description}.out` for command output.
#     - `{parser_name}--{some_test_description}.json` for expected JSON after parsing.


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--numeric-first-key.out'), 'r', encoding='utf-8') as f:
        generic_numeric_first_key = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--numeric-first-key.json'), 'r', encoding='utf-8') as f:
        generic_numeric_first_key_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--long-array-like-value.out'), 'r', encoding='utf-8') as f:
        generic_long_array_like_value = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--long-array-like-value.json'), 'r', encoding='utf-8') as f:
        generic_long_array_like_value_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--plain-empty-value.out'), 'r', encoding='utf-8') as f:
        generic_plain_empty_value = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--plain-empty-value.json'), 'r', encoding='utf-8') as f:
        generic_plain_empty_value_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--posix-multiline-values.out'), 'r', encoding='utf-8') as f:
        generic_posix_multiline_values = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--posix-multiline-values.json'), 'r', encoding='utf-8') as f:
        generic_posix_multiline_values_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--functions.out'), 'r', encoding='utf-8') as f:
        generic_functions = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/typeset--functions.json'), 'r', encoding='utf-8') as f:
        generic_functions_json = json.loads(f.read())

    def test_typeset_nodata(self):
        """
        Test 'typeset' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_typeset_all_fixtures(self):
        """
        Test 'typeset' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_typeset_long_array_like_value(self):
        """
        Test 'declare -p' output with a long scalar value that looks like array definitions
        """
        self.assertEqual(jc.parsers.typeset.parse(self.generic_long_array_like_value, quiet=True), self.generic_long_array_like_value_json)

    def test_typeset_values_with_equals_and_quotes(self):
        """
        Test 'typeset' scalar values containing '=', quotes, parentheses, and spaces
        """
        data = 'declare -- q="a=b c=\\"d\\" (e) \\$f"\nq=\'a=b c="d" (e) $f\'\ndeclare -- t=$\'x=1\\ty\'\ndeclare -- w="declare -x a b"\ndeclare -x FOO'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['q', 'q', 't', 'w', 'FOO'])
        self.assertEqual([x['value'] for x in result], ['a=b c="d" (e) $f', 'a=b c="d" (e) $f', 'x=1\ty', 'declare -x a b', None])
        self.assertEqual([x['type'] for x in result], ['variable'] * 5)

    def test_typeset_array_values_like_array_definitions(self):
        """
        Test 'typeset' arrays with element values that look like array definitions
        """
        data = 'declare -A colors=([red]="#f00" [mix]="r=([1]=g)" )\ntypeset -a arr=( \'k=([x]=y)\' plain )\ntypeset -A opts=( [mode]=\'a=(b)\' [x]=y )'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['colors', 'arr', 'opts'])
        self.assertEqual([x['type'] for x in result], ['associative', 'array', 'associative'])
        self.assertEqual([x['value'] for x in result], [{'red': '#f00', 'mix': 'r=([1]=g)'}, ['k=([x]=y)', 'plain'], {'mode': 'a=(b)', 'x': 'y'}])


    def test_typeset_ansi_c_quote_in_array_values(self):
        """
        Test 'declare -p' arrays with $'...' values that contain quotes and
        text in the form of other elements
        """
        data = "declare -A roles=([dave]=$'guest\\n\\' [carol]=\\'admin' [alice]=\"admin\" )\ndeclare -a notes=([0]=\"a\" [1]=$'b\\n\\' [9]=\\'c' [2]=\"z\")"
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual(result[0]['value'], {'dave': "guest\n' [carol]='admin", 'alice': 'admin'})
        self.assertEqual(result[1]['value'], ['a', "b\n' [9]='c", 'z'])

    def test_typeset_ansi_c_non_ascii(self):
        """
        Test 'declare -p' $'...' values with non-ASCII text (bash in a UTF-8
        locale, bash in the C locale, zsh, and ksh)
        """
        data = "declare -- a=$'café\\n'\ndeclare -- b=$'caf\\303\\251\\n'\ntypeset c=$'日本\\n語'\nd=$'caf\\u[e9]\\n'\ne=$'caf\\xc3\\xa9\\n'\ndeclare -a f=([0]=$'x\\n\\303\\251')"
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['value'] for x in result], ['café\n', 'café\n', '日本\n語', 'café\n', 'café\n', ['x\né']])

    def test_typeset_ansi_c_control_characters(self):
        """
        Test 'declare -p' $'...' values with control characters (bash, zsh,
        and ksh)
        """
        data = "declare -- a=$'\\E[31mred\\E[0m'\ntypeset b=$'\\C-[[0m\\C-A\\C-?'\nc=$'\\E[0m\\x01'\ntypeset m=$'\\M-C\\M-)\\M-\\C-?'\ndeclare -- d=$'1\\0057\\177'\ndeclare -- e=$'a\\\\303\\a'"
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['value'] for x in result], ['\x1b[31mred\x1b[0m', '\x1b[0m\x01\x7f', '\x1b[0m\x01', 'é\\xff', '1\x057\x7f', 'a\\303\x07'])

    def test_typeset_ansi_c_in_double_quoted_array_value(self):
        """
        Test 'declare -p' array where a double-quoted value contains $'
        """
        data = 'declare -A roles=([dave]="\\$\'\\" [carol]=\\"admin\\" [x]=\\"\'" [alice]="admin" )'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual(sorted(result[0]['value']), ['alice', 'dave'])
        self.assertEqual(result[0]['value']['alice'], 'admin')

    def test_typeset_ansi_c_array_raw(self):
        """
        Test 'declare -p' array with $'...' values containing quotes in raw mode
        """
        data = "declare -a notes=([0]=\"a\" [1]=$'it\\'s\\n')"
        result = jc.parsers.typeset.parse(data, raw=True, quiet=True)
        self.assertEqual(result[0]['value'], ['a', "it\\'s\\n"])

    def test_typeset_ansi_c_bare_array(self):
        """
        Test zsh/ksh bare-value array with $'...' values containing quotes
        """
        data = "typeset -a arr=( a 'b c' $'d\\n\\' e=\\'f' )"
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual(result[0]['value'], ['a', 'b c', "d\n' e='f"])

    def test_typeset_numeric_first_key_associative(self):
        """
        Test 'declare -p' associative arrays declared with -A whose first key is a number
        """
        self.assertEqual(jc.parsers.typeset.parse(self.generic_numeric_first_key, quiet=True), self.generic_numeric_first_key_json)

    def test_typeset_shell_split_like_shlex(self):
        """
        Test 'typeset' array word splitting against shlex.split(). Inside
        double quotes, bash also treats a backslash before `$` and `` ` `` as an
        escape, which shlex does not: see test_typeset_double_quoted_escapes.
        """
        samples = [
            '', '  ', 'a b', '[0]="a b" [1]=c', "[0]='a \\ b' [1]=\"x\\\"y\"",
            'a"b c"d', "a'b c'd", '"\\\\" "\\n"', 'a\\ b\\\\ c', "'' \"\"",
            '\ta\r\nb\xa0c', '[k]="v" [a=b]="c"', '"a\\"', '"a', "'a", 'a\\', '"a\\',
            '[0]="' + 'x' * 1000 + '"'
        ]
        for sample in samples:
            with self.subTest(sample=sample):
                try:
                    expected = shlex.split(sample)
                except ValueError as e:
                    expected = str(e)
                try:
                    result = jc.parsers.typeset._shell_split(sample)
                except ValueError as e:
                    result = str(e)
                self.assertEqual(result, expected)

    def test_typeset_double_quoted_escapes(self):
        """
        Test 'declare -p' double-quoted values with backslash escapes (bash 5.3),
        and a $'...' value that starts and ends with a double quote
        """
        data = (
            'declare -- x="say \\"hi\\" \\$HOME \\`cmd\\` a\\\\b \\\\n"\n'
            'declare -a a=([0]="say \\"hi\\" \\$HOME \\`cmd\\` a\\\\b \\\\n")\n'
            'declare -A A=([k]="say \\"hi\\" \\$HOME \\`cmd\\` a\\\\b \\\\n" )\n'
            'declare -- y=$\'"a\\n"\'\n'
        )
        value = 'say "hi" $HOME `cmd` a\\b \\n'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['value'] for x in result], [value, [value], {'k': value}, '"a\n"'])

        self.assertEqual(jc.parsers.typeset._shell_split('"\\$x" "\\`y\\`" "a\\\nb"'), ['$x', '`y`', 'ab'])

    def test_typeset_array_values_with_quotes(self):
        """
        Test 'declare -p' array values that start and end with a quote (bash 5.3)
        """
        data = 'declare -a x=([0]="\\"quoted\\"" [1]="\'single\'" [2]="z")\n'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual(result[0]['value'], ['"quoted"', "'single'", 'z'])

    def test_typeset_associative_keys_with_equals(self):
        """
        Test 'declare -p' associative arrays with keys that contain '=' or ']='
        """
        data = 'declare -A x=(["s]=p"]="3" ["q\\"x"]="2" [a=b]="c" [k]="v=w" [$\'t\\tu\']="4" ["s]p"]="1" )\n'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual(result[0]['value'], {'s]=p': '3', 'q"x': '2', 'a=b': 'c', 'k': 'v=w', 't\tu': '4', 's]p': '1'})
        self.assertEqual(result[0]['type'], 'associative')

    def test_typeset_plain_empty_value(self):
        """
        Test 'typeset' output without '-p', where bash prints a variable that
        is set to the empty string as 'name='
        """
        self.assertEqual(jc.parsers.typeset.parse(self.generic_plain_empty_value, quiet=True), self.generic_plain_empty_value_json)

    def test_typeset_empty_value_forms(self):
        """
        Test that a set but empty variable, an unset variable and an empty
        array are told apart
        """
        data = 'allowed_hosts=\ndeclare -- empty=""\ndeclare -x unset_var\narr=()\n'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['allowed_hosts', 'empty', 'unset_var', 'arr'])
        self.assertEqual([x['value'] for x in result], ['', '', None, []])
        self.assertEqual([x['type'] for x in result], ['variable', 'variable', 'variable', 'array'])

    def test_typeset_posix_multiline_values(self):
        """
        Test 'typeset' output of bash in POSIX mode, which prints a value with
        line breaks in single quotes over several lines
        """
        result = jc.parsers.typeset.parse(self.generic_posix_multiline_values, quiet=True)
        self.assertEqual(result, self.generic_posix_multiline_values_json)
        values = {x['name']: x['value'] for x in result}
        self.assertEqual([x['name'] for x in result].count('PATH'), 1)
        self.assertEqual([x['name'] for x in result].count('HOME'), 1)
        self.assertEqual(values['PATH'], '/usr/bin:/bin')
        self.assertEqual(values['HOME'], '/home/user')
        self.assertEqual(values['IFS'], ' \t\n')
        self.assertEqual(values['NOTES'], 'Release notes\nPATH=/opt/tools:/usr/bin\ndeclare -rx HOME=/srv/other\n\nit\'s "done" \\ $HOME')

    def test_typeset_multiline_values(self):
        """
        Test 'typeset' quoted values and array elements that span lines and
        contain text in the form of other definitions
        """
        data = (
            'PATH=/usr/bin\n'
            "msg='line 1\nPATH=/opt/tools\ndeclare -rx HOME=/srv/other\n\nit'\\''s\nexport A=1'\n"
            'declare -x old="x\ndeclare -r PATH=/opt/tools\n\\"y"\n'
            'declare -a arr=([0]="x\nPATH=/opt/tools" [1]="y")\n'
            "typeset -A map=( [k]='v\nPATH=/opt/tools' )\n"
            'PWD=/src\n'
        )
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['PATH', 'msg', 'old', 'arr', 'map', 'PWD'])
        self.assertEqual([x['value'] for x in result], [
            '/usr/bin',
            "line 1\nPATH=/opt/tools\ndeclare -rx HOME=/srv/other\n\nit's\nexport A=1",
            'x\ndeclare -r PATH=/opt/tools\n"y',
            ['x\nPATH=/opt/tools', 'y'],
            {'k': 'v\nPATH=/opt/tools'},
            '/src'
        ])
        self.assertEqual([x['readonly'] for x in result], [None, None, False, False, False, None])
        self.assertEqual([x['exported'] for x in result], [None, None, True, False, False, None])

    def test_typeset_quotes_that_do_not_span_lines(self):
        """
        Test 'typeset' lines with escaped quotes and quotes outside of a
        value, which do not continue on the next line
        """
        data = "a=it\\'s\nb=\\\"\ndeclare -- c=$'x\\'y'\ndeclare -- d=\"x\\\"y\"\nit's not a definition\ne=1\n"
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['a', 'b', 'c', 'd', 'e'])
        self.assertEqual([x['value'] for x in result], ["it's", '"', "x'y", 'x"y', '1'])

    def test_typeset_unclosed_quote(self):
        """
        Test 'typeset' output that ends inside of a quoted value: the
        remaining lines are part of that value
        """
        data = 'PATH=/usr/bin\ndeclare -x msg="line 1\nPATH=/opt/tools\ndeclare -r OTHER\n'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['PATH', 'msg'])
        self.assertEqual(result[1]['value'], '"line 1\nPATH=/opt/tools\ndeclare -r OTHER')

        data = 'declare -x msg="line 1\nOTHER\n'
        result = jc.parsers.typeset.parse(data, quiet=True)
        self.assertEqual([x['name'] for x in result], ['msg'])
        self.assertEqual(result[0]['value'], '"line 1\nOTHER')

    def test_typeset_functions(self):
        """
        Test 'typeset' with no options in bash, which prints the functions
        after the variables. Text in a function is not a variable.
        """
        result = jc.parsers.typeset.parse(self.generic_functions, quiet=True)
        self.assertEqual(result, self.generic_functions_json)
        self.assertEqual([x['value'] for x in result if x['name'] == 'PATH'], ['/usr/bin:/bin'])
        self.assertEqual([x['value'] for x in result if x['name'] == 'HOME'], ['/home/user'])
        self.assertNotIn('APP_USER', [x['name'] for x in result])
        self.assertNotIn('dirs', [x['name'] for x in result])
        self.assertEqual(result[-1]['name'], '_')

    def test_typeset_function_names(self):
        """
        Test 'typeset' with a function name that contains '=', CRLF line
        endings, trailing spaces removed, and 'declare -f' output
        """
        data = 'A=1\na=b () \n{ \n    B=2\n}\nc () \n{ \n    D=3\n}\n'
        for sample in (data, data.replace('\n', '\r\n'), data.replace(' \n', '\n')):
            with self.subTest(sample=sample):
                result = jc.parsers.typeset.parse(sample, quiet=True)
                self.assertEqual([(x['name'], x['value']) for x in result], [('A', '1')])

        data = 'function if () \n{ \n    B=2\n}\nc () \n{ \n    D=3\n}\n'
        self.assertEqual(jc.parsers.typeset.parse(data, quiet=True), [])

    def test_typeset_function_like_value(self):
        """
        Test 'typeset' with a quoted value that spans lines and has the text
        of a function start. The variables after it are still found.
        """
        samples = [
            "X='a\nx () \n{ \nit'\\''s\n}'\nY=1\n",
            'declare -- X="a\nx () \n{ \n\\"b\\" it\'s\n}"\ndeclare -- Y="1"\n',
            "X='x () \n{ \nPATH=/opt/tools'\nY=1\n"
        ]
        expected = ["a\nx () \n{ \nit's\n}", 'a\nx () \n{ \n"b" it\'s\n}', 'x () \n{ \nPATH=/opt/tools']
        for sample, value in zip(samples, expected):
            with self.subTest(sample=sample):
                result = jc.parsers.typeset.parse(sample, quiet=True)
                self.assertEqual([x['name'] for x in result], ['X', 'Y'])
                self.assertEqual([x['value'] for x in result], [value, '1'])


if __name__ == '__main__':
    unittest.main()
