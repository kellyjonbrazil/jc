import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
from jc.exceptions import ParseError
import jc.parsers.git_diff as git_diff
sys.path.pop()


class MyTests(unittest.TestCase):

    def test_git_diff_nodata(self):
        """
        Test 'git diff --name-status' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_git_diff_all_fixtures(self):
        """
        Test 'git diff --name-status' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_git_diff_nul_paths(self):
        # git diff --cached --name-status -z
        data = 'R100\0before.txt\0after\ttab.txt\0A\0two\nlines.txt\0'
        self.assertEqual(git_diff.parse(data, quiet=True), [
            {'status': 'R', 'status_description': 'Renamed', 'similarity': 100,
             'old_path': 'before.txt', 'path': 'after\ttab.txt'},
            {'status': 'A', 'status_description': 'Added', 'similarity': None,
             'old_path': None, 'path': 'two\nlines.txt'},
        ])

    def test_git_diff_nul_raw_paths_are_literal(self):
        data = 'C075\0"old"\0"new\\tname"\0M100\0 spaced \0'
        self.assertEqual(git_diff.parse(data, raw=True, quiet=True), [
            {'status': 'C075', 'similarity': '075',
             'old_path': '"old"', 'path': '"new\\tname"'},
            {'status': 'M100', 'similarity': None,
             'old_path': None, 'path': ' spaced '},
        ])

    def test_git_diff_malformed_nul_records(self):
        for data in ('M\0path', 'M\0\0', 'R100\0old\0', 'C050\0\0new\0',
                     'Z\0path\0', 'A\0path\0M\0', 'M\tpath\0'):
            with self.subTest(data=data), self.assertRaises(ParseError):
                git_diff.parse(data, quiet=True)

    def test_git_diff_rewrite_score(self):
        """
        Test 'git diff -B --name-status' output with a rewrite score (M###)
        """
        data = 'M100\tfoo.txt\n'
        expected = [
            {
                'status': 'M',
                'status_description': 'Modified',
                'similarity': None,
                'old_path': None,
                'path': 'foo.txt',
            }
        ]
        self.assertEqual(git_diff.parse(data, quiet=True), expected)
        self.assertEqual(
            git_diff.parse(data, raw=True, quiet=True),
            [
                {
                    'status': 'M100',
                    'similarity': None,
                    'old_path': None,
                    'path': 'foo.txt',
                }
            ]
        )

    def test_git_diff_type_change_score_and_merge(self):
        """
        Test 'git diff -B --name-status' output with a type change (T###), and 'git diff --cc --name-status' output, which has a letter for each parent
        """
        data = 'T100\ttype\nMM\tboth.txt\nU\tren.txt\n'
        result = git_diff.parse(data, quiet=True)
        self.assertEqual([(x['status'], x['path']) for x in result], [('T', 'type'), ('M', 'both.txt'), ('U', 'ren.txt')])

    def test_git_diff_other_formats_raise_parse_error(self):
        """
        Test non-'--name-status' git diff outputs raise ParseError
        """
        cases = [
            # default unified diff (`git diff`)
            (
                'diff --git a/a.txt b/a.txt\n'
                'index 1111111..2222222 100644\n'
                '--- a/a.txt\n'
                '+++ b/a.txt\n'
                '@@ -1 +1 @@\n'
                '-old\n'
                '+new\n'
            ),
            # `git diff --stat`
            ' a.txt | 2 +-\n 1 file changed, 1 insertion(+), 1 deletion(-)\n',
            # `git diff --numstat`
            '1\t1\ta.txt\n',
            # `git diff --name-only`
            'a.txt\n',
            # `git diff --raw`
            ':100644 100644 1111111 2222222 M\ta.txt\n',
            # `git diff --summary`
            ' create mode 100644 a.txt\n',
        ]
        for data in cases:
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    git_diff.parse(data, quiet=True)
                with self.assertRaises(ParseError):
                    git_diff.parse(data, raw=True, quiet=True)

    def test_git_diff_malformed_lines_raise_parse_error(self):
        """
        Test malformed --name-status lines raise ParseError
        """
        cases = [
            'M\n',
            'M\t\n',
            'M\ta.txt\tb.txt\n',
            'R100\ta.txt\n',
            'R100\ta.txt\t\n',
            'R100\t\tb.txt\n',
            'R\ta.txt\tb.txt\n',
            'C050\ta.txt\n',
            'Z\ta.txt\n',
            'M1000\ta.txt\n',
            'M\ta.txt\nnot valid\n',
        ]
        for data in cases:
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    git_diff.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
