import contextlib
import io
import os
import unittest
import json
from unittest import mock
import jc.parsers.email_address
from jc.cli import JcCli


class MyTests(unittest.TestCase):
    def test_email_address_nodata(self):
        """
        Test 'email_address' with no data
        """
        self.assertEqual(jc.parsers.email_address.parse('', quiet=True), {})


    def test_simple_email(self):
        """
        Test simple email address
        """
        data = r'fred@example.com'
        expected = json.loads(r'''{"username":"fred","domain":"example.com","local":"fred","local_plus_suffix":null,"display_name":null}''')
        self.assertEqual(jc.parsers.email_address.parse(data, quiet=True), expected)


    def test_display_name_email(self):
        """
        Test email address with a display name, including a quoted name with an '@'
        """
        expected = {"username": "fred", "domain": "example.com", "local": "fred+spam", "local_plus_suffix": "spam"}
        cases = (
            ('Fred Example <fred+spam@example.com>', 'Fred Example'),
            ('"fred@home" <fred+spam@example.com>', 'fred@home'),
            ('"Example, Fred \\"F\\"" <fred+spam@example.com>', 'Example, Fred "F"'),
            ('<fred+spam@example.com>', None),
            ('"" <fred+spam@example.com>', None),
            ('  Fred   <  fred+spam@example.com >  ', 'Fred'),
        )
        for data, display_name in cases:
            with self.subTest(data=data):
                self.assertEqual(jc.parsers.email_address.parse(data, quiet=True),
                                 dict(expected, display_name=display_name))


    def test_display_name_unclosed_bracket(self):
        """
        Test email address with a display name and a missing closing '>'
        """
        expected = {"username": "fred", "domain": "example.com", "local": "fred+spam", "local_plus_suffix": "spam"}
        cases = (
            ('Fred Example <fred+spam@example.com', 'Fred Example'),
            ('"Example, Fred" <fred+spam@example.com', 'Example, Fred'),
            ('<fred+spam@example.com', None),
        )
        for data, display_name in cases:
            with self.subTest(data=data):
                self.assertEqual(jc.parsers.email_address.parse(data, quiet=True),
                                 dict(expected, display_name=display_name))


    def test_plus_email(self):
        """
        Test email address with plus syntax
        """
        data = r'fred+spam@example.com'
        expected = json.loads(r'''{"username":"fred","domain":"example.com","local":"fred+spam","local_plus_suffix":"spam","display_name":null}''')
        self.assertEqual(jc.parsers.email_address.parse(data, quiet=True), expected)

    def test_no_at_sign(self):
        """
        Test email address with no @ sign should return empty dict
        """
        data = r'not-an-email'
        expected = {}
        self.assertEqual(jc.parsers.email_address.parse(data, quiet=True), expected)


    def test_not_single_address(self):
        """
        Test text that is not one email address returns an empty dict and a warning
        """
        cases = (
            ('fred+a@example.org,joe@example.com', 'Input is not a single email address (unquoted "," found)'),
            ('fred@example.org,joe.example.com', 'Input is not a single email address (unquoted "," found)'),
            ('fred+a@example.org;joe@example.com', 'Input is not a single email address (unquoted ";" found)'),
            ('fred+a@example.org joe@example.com', 'Input is not a single email address (unquoted whitespace found)'),
            ('fred@example.org\njoe@example.com', 'Input is not a single email address (unquoted whitespace found)'),
            ('fred@example.org(x)', 'Input is not a single email address (unquoted "(" found)'),
            ('fred@(x)example.org', 'Input is not a single email address (unquoted "(" found)'),
            ('fred(a+b)@example.org', 'Input is not a single email address (unquoted "(" found)'),
            ('fred@example.org(@example.com', 'Input is not a single email address (unquoted "(" found)'),
            ('fred@example.org)', 'Input is not a single email address (unquoted ")" found)'),
            ('fred@example.org@example.com', 'Input is not a single email address (more than one unquoted "@" found)'),
            ('"fred@example.org', 'Input is not a single email address (unclosed quote found)'),
            ('"fred@example.org"', 'Input is not a single email address (no unquoted "@" found)'),
            ('fred@example.org, Joe <joe@example.com>', 'Input is not a single email address (unquoted "@" found in display name)'),
            ('Joe <fred@example.org> <joe@example.com>', 'Input is not a single email address (unquoted "<" found in display name)'),
            ('Joe> <joe@example.com', 'Input is not a single email address (unquoted ">" found in display name)'),
            ('"Joe <joe@example.com>', 'Input is not a single email address (unclosed quote found in display name)'),
            ('not-an-email', 'Input is not an email address (no "@" found)'),
            ('Joe <joe>', 'Input is not an email address (no "@" found)'),
        )
        for data, message in cases:
            with self.subTest(data=data):
                stderr = io.StringIO()
                with mock.patch('shutil.get_terminal_size', return_value=os.terminal_size((500, 24))), \
                     contextlib.redirect_stderr(stderr):
                    self.assertEqual(jc.parsers.email_address.parse(data), {})
                self.assertEqual(stderr.getvalue(), f'jc:  Warning - {message}\n')

                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(jc.parsers.email_address.parse(data, quiet=True), {})
                self.assertEqual(stderr.getvalue(), '')


    def test_not_single_address_slurp(self):
        """
        Test each line of slurped input that is not one address gets {} and its own warning
        """
        data = 'fred+a@example.org,joe@example.com\nfred@example.com\nnot-an-email\n'
        expected = [
            {},
            {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": None},
            {}
        ]
        stderr = io.StringIO()
        with mock.patch('shutil.get_terminal_size', return_value=os.terminal_size((500, 24))), \
             contextlib.redirect_stderr(stderr):
            cli = JcCli()
            cli.parser_name = 'email_address'
            cli.parser_module = jc.parsers.email_address
            cli.data_in = data
            cli.create_slurp_output()
        self.assertEqual(cli.data_out, expected)
        self.assertEqual(stderr.getvalue(),
                         'jc:  Warning - Input is not a single email address (unquoted "," found)\n'
                         'jc:  Warning - Input is not an email address (no "@" found)\n')


    def test_quoted_single_address(self):
        """
        Test quoted local parts and quoted display names are parsed without a warning
        """
        cases = (
            ('fred@example.com',
             {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": None}),
            ('fred+spam@example.com',
             {"username": "fred", "domain": "example.com", "local": "fred+spam", "local_plus_suffix": "spam", "display_name": None}),
            ('Fred Example <fred@example.com>',
             {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": "Fred Example"}),
            ('"Example, Fred" <fred@example.com>',
             {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": "Example, Fred"}),
            ('Example, Fred <fred@example.com>',
             {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": "Example, Fred"}),
            ('Fred; Joe <fred@example.com',
             {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": "Fred; Joe"}),
            ('Fred Example <fred@example.com',
             {"username": "fred", "domain": "example.com", "local": "fred", "local_plus_suffix": None, "display_name": "Fred Example"}),
            ('"a@b"@example.com',
             {"username": '"a@b"', "domain": "example.com", "local": '"a@b"', "local_plus_suffix": None, "display_name": None}),
            ('"fred example"@example.com',
             {"username": '"fred example"', "domain": "example.com", "local": '"fred example"', "local_plus_suffix": None, "display_name": None}),
            ('"a\\"@b,c"@example.com',
             {"username": '"a\\"@b,c"', "domain": "example.com", "local": '"a\\"@b,c"', "local_plus_suffix": None, "display_name": None}),
            ('"fred+spam"@example.com',
             {"username": '"fred+spam"', "domain": "example.com", "local": '"fred+spam"', "local_plus_suffix": None, "display_name": None}),
            ('"fred"+spam@example.com',
             {"username": '"fred"', "domain": "example.com", "local": '"fred"+spam', "local_plus_suffix": "spam", "display_name": None}),
            ('"a\\"+b"@example.com',
             {"username": '"a\\"+b"', "domain": "example.com", "local": '"a\\"+b"', "local_plus_suffix": None, "display_name": None}),
            ('fred@[IPv6:2001:db8::1]',
             {"username": "fred", "domain": "[IPv6:2001:db8::1]", "local": "fred", "local_plus_suffix": None, "display_name": None}),
        )
        for data, expected in cases:
            with self.subTest(data=data):
                stderr = io.StringIO()
                with contextlib.redirect_stderr(stderr):
                    self.assertEqual(jc.parsers.email_address.parse(data), expected)
                self.assertEqual(stderr.getvalue(), '')


if __name__ == '__main__':
    unittest.main()
