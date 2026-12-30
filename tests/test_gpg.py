import os
import unittest
import json
import jc.parsers.gpg

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg.out'), 'r', encoding='utf-8') as f:
        gpg = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg-subpackets.out'), 'r', encoding='utf-8') as f:
        gpg_subpackets = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg-list-config.out'), 'r', encoding='utf-8') as f:
        gpg_list_config = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg-escaped-uid.out'), 'r', encoding='utf-8') as f:
        gpg_escaped_uid = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg.json'), 'r', encoding='utf-8') as f:
        gpg_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg-subpackets.json'), 'r', encoding='utf-8') as f:
        gpg_subpackets_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg-list-config.json'), 'r', encoding='utf-8') as f:
        gpg_list_config_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/gpg-escaped-uid.json'), 'r', encoding='utf-8') as f:
        gpg_escaped_uid_json = json.loads(f.read())


    def test_gpg_line_separators(self):
        """
        Test 'gpg --with-colons' with line-break characters other than LF in a user ID
        """
        data = 'pub:f:1024:17:6C7EE1B8621CC013:899817715:1055898235::m:::scESC:\nuid:f::::::::Werner a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j <wk@g10code.com>:\nuid:f::::::::Werner Koch <wk@gnupg.org>:\n'
        result = jc.parsers.gpg.parse(data, quiet=True)
        self.assertEqual(result[1]['user_id'], 'Werner a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j <wk@g10code.com>')
        self.assertEqual(result[2]['user_id'], 'Werner Koch <wk@gnupg.org>')

    def test_gpg_nodata(self):
        """
        Test 'gpg' with no data
        """
        self.assertEqual(jc.parsers.gpg.parse('', quiet=True), [])

    def test_gpg(self):
        """
        Test 'gpg --with-colons --list-keys --with-fingerprint --with-fingerprint wk@gnupg.org'
        """
        self.assertEqual(jc.parsers.gpg.parse(self.gpg, quiet=True), self.gpg_json)

    def test_gpg_subpackets(self):
        """
        Test 'gpg --with-colons --list-sigs --list-options show-sig-subpackets'
        """
        self.assertEqual(jc.parsers.gpg.parse(self.gpg_subpackets, quiet=True), self.gpg_subpackets_json)

    def test_gpg_list_config(self):
        """
        Test 'gpg --with-colons --list-config' with items that have no special field names (pubkeyname, ciphername, digestname)
        """
        self.assertEqual(jc.parsers.gpg.parse(self.gpg_list_config, quiet=True), self.gpg_list_config_json)

    def test_gpg_list_config_other_item_not_previous_record(self):
        """
        Test 'gpg --with-colons' where a cfg item with no special field names follows another record
        """
        data = 'pub:f:1024:17:6C7EE1B8621CC013:899817715:1055898235::m:::scESC:\ncfg:ciphername:IDEA;3DES;CAST5\n'
        result = jc.parsers.gpg.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['type'], 'pub')
        self.assertIsNot(result[1], result[0])
        self.assertEqual(result[1]['type'], 'cfg')
        self.assertEqual(result[1]['validity'], 'ciphername')
        self.assertEqual(result[1]['key_length'], 'IDEA;3DES;CAST5')

    def test_gpg_escaped_uid(self):
        """
        Test 'gpg --with-colons --list-keys' with a colon, a backslash and a
        tab in the user IDs
        """
        self.assertEqual(jc.parsers.gpg.parse(self.gpg_escaped_uid, quiet=True), self.gpg_escaped_uid_json)

    def test_gpg_escaped_cfg_group(self):
        """
        Test 'gpg --with-colons --list-config group' with a colon in the group name
        """
        result = jc.parsers.gpg.parse('cfg:group:my\\x3agroup:alice@example.com\n', quiet=True)
        self.assertEqual(result[0]['group'], 'my:group')
        self.assertEqual(result[0]['members'], 'alice@example.com')

    def test_gpg_list_config_other_item_first_line(self):
        """
        Test 'gpg --with-colons --list-config pubkeyname', where a cfg item with no special field names is the first line
        """
        result = jc.parsers.gpg.parse('cfg:pubkeyname:RSA;ELG;DSA\n', quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['type'], 'cfg')
        self.assertEqual(result[0]['validity'], 'pubkeyname')
        self.assertEqual(result[0]['key_length'], 'RSA;ELG;DSA')

    def test_gpg_escaped_newline(self):
        """
        Test user IDs of gpg 2.4.7 with a newline, which is printed as `\\n`,
        and with the text `\\n`, which is printed as `\\x5cn`
        """
        data = (
            'uid:u::::1798660000::9FDBBD0E6A5AD0E8A2D5F6C7B8A9010203040506::Line one\\nLine two <nl@example.com>::::::::::0:\n'
            'uid:u::::1798660000::9FDBBD0E6A5AD0E8A2D5F6C7B8A9010203040507::Line one\\x5cnLine two <nl@example.com>::::::::::0:\n'
        )
        self.assertEqual([x['user_id'] for x in jc.parsers.gpg.parse(data, quiet=True)], [
            'Line one\nLine two <nl@example.com>',
            'Line one\\nLine two <nl@example.com>'
        ])


if __name__ == '__main__':
    unittest.main()
