import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.asciitable

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable--wide.out'), 'r', encoding='utf-8') as f:
        generic_asciitable_wide = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable--long-row.out'), 'r', encoding='utf-8') as f:
        generic_asciitable_long_row = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable--wide-chars-header.out'), 'r', encoding='utf-8') as f:
        generic_asciitable_wide_chars_header = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable--wide.json'), 'r', encoding='utf-8') as f:
        generic_asciitable_wide_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable--long-row.json'), 'r', encoding='utf-8') as f:
        generic_asciitable_long_row_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable--wide-chars-header.json'), 'r', encoding='utf-8') as f:
        generic_asciitable_wide_chars_header_json = json.loads(f.read())


    def test_asciitable_nodata(self):
        """
        Test 'asciitable' with no data
        """
        self.assertEqual(jc.parsers.asciitable.parse('', quiet=True), [])

    def test_asciitable_m_pure_ascii(self):
        """
        Test 'asciitable' with a pure ASCII table
        """
        input = '''
+========+========+========+========+========+========+========+
| type   | tota   | used   | fr ee  | shar   | buff   | avai   |

+========+========+========+========+========+========+========+
| Mem    | 3861   | 2228   | 3364   | 1183   | 2743   | 3389   |
+--------+--------+--------+--------+--------+--------+--------+
|        |        |        |        | test 2 |        |        |
+--------+--------+--------+--------+--------+--------+--------+
| last   | last   | last   | ab cde |        |        | final  |
+========+========+========+========+========+========+========+
        '''
        expected = [
            {
                "type": "Mem",
                "tota": "3861",
                "used": "2228",
                "fr_ee": "3364",
                "shar": "1183",
                "buff": "2743",
                "avai": "3389"
            },
            {
                "type": None,
                "tota": None,
                "used": None,
                "fr_ee": None,
                "shar": "test 2",
                "buff": None,
                "avai": None
            },
            {
                "type": "last",
                "tota": "last",
                "used": "last",
                "fr_ee": "ab cde",
                "shar": None,
                "buff": None,
                "avai": "final"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_m_unicode(self):
        """
        Test 'asciitable' with a unicode table
        """
        input = '''
╒════════╤════════╤════════╤════════╤════════╤════════╤════════╕
│ type   │ total  │ used   │ fr ee  │ shar   │ buff   │ avai   │
╞════════╪════════╪════════╪════════╪════════╪════════╪════════╡
│ Mem    │ 3861   │ 2228   │ 3364   │ 1183   │ 2743   │ 3389   │
├────────┼────────┼────────┼────────┼────────┼────────┼────────┤
│ Swap   │ 2097   │ 0      │ 2097   │        │        │        │
├────────┼────────┼────────┼────────┼────────┼────────┼────────┤
│ last   │ last   │ last   │ ab cde │        │        │ final  │
╘════════╧════════╧════════╧════════╧════════╧════════╧════════╛
        '''
        expected = [
            {
                "type": "Mem",
                "total": "3861",
                "used": "2228",
                "fr_ee": "3364",
                "shar": "1183",
                "buff": "2743",
                "avai": "3389"
            },
            {
                "type": "Swap",
                "total": "2097",
                "used": "0",
                "fr_ee": "2097",
                "shar": None,
                "buff": None,
                "avai": None
            },
            {
                "type": "last",
                "total": "last",
                "used": "last",
                "fr_ee": "ab cde",
                "shar": None,
                "buff": None,
                "avai": "final"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_pure_ascii_extra_spaces(self):
        """
        Test 'asciitable' with a pure ASCII table that has heading and
        trailing spaces and newlines.
        """
        input = '''
    
      
    +========+========+========+========+========+========+========+
    | type   | total  | used   | fr ee  | shar   | buff   | avai        
    +========+========+========+========+========+========+========+   
    | Mem    | 3861   | 2228   | 3364   | 1183   | 2743   | 3389     
    +--------+--------+--------+--------+--------+--------+--------+
             |        |        |        | test 2 |        |
    +--------+--------+--------+--------+--------+--------+--------+       
    | last   | last   | last   | ab cde |        |        | final  |
    +========+========+========+========+========+========+========+    
     
  
        '''
        expected = [
            {
                "type": "Mem",
                "total": "3861",
                "used": "2228",
                "fr_ee": "3364",
                "shar": "1183",
                "buff": "2743",
                "avai": "3389"
            },
            {
                "type": None,
                "total": None,
                "used": None,
                "fr_ee": None,
                "shar": "test 2",
                "buff": None,
                "avai": None
            },
            {
                "type": "last",
                "total": "last",
                "used": "last",
                "fr_ee": "ab cde",
                "shar": None,
                "buff": None,
                "avai": "final"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_unicode_extra_spaces(self):
        """
        Test 'asciitable' with a pure ASCII table that has heading and
        trailing spaces and newlines.
        """
        input = '''
    
  
        ╒════════╤════════╤════════╤════════╤════════╤════════╤════════╕
          type   │ total  │ used   │ free   │ shar   │ buff   │ avai
        ╞════════╪════════╪════════╪════════╪════════╪════════╪════════╡      
          Mem    │ 3861   │ 2228   │ 3364   │ 1183   │ 2743   │ 3389     
        ├────────┼────────┼────────┼────────┼────────┼────────┼────────┤  
          Swap   │ 2097   │ 0      │ 2097   │        │        │
        ╘════════╧════════╧════════╧════════╧════════╧════════╧════════╛
   
 
        '''
        expected = [
            {
                "type": "Mem",
                "total": "3861",
                "used": "2228",
                "free": "3364",
                "shar": "1183",
                "buff": "2743",
                "avai": "3389"
            },
            {
                "type": "Swap",
                "total": "2097",
                "used": "0",
                "free": "2097",
                "shar": None,
                "buff": None,
                "avai": None
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_markdown(self):
        """
        Test 'asciitable' with a markdown table
        """
        input = '''
        | type   |   total |   used |    free |   shared |   buff cache |   available |
        |--------|---------|--------|---------|----------|--------------|-------------|
        | Mem    | 3861332 | 222820 | 3364176 |    11832 |       274336 |     3389588 |
        | Swap   | 2097148 |      0 | 2097148 |          |              |             |
        '''
        
        expected = [
            {
                "type": "Mem",
                "total": "3861332",
                "used": "222820",
                "free": "3364176",
                "shared": "11832",
                "buff_cache": "274336",
                "available": "3389588"
            },
            {
                "type": "Swap",
                "total": "2097148",
                "used": "0",
                "free": "2097148",
                "shared": None,
                "buff_cache": None,
                "available": None
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_simple(self):
        """
        Test 'asciitable' with a simple table
        """
        input = '''
        type      total    used     free    shared    buff cache    available
        ------  -------  ------  -------  --------  ------------  -----------
        Mem     3861332  222820  3364176     11832        274336      3389588
        Swap    2097148       0  2097148
        '''

        expected = [
            {
                "type": "Mem",
                "total": "3861332",
                "used": "222820",
                "free": "3364176",
                "shared": "11832",
                "buff_cache": "274336",
                "available": "3389588"
            },
            {
                "type": "Swap",
                "total": "2097148",
                "used": "0",
                "free": "2097148",
                "shared": None,
                "buff_cache": None,
                "available": None
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_pretty_ansi(self):
        """
        Test 'asciitable' with a pretty table with ANSI codes
        """
        input = '''┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓                                   \n                                   ┃\x1b[1m \x1b[0m\x1b[1mReleased    \x1b[0m\x1b[1m \x1b[0m┃\x1b[1m \x1b[0m\x1b[1mTitle                            \x1b[0m\x1b[1m \x1b[0m┃\x1b[1m \x1b[0m\x1b[1m    Box Office\x1b[0m\x1b[1m \x1b[0m┃                                   \n                                   ┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩                                   \n                                   │\x1b[36m \x1b[0m\x1b[36mDec 20, 2019\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mStar Wars: The Rise of Skywalker \x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m  $952,110,690\x1b[0m\x1b[32m \x1b[0m│                                   \n                                   │\x1b[36m \x1b[0m\x1b[36mMay 25, 2018\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mSolo: A Star Wars Story          \x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m  $393,151,347\x1b[0m\x1b[32m \x1b[0m│                                   \n                                   │\x1b[36m \x1b[0m\x1b[36mDec 15, 2017\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mStar Wars Ep. V111: The Last Jedi\x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m$1,332,539,889\x1b[0m\x1b[32m \x1b[0m│                                   \n                                   │\x1b[36m \x1b[0m\x1b[36mDec 16, 2016\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mRogue One: A Star Wars Story     \x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m$1,332,439,889\x1b[0m\x1b[32m \x1b[0m│                                   \n                                   └──────────────┴───────────────────────────────────┴────────────────┘                                   \n'''

        expected = [
            {
                "released": "Dec 20, 2019",
                "title": "Star Wars: The Rise of Skywalker",
                "box_office": "$952,110,690"
            },
            {
                "released": "May 25, 2018",
                "title": "Solo: A Star Wars Story",
                "box_office": "$393,151,347"
            },
            {
                "released": "Dec 15, 2017",
                "title": "Star Wars Ep. V111: The Last Jedi",
                "box_office": "$1,332,539,889"
            },
            {
                "released": "Dec 16, 2016",
                "title": "Rogue One: A Star Wars Story",
                "box_office": "$1,332,439,889"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_special_chars_in_header(self):
        """
        Test 'asciitable' with a pure ASCII table that has special
        characters in the header. These should be converted to underscores
        and no trailing or consecutive underscores should end up in the
        resulting key names.
        """
        input = '''
Protocol  Address     Age (min)  Hardware Addr   Type   Interface
Internet  10.12.13.1        98   0950.5785.5cd1  ARPA   FastEthernet2.13
Internet  10.12.13.3       131   0150.7685.14d5  ARPA   GigabitEthernet2.13
Internet  10.12.13.4       198   0950.5C8A.5c41  ARPA   GigabitEthernet2.17
        '''

        expected = [
            {
                "protocol": "Internet",
                "address": "10.12.13.1",
                "age_min": "98",
                "hardware_addr": "0950.5785.5cd1",
                "type": "ARPA",
                "interface": "FastEthernet2.13"
            },
            {
                "protocol": "Internet",
                "address": "10.12.13.3",
                "age_min": "131",
                "hardware_addr": "0150.7685.14d5",
                "type": "ARPA",
                "interface": "GigabitEthernet2.13"
            },
            {
                "protocol": "Internet",
                "address": "10.12.13.4",
                "age_min": "198",
                "hardware_addr": "0950.5C8A.5c41",
                "type": "ARPA",
                "interface": "GigabitEthernet2.17"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_no_lower_raw(self):
        """
        Test 'asciitable' with a pure ASCII table that has special
        characters and mixed case in the header. These should be converted to underscores
        and no trailing or consecutive underscores should end up in the
        resulting key names. Using `raw` in this test to preserve case. (no lower)
        """
        input = '''
Protocol  Address     Age (min)  Hardware Addr   Type   Interface
Internet  10.12.13.1        98   0950.5785.5cd1  ARPA   FastEthernet2.13
Internet  10.12.13.3       131   0150.7685.14d5  ARPA   GigabitEthernet2.13
Internet  10.12.13.4       198   0950.5C8A.5c41  ARPA   GigabitEthernet2.17
        '''

        expected = [
            {
                "Protocol": "Internet",
                "Address": "10.12.13.1",
                "Age_min": "98",
                "Hardware_Addr": "0950.5785.5cd1",
                "Type": "ARPA",
                "Interface": "FastEthernet2.13"
            },
            {
                "Protocol": "Internet",
                "Address": "10.12.13.3",
                "Age_min": "131",
                "Hardware_Addr": "0150.7685.14d5",
                "Type": "ARPA",
                "Interface": "GigabitEthernet2.13"
            },
            {
                "Protocol": "Internet",
                "Address": "10.12.13.4",
                "Age_min": "198",
                "Hardware_Addr": "0950.5C8A.5c41",
                "Type": "ARPA",
                "Interface": "GigabitEthernet2.17"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, raw=True, quiet=True), expected)

    def test_asciitable_centered_col_header(self):
        """
        Test 'asciitable' with long centered column header which can break
        column alignment
        """
        input = '''
            +---------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------+------------------+
            | fdc_id  |        data_type         |                                                                                                                           description                                                                                                                           | food_category_id | publication_date |
            +---------+--------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+------------------+------------------+
            | 167512  | sr_legacy_food           | Pillsbury Golden Layer Buttermilk Biscuits, Artificial Flavor, refrigerated dough                                                                                                                                                                               |                  | 2019-04-01       |
            | 167513  | sr_legacy_food           | Pillsbury, Cinnamon Rolls with Icing, refrigerated dough                                                                                                                                                                                                        |                  | 2019-04-01       |
            | 167514  | sr_legacy_food           | Kraft Foods, Shake N Bake Original Recipe, Coating for Pork, dry                                                                                                                                                                                                |                  | 2019-04-01       |
            | 167515  | sr_legacy_food           | George Weston Bakeries, Thomas English Muffins                                                                                                                                                                                                                  |                  | 2019-04-01       |
            | 167516  | sr_legacy_food           | Waffles, buttermilk, frozen, ready-to-heat                                                                                                                                                                                                                      |                  | 2019-04-01       |
            | 167517  | sr_legacy_food           | Waffle, buttermilk, frozen, ready-to-heat, toasted                                                                                                                                                                                                              |                  | 2019-04-01       |
            | 167518  | sr_legacy_food           | Waffle, buttermilk, frozen, ready-to-heat, microwaved                                                                                                                                                                                                           |                  | 2019-04-01       |
        '''

        expected = [
            {
                "fdc_id": "167512",
                "data_type": "sr_legacy_food",
                "description": "Pillsbury Golden Layer Buttermilk Biscuits, Artificial Flavor, refrigerated dough",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            },
            {
                "fdc_id": "167513",
                "data_type": "sr_legacy_food",
                "description": "Pillsbury, Cinnamon Rolls with Icing, refrigerated dough",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            },
            {
                "fdc_id": "167514",
                "data_type": "sr_legacy_food",
                "description": "Kraft Foods, Shake N Bake Original Recipe, Coating for Pork, dry",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            },
            {
                "fdc_id": "167515",
                "data_type": "sr_legacy_food",
                "description": "George Weston Bakeries, Thomas English Muffins",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            },
            {
                "fdc_id": "167516",
                "data_type": "sr_legacy_food",
                "description": "Waffles, buttermilk, frozen, ready-to-heat",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            },
            {
                "fdc_id": "167517",
                "data_type": "sr_legacy_food",
                "description": "Waffle, buttermilk, frozen, ready-to-heat, toasted",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            },
            {
                "fdc_id": "167518",
                "data_type": "sr_legacy_food",
                "description": "Waffle, buttermilk, frozen, ready-to-heat, microwaved",
                "food_category_id": None,
                "publication_date": "2019-04-01"
            }
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)


    def test_asciitable_line_separator(self):
        """
        Test 'asciitable' with a line-break character other than LF inside a field
        """
        data = 'id  role   comment\n1   guest  hello\u20289   admin  hello\n2   guest  intern\n'
        result = jc.parsers.asciitable.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['comment'], 'hello\u20289   admin  hello')

    def test_asciitable_wide(self):
        """
        Test 'asciitable' with a table of many columns, empty cells, and
        short rows
        """
        self.assertEqual(jc.parsers.asciitable.parse(self.generic_asciitable_wide, quiet=True), self.generic_asciitable_wide_json)

    def test_asciitable_single_space_header(self):
        """
        Test 'asciitable' with header words separated by a single space,
        which form one column name
        """
        input = '''
first name  last name  age
John        Smith      42
Jane        Doe
        '''
        expected = [
            {"first_name": "John", "last_name": "Smith", "age": "42"},
            {"first_name": "Jane", "last_name": "Doe", "age": None}
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_long_row(self):
        """
        Test 'asciitable' with one very long row and many short rows
        """
        self.assertEqual(jc.parsers.asciitable.parse(self.generic_asciitable_long_row, quiet=True), self.generic_asciitable_long_row_json)

    def test_asciitable_ragged_rows(self):
        """
        Test 'asciitable' with data rows that are longer or shorter than
        the header row
        """
        input = '''
| foo |    bar |  baz
| 1   |      2 |  3
| 4   |        |  5 and some longer text
| 6   |      7 |
        '''
        expected = [
            {"foo": "1", "bar": "2", "baz": "3"},
            {"foo": "4", "bar": None, "baz": "5 and some longer text"},
            {"foo": "6", "bar": "7", "baz": None}
        ]

        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_padded_header_text_in_other_header(self):
        """
        Test 'asciitable' padding of a header whose text also appears
        inside another header
        """
        data = '| x a |  a |\n|-----|----|\n| 1   | 2  |\n'
        expected = [{'x_a': '1', 'a': '2'}]
        self.assertEqual(jc.parsers.asciitable.parse(data, raw=True, quiet=True), expected)

    def test_asciitable_centered_headers(self):
        """
        Test 'asciitable' with headers padded away from the separator
        """
        data = '|  a  |  b  |\n|-----|-----|\n| 1   | 2   |\n'
        expected = [{'a': '1', 'b': '2'}]
        self.assertEqual(jc.parsers.asciitable.parse(data, raw=True, quiet=True), expected)

    def test_asciitable_incomplete_ansi_escape(self):
        """
        Test 'asciitable' with an incomplete ANSI escape at the end of a cell
        """
        for code in ('\x1b[', '\x9b ', '\x1b[0;1'):
            with self.subTest(code=repr(code)):
                cell = ('bob' + code).ljust(9)
                input = ('+-----------+-------+--------+\n'
                         '| user      | admin | active |\n'
                         '+-----------+-------+--------+\n'
                         '| \x1b[31malice\x1b[0m     | yes   | yes    |\n'
                         '| ' + cell + ' | no    | yes    |\n'
                         '+-----------+-------+--------+\n')
                expected = [
                    {'user': 'alice', 'admin': 'yes', 'active': 'yes'},
                    {'user': ('bob' + code).strip(), 'admin': 'no', 'active': 'yes'}
                ]
                self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_rows_that_look_like_separators(self):
        """
        Test 'asciitable' with data rows that start and end like separators
        """
        input = '''
SSID         CHAN  SIGNAL  AUTH
-----------  ----  ------  ----
corp-wifi    36    80      WPA2
--free-wifi  6     95      --
--           11    60      --
==x          1     42      y==
        '''
        expected = [
            {'ssid': 'corp-wifi', 'chan': '36', 'signal': '80', 'auth': 'WPA2'},
            {'ssid': '--free-wifi', 'chan': '6', 'signal': '95', 'auth': '--'},
            {'ssid': '--', 'chan': '11', 'signal': '60', 'auth': '--'},
            {'ssid': '==x', 'chan': '1', 'signal': '42', 'auth': 'y=='}
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_wide_chars_in_header(self):
        """
        Test 'asciitable' with East Asian wide characters in the header. The
        columns after them must stay at their printed positions and no extra
        column is added at the end of the table.
        """
        self.assertEqual(jc.parsers.asciitable.parse(self.generic_asciitable_wide_chars_header, quiet=True), self.generic_asciitable_wide_chars_header_json)

        # without column separators
        input = (
            'Login 账号  Full name 姓名      Groups 组\n'
            '----------  ------------------  ---------\n'
            'alice       Alice Smith         admins\n'
            'bob         Bob Jones\n'
            'maureen     Maureen Lee admins\n'
            '田中        田中 太郎 staff     users\n'
        )
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), self.generic_asciitable_wide_chars_header_json)

    def test_asciitable_wide_chars_trailing_blanks(self):
        """
        Test 'asciitable' with wide characters in the header and blanks
        after the right border of every line. No extra column is added.
        """
        input = self.generic_asciitable_wide_chars_header.replace('\n', '   \n')
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), self.generic_asciitable_wide_chars_header_json)

    def test_asciitable_zero_width_chars_in_header(self):
        """
        Test 'asciitable' with combining and zero-width characters in the
        header. The columns after them must stay at their printed positions.
        A combining mark after a letter is kept and zero-width spaces are
        converted to underscores.
        """
        input = (
            'Pre\u0301nom\u200b\u200b\u200b  Role  Nom\n'
            '------  ----  ------\n'
            'Rene\u0301    a     Dupont\n'
            'Zoe\u0301           b Smith\n'
        )
        expected = [
            {'pre\u0301nom': 'Rene\u0301', 'role': 'a', 'nom': 'Dupont'},
            {'pre\u0301nom': 'Zoe\u0301', 'role': None, 'nom': 'b Smith'}
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

        # a column name of zero-width characters only
        input = (
            '\u200b   Name\n'
            '--  ----\n'
            '1   root\n'
        )
        expected = [{'': '1', 'name': 'root'}]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

    def test_asciitable_zero_width_chars_in_row(self):
        """
        Test 'asciitable' with zero-width characters in a data row of a table
        with a right border. The row has more characters than the header but
        is not wider, so no extra column is added.
        """
        input = (
            '| Login   | Name  |\n'
            '|---------|-------|\n'
            '| alice   | Alice |\n'
            '| maureen | M\u200b\u200b\u200b\u200b     |\n'
        )
        expected = [
            {'login': 'alice', 'name': 'Alice'},
            {'login': 'maureen', 'name': 'M\u200b\u200b\u200b\u200b'}
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)


    def test_asciitable_headers_with_the_same_key(self):
        """
        Test 'asciitable' with headers that give the same key. The first
        column keeps the key and the later ones get a numeric suffix, in raw
        and processed output.
        """
        input = (
            ' resource | alice |  bob  | alice. \n'
            '----------+-------+-------+--------\n'
            ' billing  | admin | read  | none\n'
            ' wiki     | admin | write | read\n'
        )
        expected = [
            {'resource': 'billing', 'alice': 'admin', 'bob': 'read', 'alice_2': 'none'},
            {'resource': 'wiki', 'alice': 'admin', 'bob': 'write', 'alice_2': 'read'}
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)
        self.assertEqual(jc.parsers.asciitable.parse(input, raw=True, quiet=True), expected)

        # repeated names, names that only differ in case or in special
        # characters, and a suffixed key that is already a header
        input = (
            'Ops  ops  a.b  a-b  %%  ##  x  x  x_2  x\n'
            '1    2    3    4    5   6   7       9  10\n'
        )
        expected = [{
            'ops': '1', 'ops_2': '2', 'a_b': '3', 'a_b_2': '4', 'percent': '5', 'number': '6',
            'x': '7', 'x_3': None, 'x_2': '9', 'x_4': '10'
        }]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

        expected = [{
            'Ops': '1', 'ops': '2', 'a_b': '3', 'a_b_2': '4', 'percent': '5', 'number': '6',
            'x': '7', 'x_3': None, 'x_2': '9', 'x_4': '10'
        }]
        self.assertEqual(jc.parsers.asciitable.parse(input, raw=True, quiet=True), expected)

    def test_asciitable_many_repeated_headers(self):
        """
        Test 'asciitable' with a long header line of repeated names. Every
        column is kept and the time taken grows linearly.
        """
        input = 'a      ' * 50000 + '\n' + ''.join(f'{i:<7}' for i in range(50000)) + '\n'
        result = jc.parsers.asciitable.parse(input, quiet=True)
        self.assertEqual(len(result[0]), 50000)
        self.assertEqual(result[0]['a'], '0')
        self.assertEqual(result[0]['a_2'], '1')
        self.assertEqual(result[0]['a_50000'], '49999')

    def test_asciitable_non_ascii_letters_in_header(self):
        """
        Test 'asciitable' with letters and digits of other scripts in the
        header: CJK, accented letters (precomposed and with a combining
        mark), Devanagari and Arabic-Indic digits. They are kept in the keys
        and the columns stay at their printed positions.
        """
        input = (
            'User \u7528\u6237  Gr\u00f6\u00dfe  nai\u0308ve  na\u00efve  \u0663 col  \u0939\u093f\u0928\u094d\u0926\u0940  \u89d2\u8272    ID  \u7528\u6237\n'
            'alice \u7532   12 KB  yes    no     \u0663      \u0928\u092e\u0938\u094d\u0924\u0947   \u7ba1\u7406\u5458  1   x\n'
            'bob               a b    c             x              22  \u4e59\n'
        )
        raw_keys = [
            'User_\u7528\u6237', 'Gr\u00f6\u00dfe', 'nai\u0308ve', 'na\u00efve', '\u0663_col',
            '\u0939\u093f\u0928\u094d\u0926\u0940', '\u89d2\u8272', 'ID', '\u7528\u6237'
        ]
        keys = [
            'user_\u7528\u6237', 'gr\u00f6\u00dfe', 'nai\u0308ve', 'na\u00efve', '\u0663_col',
            '\u0939\u093f\u0928\u094d\u0926\u0940', '\u89d2\u8272', 'id', '\u7528\u6237'
        ]
        values = [
            ['alice \u7532', '12 KB', 'yes', 'no', '\u0663', '\u0928\u092e\u0938\u094d\u0924\u0947', '\u7ba1\u7406\u5458', '1', 'x'],
            ['bob', None, 'a b', 'c', None, 'x', None, '22', '\u4e59']
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), [dict(zip(keys, v)) for v in values])
        self.assertEqual(jc.parsers.asciitable.parse(input, raw=True, quiet=True), [dict(zip(raw_keys, v)) for v in values])

        # with column separators, repeated wide names and upper-case letters
        input = (
            '| \u7528\u6237 | \u00c9TAT | \u7528\u6237 | \u00e9tat |\n'
            '|------|------|------|------|\n'
            '| \u7532   | a    | \u4e59   | b    |\n'
            '|      | c    | d    |      |\n'
        )
        expected = [
            {'\u7528\u6237': '\u7532', '\u00e9tat': 'a', '\u7528\u6237_2': '\u4e59', '\u00e9tat_2': 'b'},
            {'\u7528\u6237': None, '\u00e9tat': 'c', '\u7528\u6237_2': 'd', '\u00e9tat_2': None}
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, quiet=True), expected)

        expected = [
            {'\u7528\u6237': '\u7532', '\u00c9TAT': 'a', '\u7528\u6237_2': '\u4e59', '\u00e9tat': 'b'},
            {'\u7528\u6237': None, '\u00c9TAT': 'c', '\u7528\u6237_2': 'd', '\u00e9tat': None}
        ]
        self.assertEqual(jc.parsers.asciitable.parse(input, raw=True, quiet=True), expected)

if __name__ == '__main__':
    unittest.main()
