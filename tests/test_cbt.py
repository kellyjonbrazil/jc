import json
import os
import unittest
from jc.exceptions import ParseError
import jc.parsers.cbt

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-single.out'), 'r', encoding='utf-8') as f:
        single = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-multiple-columns.out'), 'r', encoding='utf-8') as f:
        multiple_columns = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-multiple-rows.out'), 'r', encoding='utf-8') as f:
        multiple_rows = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-single.json'), 'r', encoding='utf-8') as f:
        single_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-multiple-columns.json'), 'r', encoding='utf-8') as f:
        multiple_columns_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-multiple-rows.json'), 'r', encoding='utf-8') as f:
        multiple_rows_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-multiple-rows-raw.json'), 'r', encoding='utf-8') as f:
        multiple_rows_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt--dashes-in-values.out'), 'r', encoding='utf-8') as f:
        dashes_in_values = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt--dashes-in-values.json'), 'r', encoding='utf-8') as f:
        dashes_in_values_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-repeated-value-lines.out'), 'r', encoding='utf-8') as f:
        repeated_value_lines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt-repeated-value-lines.json'), 'r', encoding='utf-8') as f:
        repeated_value_lines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt--line-feed-in-key.out'), 'r', encoding='utf-8') as f:
        line_feed_in_key = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/cbt--line-feed-in-key.json'), 'r', encoding='utf-8') as f:
        line_feed_in_key_json = json.loads(f.read())

    def test_cbt_nodata(self):
        """
        Test 'cbt' with no data
        """
        self.assertEqual(jc.parsers.cbt.parse('', quiet=True), [])

    def test_cbt_single_row(self):
        """
        Test 'cbt' with a single row
        """
        self.assertEqual(jc.parsers.cbt.parse(self.single, quiet=True), self.single_json)

    def test_cbt_multiple_column_families(self):
        """
        Test 'cbt' with multiple columns from multiple column families
        """
        self.assertEqual(jc.parsers.cbt.parse(self.multiple_columns, quiet=True), self.multiple_columns_json)

    def test_cbt_multiple_rows(self):
        """
        Test 'cbt' with multiple rows
        """
        self.assertEqual(jc.parsers.cbt.parse(self.multiple_rows, quiet=True), self.multiple_rows_json)

    def test_cbt_multiple_rows_raw(self):
        """
        Test 'cbt' with multiple rows raw
        """
        self.assertEqual(jc.parsers.cbt.parse(self.multiple_rows, quiet=True, raw=True), self.multiple_rows_raw_json)


    def test_cbt_line_separator(self):
        """
        Test 'cbt' with a line-break character other than LF inside a field
        """
        data = '----------------------------------------\nsandbox\u2028payroll\n  acl:user                                 @ 2024/03/01-09:00:00.000000\n    "owner"\n'
        result = jc.parsers.cbt.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['key'], 'sandbox\u2028payroll')

    def test_cbt_dashes_in_values(self):
        """
        Test 'cbt' with a row key and a cell value that contain 40 dashes
        """
        self.assertEqual(jc.parsers.cbt.parse(self.dashes_in_values, quiet=True), self.dashes_in_values_json)

    def test_cbt_value_quotes_and_spaces(self):
        """
        Test 'cbt' with values that have their own leading and trailing
        spaces and quotes
        """
        sep = '-' * 40
        cell = '  f:%s                                 @ 2024/03/01-09:00:00.000000\n    %s\n'
        data = sep + '\nrow\n' + cell % ('a', '"  padded  "') + cell % ('b', '"\\"quoted\\""') + cell % ('c', '""')
        result = jc.parsers.cbt.parse(data, quiet=True)
        self.assertEqual(result[0]['cells']['f'], {'a': '  padded  ', 'b': '\\"quoted\\"', 'c': ''})

    def test_cbt_repeated_value_lines(self):
        """
        Test 'cbt' with more than one value line below a column line. Only
        the first one is the value of the cell and the others do not add
        cells.
        """
        self.assertEqual(jc.parsers.cbt.parse(self.repeated_value_lines, quiet=True), self.repeated_value_lines_json)
        result = jc.parsers.cbt.parse(self.repeated_value_lines, quiet=True, raw=True)
        self.assertEqual([[cell['value'] for cell in row['cells']] for row in result], [['1', '4'], ['5']])

    def test_cbt_line_feed_in_key(self):
        """
        Test 'cbt' with a row key that contains a line feed: the lines of
        the key are one key
        """
        self.assertEqual(jc.parsers.cbt.parse(self.line_feed_in_key, quiet=True), self.line_feed_in_key_json)

    def test_cbt_line_feed_in_key_or_column(self):
        """
        Test 'cbt' with line feeds in row keys and in a column name: each
        row keeps its own key and no later line replaces the key
        """
        sep = '-' * 40 + '\n'
        cell = '  f:a                                      @ 2024/03/01-09:00:00.000000\n    "1"\n'
        keys = ['admin', 'bob\nadmin', 'admin\n', '\nadmin', 'a\n\nb', 'last', '  indented', '    four']
        data = ''.join(sep + key + '\n' + cell for key in keys)
        result = jc.parsers.cbt.parse(data, quiet=True)
        self.assertEqual([row['key'] for row in result], keys)
        self.assertEqual([row['cells'] for row in result], [{'f': {'a': '1'}}] * len(keys))
        self.assertEqual([row['key'] for row in jc.parsers.cbt.parse(data, raw=True, quiet=True)], keys)

        data = sep + 'team\n' + cell + '  t:x@\nadmin\n  t:y          @ 2024/03/01-09:00:00.000000\n    "1"\n' + sep + 'last\n' + cell
        result = jc.parsers.cbt.parse(data, quiet=True)
        self.assertEqual([row['key'] for row in result], ['team', 'last'])
        self.assertEqual(result[0]['cells'], {'f': {'a': '1'}, 't': {'y': '1'}})

    def test_cbt_at_sign_in_column(self):
        """
        Test 'cbt' with an @ in the column qualifier
        """
        data = '-' * 40 + '\nrow\n  f:a@b @c                             @ 2024/03/01-09:00:00.000000\n    "1"\n'
        result = jc.parsers.cbt.parse(data, quiet=True)
        self.assertEqual(result, [{'key': 'row', 'cells': {'f': {'a@b @c': '1'}}}])

    def test_cbt_versions_out_of_order(self):
        """
        Test 'cbt' with versions of a cell that are not listed newest first:
        the version with the latest timestamp is the value
        """
        sep = '-' * 40
        cell = '  f:a                                      @ %s\n    "%s"\n'
        for first, second in (
            (('2024/03/01-08:00:00.000000', 'old'), ('2024/03/01-09:00:00.000000', 'new')),
            (('2024/03/01-09:00:00.000000', 'new'), ('2024/03/01-08:00:00.000000', 'old'))
        ):
            data = sep + '\nrow\n' + cell % first + cell % second
            result = jc.parsers.cbt.parse(data, quiet=True)
            self.assertEqual(result[0]['cells'], {'f': {'a': 'new'}})

    def test_cbt_timestamp_not_converted(self):
        """
        Test 'cbt' with versions of a cell where one of the timestamps can't
        be converted
        """
        sep = '-' * 40
        cell = '  f:a                                      @ %s\n    "%s"\n'
        for new, old in (
            ('10000/01/01-00:00:00.000000', '2024/03/01-09:00:00.000000'),
            ('2024/03/01-09:00:00.000000', '10000/01/01-00:00:00.000000')
        ):
            data = sep + '\nrow\n' + cell % (new, 'new') + cell % (old, 'old')
            result = jc.parsers.cbt.parse(data, quiet=True)
            self.assertEqual(result[0]['cells'], {'f': {'a': 'new'}})


if __name__ == '__main__':
    unittest.main()
