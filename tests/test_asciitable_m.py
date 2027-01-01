import os
import json
import unittest
from jc.exceptions import ParseError
import jc.parsers.asciitable
import jc.parsers.asciitable_m

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable_m-wrapped-cells.out'), 'r', encoding='utf-8') as f:
        generic_asciitable_m_wrapped_cells = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable-m--long-row.out'), 'r', encoding='utf-8') as f:
        generic_asciitable_m_long_row = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable_m-wrapped-cells.json'), 'r', encoding='utf-8') as f:
        generic_asciitable_m_wrapped_cells_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/asciitable-m--long-row.json'), 'r', encoding='utf-8') as f:
        generic_asciitable_m_long_row_json = json.loads(f.read())


    def test_asciitable_m_same_keys_as_asciitable(self):
        """
        Test that one-line headers give the same keys as the asciitable parser
        """
        data = (
            '+-------------+---------+----------+-------+-------------+-------------+\n'
            '| Age (min)   | CPU %   | % used   | No.   | Price ($)   | Price (€)   |\n'
            '+=============+=========+==========+=======+=============+=============+\n'
            '| 2           | 7       | 40       | 1     | 5           | 4           |\n'
            '+-------------+---------+----------+-------+-------------+-------------+\n'
        )
        expected = {'age_min': '2', 'cpu': '7', '_used': '40', 'no': '1', 'price': '5', 'price_2': '4'}
        expected_raw = {'Age_min': '2', 'CPU': '7', '_used': '40', 'No': '1', 'Price': '5', 'Price_2': '4'}

        for parser in (jc.parsers.asciitable, jc.parsers.asciitable_m):
            with self.subTest(parser=parser.__name__):
                self.assertEqual(parser.parse(data, quiet=True), [expected])
                self.assertEqual(parser.parse(data, raw=True, quiet=True), [expected_raw])

    def test_asciitable_m_symbol_headers(self):
        """
        Test headers that are only a symbol, which get a name, and headers with a symbol in them,
        which do not. Both parsers give the same keys
        """
        data = (
            '+-----+-------+-----+-------+------+-----+-----+\n'
            '| #   | Name  | %   | CPU % | (€)  | #   | *   |\n'
            '+=====+=======+=====+=======+======+=====+=====+\n'
            '| 1   | a     | 20  | 30    | 40   | 50  | 60  |\n'
            '+-----+-------+-----+-------+------+-----+-----+\n'
        )
        expected = {'number': '1', 'name': 'a', 'percent': '20', 'cpu': '30', 'euro': '40', 'number_2': '50', '': '60'}
        expected_raw = {'number': '1', 'Name': 'a', 'percent': '20', 'CPU': '30', 'euro': '40', 'number_2': '50', '': '60'}

        for parser in (jc.parsers.asciitable, jc.parsers.asciitable_m):
            with self.subTest(parser=parser.__name__):
                self.assertEqual(parser.parse(data, quiet=True), [expected])
                self.assertEqual(parser.parse(data, raw=True, quiet=True), [expected_raw])

        # the second line of a header is only a part of it
        data = (
            '+-----+-----+\n'
            '| CPU | #   |\n'
            '| %   |     |\n'
            '+=====+=====+\n'
            '| 1   | 2   |\n'
            '+-----+-----+\n'
        )
        self.assertEqual(jc.parsers.asciitable_m.parse(data, quiet=True), [{'cpu': '1', 'number': '2'}])

    def test_asciitable_m_clean_keys_of_multiline_header(self):
        data = (
            '+-------+-------+---------+---------+\n'
            '| Age   | CPU   | Price   | Price   |\n'
            '| (min) | %     | ($)     | (€)     |\n'
            '+=======+=======+=========+=========+\n'
            '| 2     | 7     | 5       | 4       |\n'
            '+-------+-------+---------+---------+\n'
        )
        self.assertEqual(
            jc.parsers.asciitable_m.parse(data, quiet=True),
            [{'age_min': '2', 'cpu': '7', 'price': '5', 'price_2': '4'}]
        )
        self.assertEqual(
            jc.parsers.asciitable_m.parse(data, raw=True, quiet=True),
            [{'Age_min': '2', 'CPU': '7', 'Price': '5', 'Price_2': '4'}]
        )

    def test_asciitable_m_nodata(self):
        """
        Test 'asciitable_m' with no data
        """
        self.assertEqual(jc.parsers.asciitable_m.parse('', quiet=True), [])

    def test_asciitable_m_pure_ascii(self):
        """
        Test 'asciitable_m' with a pure ASCII table
        """
        input = '''
+========+========+========+========+========+========+========+
| type   | tota   | used   | fr ee  | shar   | buff   | avai   |
|        | l      |        |        | ed     | _cac   | labl   |
|        |        |        |        |        | he     | e      |
+========+========+========+========+========+========+========+
| Mem    | 3861   | 2228   | 3364   | 1183   | 2743   | 3389   |
|        | 332    | 20     | 176    | 2      | 36     | 588    |
+--------+--------+--------+--------+--------+--------+--------+
|        |        |        |        |        |        |        |
|        |        |        |        | test 2 |        |        |
+--------+--------+--------+--------+--------+--------+--------+
| last   | last   | last   | ab cde |        |        | final  |
+========+========+========+========+========+========+========+
        '''
        expected = [
            {
                "type": "Mem",
                "tota_l": "3861\n332",
                "used": "2228\n20",
                "fr_ee": "3364\n176",
                "shar_ed": "1183\n2",
                "buff_cac_he": "2743\n36",
                "avai_labl_e": "3389\n588"
            },
            {
                "type": None,
                "tota_l": None,
                "used": None,
                "fr_ee": None,
                "shar_ed": "test 2",
                "buff_cac_he": None,
                "avai_labl_e": None
            },
            {
                "type": "last",
                "tota_l": "last",
                "used": "last",
                "fr_ee": "ab cde",
                "shar_ed": None,
                "buff_cac_he": None,
                "avai_labl_e": "final"
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_unicode(self):
        """
        Test 'asciitable_m' with a unicode table
        """
        input = '''
╒════════╤════════╤════════╤════════╤════════╤════════╤════════╕
│ type   │ tota   │ used   │ fr ee  │ shar   │ buff   │ avai   │
│        │ l      │        │        │ ed     │ _cac   │ labl   │
│        │        │        │        │        │ he     │ e      │
╞════════╪════════╪════════╪════════╪════════╪════════╪════════╡
│ Mem    │ 3861   │ 2228   │ 3364   │ 1183   │ 2743   │ 3389   │
│        │ 332    │ 20     │ 176    │ 2      │ 36     │ 588    │
├────────┼────────┼────────┼────────┼────────┼────────┼────────┤
│ Swap   │ 2097   │ 0      │ 2097   │        │        │        │
│        │ 148    │        │ 148    │        │        │        │
│        │        │        │ kb     │        │        │        │
├────────┼────────┼────────┼────────┼────────┼────────┼────────┤
│ last   │ last   │ last   │ ab cde │        │        │ final  │
╘════════╧════════╧════════╧════════╧════════╧════════╧════════╛
        '''
        expected = [
            {
                "type": "Mem",
                "tota_l": "3861\n332",
                "used": "2228\n20",
                "fr_ee": "3364\n176",
                "shar_ed": "1183\n2",
                "buff_cac_he": "2743\n36",
                "avai_labl_e": "3389\n588"
            },
            {
                "type": "Swap",
                "tota_l": "2097\n148",
                "used": "0",
                "fr_ee": "2097\n148\nkb",
                "shar_ed": None,
                "buff_cac_he": None,
                "avai_labl_e": None
            },
            {
                "type": "last",
                "tota_l": "last",
                "used": "last",
                "fr_ee": "ab cde",
                "shar_ed": None,
                "buff_cac_he": None,
                "avai_labl_e": "final"
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_pure_ascii_extra_spaces(self):
        """
        Test 'asciitable_m' with a pure ASCII table that has heading and
        trailing spaces and newlines.
        """
        input = '''
    
      
    +========+========+========+========+========+========+========+
    | type   | tota   | used   | fr ee  | shar   | buff   | avai  
    |        | l      |        |        | ed     | _cac   | labl         
    |        |        |        |        |        | he     | e      |
    +========+========+========+========+========+========+========+   
    | Mem    | 3861   | 2228   | 3364   | 1183   | 2743   | 3389   |
    |        | 332    | 20     | 176    | 2      | 36     | 588    |
    +--------+--------+--------+--------+--------+--------+--------+
    |        |        |        |        |        |        |        |
    |        |        |        |        | test 2 |        |        |     
    +--------+--------+--------+--------+--------+--------+--------+
    | last   | last   | last   | ab cde |        |        | final     
    +========+========+========+========+========+========+========+    
     
  
        '''
        expected = [
            {
                "type": "Mem",
                "tota_l": "3861\n332",
                "used": "2228\n20",
                "fr_ee": "3364\n176",
                "shar_ed": "1183\n2",
                "buff_cac_he": "2743\n36",
                "avai_labl_e": "3389\n588"
            },
            {
                "type": None,
                "tota_l": None,
                "used": None,
                "fr_ee": None,
                "shar_ed": "test 2",
                "buff_cac_he": None,
                "avai_labl_e": None
            },
            {
                "type": "last",
                "tota_l": "last",
                "used": "last",
                "fr_ee": "ab cde",
                "shar_ed": None,
                "buff_cac_he": None,
                "avai_labl_e": "final"
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_unicode_extra_spaces(self):
        """
        Test 'asciitable_m' with a pure ASCII table that has heading and
        trailing spaces and newlines.
        """
        input = '''
    
  
        ╒════════╤════════╤════════╤════════╤════════╤════════╤════════╕
          type   │ tota   │ used   │ free   │ shar   │ buff   │ avai   
                 │ l      │        │        │ ed     │ _cac   │ labl   
                 │        │        │        │        │ he     │ e        
        ╞════════╪════════╪════════╪════════╪════════╪════════╪════════╡      
          Mem    │ 3861   │ 2228   │ 3364   │ 1183   │ 2743   │ 3389   
                 │ 332    │ 20     │ 176    │ 2      │ 36     │ 588  
        ├────────┼────────┼────────┼────────┼────────┼────────┼────────┤  
          Swap   │ 2097   │ 0      │ 2097   │        │        │            
                 │ 148    │        │ 148    │        │        │        
        ╘════════╧════════╧════════╧════════╧════════╧════════╧════════╛
   
 
        '''
        expected = [
            {
                "type": "Mem",
                "tota_l": "3861\n332",
                "used": "2228\n20",
                "free": "3364\n176",
                "shar_ed": "1183\n2",
                "buff_cac_he": "2743\n36",
                "avai_labl_e": "3389\n588"
            },
            {
                "type": "Swap",
                "tota_l": "2097\n148",
                "used": "0",
                "free": "2097\n148",
                "shar_ed": None,
                "buff_cac_he": None,
                "avai_labl_e": None
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_pretty_ansi(self):
        """
        Test 'asciitable-m' with a pretty table with ANSI codes
        """
        input = '''
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓                                   
┃\x1b[1m \x1b[0m\x1b[1mReleased    \x1b[0m\x1b[1m \x1b[0m┃\x1b[1m \x1b[0m\x1b[1mTitle                            \x1b[0m\x1b[1m \x1b[0m┃\x1b[1m \x1b[0m\x1b[1m    Box Office\x1b[0m\x1b[1m \x1b[0m┃                                   
┡━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩                                   
│\x1b[36m \x1b[0m\x1b[36mDec 20, 2019\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mStar Wars: The Rise of Skywalker \x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m  $952,110,690\x1b[0m\x1b[32m \x1b[0m│                                   
│\x1b[36m \x1b[0m\x1b[36mMay 25, 2018\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mSolo: A Star Wars Story          \x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m  $393,151,347\x1b[0m\x1b[32m \x1b[0m│                                   
│\x1b[36m \x1b[0m\x1b[36mDec 15, 2017\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mStar Wars Ep. V111: The Last Jedi\x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m$1,332,539,889\x1b[0m\x1b[32m \x1b[0m│                                   
│\x1b[36m \x1b[0m\x1b[36mDec 16, 2016\x1b[0m\x1b[36m \x1b[0m│\x1b[35m \x1b[0m\x1b[35mRogue One: A Star Wars Story     \x1b[0m\x1b[35m \x1b[0m│\x1b[32m \x1b[0m\x1b[32m$1,332,439,889\x1b[0m\x1b[32m \x1b[0m│                                   
└──────────────┴───────────────────────────────────┴────────────────┘                                   
'''
        expected = [
            {
                "released": "Dec 20, 2019\nMay 25, 2018\nDec 15, 2017\nDec 16, 2016",
                "title": "Star Wars: The Rise of Skywalker\nSolo: A Star Wars Story\nStar Wars Ep. V111: The Last Jedi\nRogue One: A Star Wars Story",
                "box_office": "$952,110,690\n$393,151,347\n$1,332,539,889\n$1,332,439,889"
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_special_chars_in_header(self):
        """
        Test 'asciitable_m' with a pure ASCII table that has special
        characters in the header. These should be converted to underscores
        and no trailing or consecutive underscores should end up in the
        resulting key names.
        """
        input = '''
+----------+------------+-----------+----------------+-------+--------------------+
| Protocol | Address    | Age (min) | Hardware Addr  | Type  | Interface          |
|          |            | of int    |                |       |                    |
+----------+------------+-----------+----------------+-------+--------------------+
| Internet | 10.12.13.1 |       98  | 0950.5785.5cd1 | ARPA  | FastEthernet2.13   |
+----------+------------+-----------+----------------+-------+--------------------+
        '''
        expected = [
            {
                "protocol": "Internet",
                "address": "10.12.13.1",
                "age_min_of_int": "98",
                "hardware_addr": "0950.5785.5cd1",
                "type": "ARPA",
                "interface": "FastEthernet2.13"
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_no_lower_raw(self):
        """
        Test 'asciitable_m' with a pure ASCII table that has special
        characters and mixed case in the header. These should be converted to underscores
        and no trailing or consecutive underscores should end up in the
        resulting key names. Using `raw` in this test to preserve case. (no lower)
        """
        input = '''
+----------+------------+-----------+----------------+-------+--------------------+
| Protocol | Address    | Age (min) | Hardware Addr  | Type  | Interface          |
|          |            | of int    |                |       |                    |
+----------+------------+-----------+----------------+-------+--------------------+
| Internet | 10.12.13.1 |       98  | 0950.5785.5cd1 | ARPA  | FastEthernet2.13   |
+----------+------------+-----------+----------------+-------+--------------------+
        '''
        expected = [
            {
                "Protocol": "Internet",
                "Address": "10.12.13.1",
                "Age_min_of_int": "98",
                "Hardware_Addr": "0950.5785.5cd1",
                "Type": "ARPA",
                "Interface": "FastEthernet2.13"
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, raw=True, quiet=True), expected)

    def test_asciitable_m_sep_char_in_cell(self):
        """
        Test 'asciitable_m' with a column separator character inside the data
        """
        input = '''
| Author          | yada        | yada2           | yada3           | yada4           | yada5           | yada6      | yada7           |
├─────────────────┼─────────────┼─────────────────┼─────────────────┼─────────────────┼─────────────────┼────────────┼─────────────────┤
│ Kelly Brazil    │             │ a76d46f9ecb1eff │ kellyjonbrazil@ │ Fri Feb 4 12:14 │ refactor ignore │ 1644005656 │                 │
│                 │             │ 4d6cc7ad633c97c │ gmail.com       │ :16 2022 -0800  │ _exceptions     │            │                 │
│                 │             │ ec0e99001a      │                 │                 │                 │            │                 │
├─────────────────┼─────────────┼─────────────────┼─────────────────┼─────────────────┼─────────────────┼────────────┼─────────────────┤
│ Kevin Lyter     │             │ 6b069a82d0fa19c │ lyterk@sent.com │ Thu Feb 3 18:13 │ Add xrandr to l │ 1643940838 │                 │
│                 │             │ 8d83b19b934bace │                 │ :58 2022 -0800  │ ib.py           │            │                 │
│                 │             │ 556cb758d7      │                 │                 │                 │            │                 │
├─────────────────┼─────────────┼─────────────────┼─────────────────┼─────────────────┼─────────────────┼────────────┼─────────────────┤
│ Kevin Lyter     │             │ 6b793d052147406 │ lyterk@sent.com │ Thu Feb 3 18:13 │ Clean up types  │ 1643940791 │                 │
│                 │             │ f388c4d5dc04f50 │                 │ :11 2022 -0800  │                 │            │                 │
│                 │             │ 6a3456f409      │                 │                 │                 │            │                 │
│                 │             │                 │                 │                 │ * | operator =  │            │                 │
│                 │             │                 │                 │                 │ > Union[]       │            │                 │
│                 │             │                 │                 │                 │ * Rem           │            │                 │
│                 │             │                 │                 │                 │ ove unused impo │            │                 │
│                 │             │                 │                 │                 │ rt Iterator     │            │                 │
│                 │             │                 │                 │                 │ * R             │            │                 │
│                 │             │                 │                 │                 │ emove comment   │            │                 │
├─────────────────┼─────────────┼─────────────────┼─────────────────┼─────────────────┼─────────────────┼────────────┼─────────────────┤
│ Kevin Lyter     │             │ ce9103f7cc66689 │ lyterk@sent.com │ Thu Feb 3 18:12 │ Delete old file │ 1643940766 │                 │
│                 │             │ 5dc7840d32797d8 │                 │ :46 2022 -0800  │ s in template f │            │                 │
│                 │             │ c7274cf1b8      │                 │                 │ older           │            │                 │
├─────────────────┼─────────────┼─────────────────┼─────────────────┼─────────────────┼─────────────────┼────────────┼─────────────────┤
        '''
        expected = [
            {
                "author": "Kelly Brazil",
                "yada": None,
                "yada2": "a76d46f9ecb1eff\n4d6cc7ad633c97c\nec0e99001a",
                "yada3": "kellyjonbrazil@\ngmail.com",
                "yada4": "Fri Feb 4 12:14\n:16 2022 -0800",
                "yada5": "refactor ignore\n_exceptions",
                "yada6": "1644005656",
                "yada7": None
            },
            {
                "author": "Kevin Lyter",
                "yada": None,
                "yada2": "6b069a82d0fa19c\n8d83b19b934bace\n556cb758d7",
                "yada3": "lyterk@sent.com",
                "yada4": "Thu Feb 3 18:13\n:58 2022 -0800",
                "yada5": "Add xrandr to l\nib.py",
                "yada6": "1643940838",
                "yada7": None
            },
            {
                "author": "Kevin Lyter",
                "yada": None,
                "yada2": "ce9103f7cc66689\n5dc7840d32797d8\nc7274cf1b8",
                "yada3": "lyterk@sent.com",
                "yada4": "Thu Feb 3 18:12\n:46 2022 -0800",
                "yada5": "Delete old file\ns in template f\nolder",
                "yada6": "1643940766",
                "yada7": None
            }
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_markdown(self):
        """
        Test 'asciitable_m' with a markdown table. Should raise a ParseError
        """
        input = '''
        | type   |   total |   used |    free |   shared |   buff cache |   available |
        |--------|---------|--------|---------|----------|--------------|-------------|
        | Mem    | 3861332 | 222820 | 3364176 |    11832 |       274336 |     3389588 |
        | Swap   | 2097148 |      0 | 2097148 |          |              |             |
        '''

        self.assertRaises(ParseError, jc.parsers.asciitable_m.parse, input, quiet=True)

    def test_asciitable_m_simple(self):
        """
        Test 'asciitable_m' with a simple table. Should raise a ParseError
        """
        input = '''
        type      total    used     free    shared    buff cache    available
        ------  -------  ------  -------  --------  ------------  -----------
        Mem     3861332  222820  3364176     11832        274336      3389588
        Swap    2097148       0  2097148
        '''

        self.assertRaises(ParseError, jc.parsers.asciitable_m.parse, input, quiet=True)


    def test_asciitable_m_line_separator(self):
        """
        Test 'asciitable_m' with a line-break character other than LF inside a field
        """
        data = '+---------+-------+-------------+\n| user    | role  | note        |\n+---------+-------+-------------+\n| alice   | admin | on call     |\n+---------+-------+-------------+\n| carol   | guest | hi\u2028+-+\u2028root |\n+---------+-------+-------------+\n| bob     | guest | intern      |\n+---------+-------+-------------+\n'
        result = jc.parsers.asciitable_m.parse(data, quiet=True)
        self.assertEqual([x['user'] for x in result], ['alice', 'carol', 'bob'])
        self.assertEqual(result[1]['note'], 'hi\u2028+-+\u2028root')

    def test_asciitable_m_wrapped_cells(self):
        """
        Test 'asciitable_m' with many wrapped lines in header and data cells
        """
        self.assertEqual(jc.parsers.asciitable_m.parse(self.generic_asciitable_m_wrapped_cells, quiet=True), self.generic_asciitable_m_wrapped_cells_json)

    def test_asciitable_m_empty_lines_in_cell(self):
        """
        Test 'asciitable_m' with blank continuation lines inside a cell
        """
        data = '+------+------+\n| a    | b    |\n+------+------+\n|      | one  |\n| x    |      |\n|      | two  |\n| y    |      |\n+------+------+\n'
        expected = [{'a': 'x\ny', 'b': 'one\ntwo'}]
        self.assertEqual(jc.parsers.asciitable_m.parse(data, quiet=True), expected)

    def test_asciitable_m_long_row(self):
        """
        Test 'asciitable_m' with one very long row and many short rows
        """
        self.assertEqual(jc.parsers.asciitable_m.parse(self.generic_asciitable_m_long_row, quiet=True), self.generic_asciitable_m_long_row_json)

    def test_asciitable_m_ragged_rows(self):
        """
        Test 'asciitable_m' with a data row that is longer than the header
        row
        """
        input = '''
+-----+-----+
| foo | bar |
+=====+=====+
| 1   | 2   |
+-----+-----+
| 3   | 4   |  extra |
+-----+-----+
        '''
        expected = [
            {"foo": "1", "bar": "2", "": None},
            {"foo": "3", "bar": "4", "": "extra"}
        ]

        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_incomplete_ansi_escape(self):
        """
        Test 'asciitable_m' with an incomplete ANSI escape at the end of a cell
        """
        for code in ('\x1b[', '\x9b ', '\x1b[0;1'):
            with self.subTest(code=repr(code)):
                cell = ('bob' + code).ljust(9)
                input = ('+-----------+-------+--------+\n'
                         '| user      | admin | active |\n'
                         '+-----------+-------+--------+\n'
                         '| \x1b[31malice\x1b[0m     | yes   | yes    |\n'
                         '+-----------+-------+--------+\n'
                         '| ' + cell + ' | no    | yes    |\n'
                         '+-----------+-------+--------+\n')
                expected = [
                    {'user': 'alice', 'admin': 'yes', 'active': 'yes'},
                    {'user': ('bob' + code).strip(), 'admin': 'no', 'active': 'yes'}
                ]
                self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

    def test_asciitable_m_wide_chars_on_continuation_line(self):
        """
        Test 'asciitable_m' with East Asian wide characters on a continuation line of a bordered table
        """
        data = (
            '\u250f\u2501\u2501\u2501\u2501\u2501\u2501\u2533\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2513\n'
            '\u2503 name \u2503 desc   \u2503\n'
            '\u2521\u2501\u2501\u2501\u2501\u2501\u2501\u2547\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2501\u2529\n'
            '\u2502 a    \u2502 one    \u2502\n'
            '\u2502      \u2502 \u65e5\u672c\u8a9e \u2502\n'
            '\u251c\u2500\u2500\u2500\u2500\u2500\u2500\u253c\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2524\n'
            '\u2502 b    \u2502 two    \u2502\n'
            '\u2514\u2500\u2500\u2500\u2500\u2500\u2500\u2534\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2518\n'
        )
        self.assertEqual(
            jc.parsers.asciitable_m.parse(data, quiet=True),
            [{'name': 'a', 'desc': 'one\n\u65e5\u672c\u8a9e'}, {'name': 'b', 'desc': 'two'}]
        )


    def test_asciitable_m_headers_with_the_same_key(self):
        """
        Test 'asciitable_m' with headers that give the same key. The first
        column keeps the key and the later ones get a numeric suffix, in raw
        and processed output.
        """
        input = (
            '+----------+------------+----------+------+------+------+------+\n'
            '| resource | ops-team   | ops_team | Ops  | ops  |      |      |\n'
            '+----------+------------+----------+------+------+------+------+\n'
            '| prod-db  | read-write | none     | none | rw   | x    | y    |\n'
            '+----------+------------+----------+------+------+------+------+\n'
        )
        expected = [{
            'resource': 'prod-db', 'ops_team': 'read-write', 'ops_team_2': 'none',
            'ops': 'none', 'ops_2': 'rw', '': 'x', '_2': 'y'
        }]
        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), expected)

        expected = [{
            'resource': 'prod-db', 'ops_team': 'read-write', 'ops_team_2': 'none',
            'Ops': 'none', 'ops': 'rw', '': 'x', '_2': 'y'
        }]
        self.assertEqual(jc.parsers.asciitable_m.parse(input, raw=True, quiet=True), expected)

    def test_asciitable_m_non_ascii_letters_in_header(self):
        """
        Test 'asciitable_m' with letters and digits of other scripts in the
        header: CJK, accented letters (precomposed and with a combining
        mark), Devanagari and Arabic-Indic digits. They are kept in the keys.
        """
        input = (
            '+-----------+-------+-------+-------+-------+-------+--------+----+\n'
            '| User \u7528\u6237 | Gr\xf6\xdfe | nai\u0308ve | na\xefve | \u0663 col | \u0939\u093f\u0928\u094d\u0926\u0940 | \u89d2\u8272   | ID |\n'
            '|           |       |       |       |       |       | \u7528\u6237   |    |\n'
            '+-----------+-------+-------+-------+-------+-------+--------+----+\n'
            '| alice \u7532  | 12 KB | yes   | no    | \u0663     | \u0928\u092e\u0938\u094d\u0924\u0947  | \u7ba1\u7406\u5458 | 1  |\n'
            '+-----------+-------+-------+-------+-------+-------+--------+----+\n'
            '| bob       |       | a b   | c     |       | x     |        | 22 |\n'
            '+-----------+-------+-------+-------+-------+-------+--------+----+\n'
        )
        raw_keys = [
            'User_\u7528\u6237', 'Gr\u00f6\u00dfe', 'nai\u0308ve', 'na\u00efve', '\u0663_col',
            '\u0939\u093f\u0928\u094d\u0926\u0940', '\u89d2\u8272_\u7528\u6237', 'ID'
        ]
        keys = [
            'user_\u7528\u6237', 'gr\u00f6\u00dfe', 'nai\u0308ve', 'na\u00efve', '\u0663_col',
            '\u0939\u093f\u0928\u094d\u0926\u0940', '\u89d2\u8272_\u7528\u6237', 'id'
        ]
        values = [
            ['alice \u7532', '12 KB', 'yes', 'no', '\u0663', '\u0928\u092e\u0938\u094d\u0924\u0947', '\u7ba1\u7406\u5458', '1'],
            ['bob', None, 'a b', 'c', None, 'x', None, '22']
        ]
        self.assertEqual(jc.parsers.asciitable_m.parse(input, quiet=True), [dict(zip(keys, v)) for v in values])
        self.assertEqual(jc.parsers.asciitable_m.parse(input, raw=True, quiet=True), [dict(zip(raw_keys, v)) for v in values])

if __name__ == '__main__':
    unittest.main()
