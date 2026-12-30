import os
import unittest
import json
from jc.exceptions import ParseError
import jc.parsers.git_log

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log.out'), 'r', encoding='utf-8') as f:
        git_log = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short.out'), 'r', encoding='utf-8') as f:
        git_log_short = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-stat.out'), 'r', encoding='utf-8') as f:
        git_log_short_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-shortstat.out'), 'r', encoding='utf-8') as f:
        git_log_short_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium.out'), 'r', encoding='utf-8') as f:
        git_log_medium = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-stat.out'), 'r', encoding='utf-8') as f:
        git_log_medium_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-shortstat.out'), 'r', encoding='utf-8') as f:
        git_log_medium_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full.out'), 'r', encoding='utf-8') as f:
        git_log_full = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-stat.out'), 'r', encoding='utf-8') as f:
        git_log_full_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-shortstat.out'), 'r', encoding='utf-8') as f:
        git_log_full_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller.out'), 'r', encoding='utf-8') as f:
        git_log_fuller = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-shortstat.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-numstat.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_numstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-numstat.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_stat_numstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline.out'), 'r', encoding='utf-8') as f:
        git_log_oneline = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-stat.out'), 'r', encoding='utf-8') as f:
        git_log_oneline_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-shortstat.out'), 'r', encoding='utf-8') as f:
        git_log_oneline_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-hash-in-message-fix.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_hash_in_message_fix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-is-hash-regex-fix.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_is_hash_regex_fix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-blank-author-fix.out'), 'r', encoding='utf-8') as f:
        git_log_blank_author_fix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-merge.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_merge = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-binary.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_binary = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-multi.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_multi = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-patch.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_stat_patch = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-line-separator.out'), 'r', encoding='utf-8') as f:
        git_log_line_separator = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log.json'), 'r', encoding='utf-8') as f:
        git_log_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short.json'), 'r', encoding='utf-8') as f:
        git_log_short_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-stat.json'), 'r', encoding='utf-8') as f:
        git_log_short_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-shortstat.json'), 'r', encoding='utf-8') as f:
        git_log_short_shortstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium.json'), 'r', encoding='utf-8') as f:
        git_log_medium_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-stat.json'), 'r', encoding='utf-8') as f:
        git_log_medium_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-shortstat.json'), 'r', encoding='utf-8') as f:
        git_log_medium_shortstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full.json'), 'r', encoding='utf-8') as f:
        git_log_full_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-stat.json'), 'r', encoding='utf-8') as f:
        git_log_full_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-shortstat.json'), 'r', encoding='utf-8') as f:
        git_log_full_shortstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-shortstat.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_shortstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-numstat.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_numstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-numstat.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_stat_numstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline.json'), 'r', encoding='utf-8') as f:
        git_log_oneline_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-stat.json'), 'r', encoding='utf-8') as f:
        git_log_oneline_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-shortstat.json'), 'r', encoding='utf-8') as f:
        git_log_oneline_shortstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-hash-in-message-fix.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_hash_in_message_fix_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-is-hash-regex-fix.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_is_hash_regex_fix_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-blank-author-fix.json'), 'r', encoding='utf-8') as f:
        git_log_blank_author_fix_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-merge.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_merge_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-binary.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_binary_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-multi.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_patch_multi_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-patch.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_stat_patch_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-line-separator.json'), 'r', encoding='utf-8') as f:
        git_log_line_separator_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-name-separator.out'), 'r', encoding='utf-8') as f:
        git_log_stat_name_separator = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-name-separator.json'), 'r', encoding='utf-8') as f:
        git_log_stat_name_separator_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-stat.out'), 'r', encoding='utf-8') as f:
        git_log_quoted_paths_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-stat.json'), 'r', encoding='utf-8') as f:
        git_log_quoted_paths_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-numstat.out'), 'r', encoding='utf-8') as f:
        git_log_quoted_paths_numstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-numstat.json'), 'r', encoding='utf-8') as f:
        git_log_quoted_paths_numstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-summary-name.out'), 'r', encoding='utf-8') as f:
        git_log_stat_summary_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-summary-name.json'), 'r', encoding='utf-8') as f:
        git_log_stat_summary_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-no-bar.out'), 'r', encoding='utf-8') as f:
        git_log_stat_no_bar = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-no-bar.json'), 'r', encoding='utf-8') as f:
        git_log_stat_no_bar_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes.out'), 'r', encoding='utf-8') as f:
        git_log_notes = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes.json'), 'r', encoding='utf-8') as f:
        git_log_notes_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-review.out'), 'r', encoding='utf-8') as f:
        git_log_notes_review = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-review.json'), 'r', encoding='utf-8') as f:
        git_log_notes_review_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-stat.out'), 'r', encoding='utf-8') as f:
        git_log_notes_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-stat.json'), 'r', encoding='utf-8') as f:
        git_log_notes_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-fuller.out'), 'r', encoding='utf-8') as f:
        git_log_notes_fuller = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-fuller.json'), 'r', encoding='utf-8') as f:
        git_log_notes_fuller_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-oneline-stat.out'), 'r', encoding='utf-8') as f:
        git_log_notes_oneline_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-oneline-stat.json'), 'r', encoding='utf-8') as f:
        git_log_notes_oneline_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-short-stat-patch.out'), 'r', encoding='utf-8') as f:
        git_log_notes_short_stat_patch = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-short-stat-patch.json'), 'r', encoding='utf-8') as f:
        git_log_notes_short_stat_patch_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-leading-space.out'), 'r', encoding='utf-8') as f:
        git_log_stat_leading_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-leading-space.json'), 'r', encoding='utf-8') as f:
        git_log_stat_leading_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate.out'), 'r', encoding='utf-8') as f:
        git_log_decorate = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate.json'), 'r', encoding='utf-8') as f:
        git_log_decorate_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-full.out'), 'r', encoding='utf-8') as f:
        git_log_decorate_full = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-full.json'), 'r', encoding='utf-8') as f:
        git_log_decorate_full_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-decorate.out'), 'r', encoding='utf-8') as f:
        git_log_oneline_decorate = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-decorate.json'), 'r', encoding='utf-8') as f:
        git_log_oneline_decorate_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-decorate-stat.out'), 'r', encoding='utf-8') as f:
        git_log_fuller_decorate_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-decorate-stat.json'), 'r', encoding='utf-8') as f:
        git_log_fuller_decorate_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-parents-source.out'), 'r', encoding='utf-8') as f:
        git_log_decorate_parents_source = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-parents-source.json'), 'r', encoding='utf-8') as f:
        git_log_decorate_parents_source_json = json.loads(f.read())

    def test_git_log_nodata(self):
        """
        Test 'git_log' with no data
        """
        self.assertEqual(jc.parsers.git_log.parse('', quiet=True), [])

    def test_git_log(self):
        """
        Test 'git_log'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log, quiet=True), self.git_log_json)

    def test_git_log_short(self):
        """
        Test 'git_log --format=short'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_short, quiet=True), self.git_log_short_json)

    def test_git_log_short_stat(self):
        """
        Test 'git_log --format=short --stat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_short_stat, quiet=True), self.git_log_short_stat_json)

    def test_git_log_short_shortstat(self):
        """
        Test 'git_log --format=short --shortstat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_short_shortstat, quiet=True), self.git_log_short_shortstat_json)

    def test_git_log_medium(self):
        """
        Test 'git_log --format=medium'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_medium, quiet=True), self.git_log_medium_json)

    def test_git_log_medium_stat(self):
        """
        Test 'git_log --format=medium --stat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_medium_stat, quiet=True), self.git_log_medium_stat_json)

    def test_git_log_medium_shortstat(self):
        """
        Test 'git_log --format=medium --shortstat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_medium_shortstat, quiet=True), self.git_log_medium_shortstat_json)

    def test_git_log_full(self):
        """
        Test 'git_log --format=full'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_full, quiet=True), self.git_log_full_json)

    def test_git_log_full_stat(self):
        """
        Test 'git_log --format=full --stat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_full_stat, quiet=True), self.git_log_full_stat_json)

    def test_git_log_full_shortstat(self):
        """
        Test 'git_log --format=full --shortstat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_full_shortstat, quiet=True), self.git_log_full_shortstat_json)

    def test_git_log_fuller(self):
        """
        Test 'git_log --format=fuller'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller, quiet=True), self.git_log_fuller_json)

    def test_git_log_fuller_stat(self):
        """
        Test 'git_log --format=fuller --stat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_stat, quiet=True), self.git_log_fuller_stat_json)

    def test_git_log_fuller_shortstat(self):
        """
        Test 'git_log --format=fuller --shortstat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_shortstat, quiet=True), self.git_log_fuller_shortstat_json)

    def test_git_log_fuller_numstat(self):
        """
        Test 'git_log --format=fuller --numstat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_numstat, quiet=True), self.git_log_fuller_numstat_json)

    def test_git_log_fuller_stat_numstat(self):
        """
        Test 'git_log --format=fuller --stat --numstat' (both flags: files
        should not be counted twice)
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_stat_numstat, quiet=True), self.git_log_fuller_stat_numstat_json)

    def test_git_log_oneline(self):
        """
        Test 'git_log --format=oneline'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_oneline, quiet=True), self.git_log_oneline_json)

    def test_git_log_oneline_stat(self):
        """
        Test 'git_log --format=oneline --stat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_oneline_stat, quiet=True), self.git_log_oneline_stat_json)

    def test_git_log_oneline_shortstat(self):
        """
        Test 'git_log --format=oneline --shortstat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_oneline_shortstat, quiet=True), self.git_log_oneline_shortstat_json)

    def test_git_log_fuller_hash_in_message_fix(self):
        """
        Test 'git_log --format=fuller --stat' fix for when a commit message
        contains a line that is only a commit hash value.
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_hash_in_message_fix, quiet=True), self.git_log_fuller_hash_in_message_fix_json)

    def test_git_log_fuller_is_hash_fix(self):
        """
        Test 'git_log --format=fuller --stat' fix for when a commit message
        contains a line that evaluated as true to an older _is_hash regex
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_is_hash_regex_fix, quiet=True), self.git_log_fuller_is_hash_regex_fix_json)

    def test_git_log_blank_author_fix(self):
        """
        Test 'git_log' fix for when a commit author has a blank name,
        empty email, or both
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_blank_author_fix, quiet=True), self.git_log_blank_author_fix_json)

    def test_git_log_fuller_patch(self):
        """
        Test 'git_log --format=fuller --patch'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_patch, quiet=True), self.git_log_fuller_patch_json)

    def test_git_log_fuller_patch_merge(self):
        """
        Test 'git_log --format=fuller --patch' on a merge commit, which has
        no patch of its own
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_patch_merge, quiet=True), self.git_log_fuller_patch_merge_json)

    def test_git_log_fuller_patch_binary(self):
        """
        Test 'git_log --format=fuller --patch' on a commit that only touches
        a binary file
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_patch_binary, quiet=True), self.git_log_fuller_patch_binary_json)

    def test_git_log_fuller_patch_multi(self):
        """
        Test 'git_log --format=fuller --patch' with a multi-commit stream
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_patch_multi, quiet=True), self.git_log_fuller_patch_multi_json)

    def test_git_log_fuller_stat_patch(self):
        """
        Test 'git_log --format=fuller --stat --patch'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_stat_patch, quiet=True), self.git_log_fuller_stat_patch_json)

    def test_git_log_line_separator(self):
        """
        Test 'git_log' with a commit message containing U+2028 (LINE
        SEPARATOR) followed by a fake commit header: still a single commit
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_line_separator, quiet=True), self.git_log_line_separator_json)

    def test_git_log_stat_name_separator(self):
        """
        Test 'git_log --stat' with file names that contain ' | ' and '|'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_stat_name_separator, quiet=True), self.git_log_stat_name_separator_json)


    def test_git_log_quoted_paths_stat(self):
        """
        Test 'git_log --stat' with quoted file names (non-ASCII, escapes, renames)
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_quoted_paths_stat, quiet=True), self.git_log_quoted_paths_stat_json)

    def test_git_log_quoted_paths_numstat(self):
        """
        Test 'git_log --numstat' with quoted file names (non-ASCII, escapes, renames)
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_quoted_paths_numstat, quiet=True), self.git_log_quoted_paths_numstat_json)


    def test_git_log_stat_summary_name(self):
        """
        Test 'git_log --stat' with file names that contain 'changed, '
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_stat_summary_name, quiet=True), self.git_log_stat_summary_name_json)


    def test_git_log_stat_no_bar(self):
        """
        Test 'git_log --stat --summary' with lines that have no '|' separator
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_stat_no_bar, quiet=True), self.git_log_stat_no_bar_json)

    def test_git_log_oneline_empty_subject(self):
        """
        Test oneline output with an empty subject and a 64 digit (sha256) hash
        """
        h1 = '0123456789abcdef' * 4
        h2 = 'a' * 40
        data = h1 + ' first\n' + h2 + ' \n' + 'b' * 40 + ' last\n'
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual([(r['commit'], r['message']) for r in result], [(h1, 'first'), (h2, ''), ('b' * 40, 'last')])

    def test_git_log_oneline_abbreviated_hash(self):
        """
        Test 'git log --oneline --stat', which abbreviates the hashes
        """
        data = (
            '614849d Add logo | update README\n'
            ' README.md |   1 +\n'
            ' logo.bin  | Bin 0 -> 3 bytes\n'
            ' 2 files changed, 1 insertion(+)\n'
            '6a635da \n'
            ' app.py | 1 +\n'
            ' 1 file changed, 1 insertion(+)\n'
        )
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual(
            [(r['commit'], r['message'], r['stats']['files']) for r in result],
            [('614849d', 'Add logo | update README', ['README.md', 'logo.bin']), ('6a635da', '', ['app.py'])]
        )

    def test_git_log_oneline_abbreviated_hash_numstat(self):
        """
        Test 'git log --oneline --numstat' with a line count that looks like
        an abbreviated hash
        """
        data = (
            '8fcebe9 Add 1200 lines of data\n'
            '1200\t0\tdata.txt\n'
            '7125db3 Add README\n'
            '1\t0\tREADME.md\n'
        )
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual(
            [(r['commit'], r['message'], r['stats']['file_stats']) for r in result],
            [
                ('8fcebe9', 'Add 1200 lines of data', [{'name': 'data.txt', 'insertions': 1200, 'deletions': 0}]),
                ('7125db3', 'Add README', [{'name': 'README.md', 'insertions': 1, 'deletions': 0}])
            ]
        )

    def test_git_log_name_only_file_name_is_not_a_commit(self):
        """
        Test 'git log --abbrev-commit --name-only' and 'git log
        --format=oneline --name-only' with a file name that starts like an
        abbreviated hash
        """
        data = (
            'commit aaaaaaa\n'
            'Author: Jane <jane@example.com>\n'
            'Date:   Tue Dec 1 10:00:00 2026 +0000\n\n'
            '    Add report\n\n'
            '2026 report.txt\n'
        )
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual([(r['commit'], r['message']) for r in result], [('aaaaaaa', 'Add report')])

        data = 'a' * 40 + ' Add report\n2026 report.txt\n'
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual([(r['commit'], r['message']) for r in result], [('a' * 40, 'Add report')])

    def test_git_log_author_email_forms(self):
        """
        Test names and emails that are not in the plain 'name <email>' form
        """
        data = (
            'commit ' + 'a' * 40 + '\n'
            'Author: Jane <user at example.com>\n'
            'Date:   Sat Aug 13 15:03:52 2021 -0700\n\n'
            '    one\n'
            'commit ' + 'b' * 40 + '\n'
            'Author: Jane Q. Doe <jane@example.com>\n'
            'Commit: <only@example.com>\n'
            'Date:   Sat Aug 13 15:03:52 2021 -0700\n\n'
            '    two\n'
        )
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual([(r['author'], r['author_email']) for r in result], [('Jane', 'user at example.com'), ('Jane Q. Doe', 'jane@example.com')])
        self.assertEqual((result[1]['commit_by'], result[1]['commit_by_email']), (None, 'only@example.com'))

    def test_git_log_message_indentation(self):
        """
        Test only the 4 space indent is removed from message lines
        """
        data = (
            'commit ' + 'a' * 40 + '\n'
            'Author: Jane <jane@example.com>\n'
            'Date:   Sat Aug 13 15:03:52 2021 -0700\n\n'
            '    subject\n'
            '      indented  \n'
            '    \n'
            '    tail\n'
        )
        result = jc.parsers.git_log.parse(data, quiet=True)
        self.assertEqual(result[0]['message'], 'subject\n  indented  \n\ntail')

    def test_git_log_notes(self):
        """
        Test 'git log' with git notes on the default notes ref
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_notes, quiet=True), self.git_log_notes_json)

    def test_git_log_notes_review(self):
        """
        Test 'git log --notes=review' with notes on another notes ref
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_notes_review, quiet=True), self.git_log_notes_review_json)

    def test_git_log_notes_stat(self):
        """
        Test 'git log --stat' with notes on two notes refs
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_notes_stat, quiet=True), self.git_log_notes_stat_json)

    def test_git_log_notes_fuller(self):
        """
        Test 'git log --format=fuller' with notes on two notes refs
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_notes_fuller, quiet=True), self.git_log_notes_fuller_json)

    def test_git_log_notes_oneline_stat(self):
        """
        Test 'git log --format=oneline --stat' with notes on two notes refs
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_notes_oneline_stat, quiet=True), self.git_log_notes_oneline_stat_json)

    def test_git_log_notes_short_stat_patch(self):
        """
        Test 'git log --format=short --stat --patch' with notes on two notes refs
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_notes_short_stat_patch, quiet=True), self.git_log_notes_short_stat_patch_json)

    def test_git_log_stat_leading_space(self):
        """
        Test 'git log --stat' with file names that start with spaces
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_stat_leading_space, quiet=True), self.git_log_stat_leading_space_json)

    def test_git_log_medium_decorate(self):
        """
        Test 'git log --decorate'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_decorate, quiet=True), self.git_log_decorate_json)

    def test_git_log_decorate_full(self):
        """
        Test 'git log --decorate=full'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_decorate_full, quiet=True), self.git_log_decorate_full_json)

    def test_git_log_oneline_decorate(self):
        """
        Test 'git log --oneline --decorate' (the ref names stay in the message)
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_oneline_decorate, quiet=True), self.git_log_oneline_decorate_json)

    def test_git_log_fuller_decorate_stat(self):
        """
        Test 'git log --format=fuller --decorate --stat'
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_fuller_decorate_stat, quiet=True), self.git_log_fuller_decorate_stat_json)

    def test_git_log_decorate_parents_source(self):
        """
        Test 'git log --parents --source --all -m --decorate --stat' (only the hash and the ref names are kept)
        """
        self.assertEqual(jc.parsers.git_log.parse(self.git_log_decorate_parents_source, quiet=True), self.git_log_decorate_parents_source_json)

    def test_git_log_commit_line(self):
        """
        Test 'commit' lines with more words after the hash
        """
        for line, commit, refs in (
            # (commit line, commit, refs)
            ('commit 55e2ec0edeb02fee27357c0c8919d263e1932615 (HEAD, v1.1, master)',
             '55e2ec0edeb02fee27357c0c8919d263e1932615', 'HEAD, v1.1, master'),
            ('commit 2d9173a183c27bde6d80fcb22dbe38abc7dc8d2e (from 9a1e43d87a3eef66168b8bbfcf524d9a590046cf)',
             '2d9173a183c27bde6d80fcb22dbe38abc7dc8d2e', None),
            ('commit 405b920d5347d17f1977533ebe0f57114ec19324 ed1a9ba1a4b58d9bf05ec7b359fcefb7b5abdbcf',
             '405b920d5347d17f1977533ebe0f57114ec19324', None),
            ('commit ba915d1bb4205e80297f35aee2da7a97191f4503\trefs/notes/commits',
             'ba915d1bb4205e80297f35aee2da7a97191f4503', None),
            ('commit < 55e2ec0edeb02fee27357c0c8919d263e1932615',
             '< 55e2ec0edeb02fee27357c0c8919d263e1932615', None)
        ):
            with self.subTest(line=line):
                expected = {'commit': commit, 'author': 'Jane Doe', 'author_email': 'jane@example.com'}
                if refs:
                    expected['refs'] = refs
                self.assertEqual(jc.parsers.git_log.parse(line + '\nAuthor: Jane Doe <jane@example.com>\n', quiet=True), [expected])

    def test_git_log_date_formats(self):
        """
        Test 'git log --date=rfc' and 'git log --date=iso'
        """
        commit = (
            'commit 5fae8c354dd07725f594d4ce62b8a75910fb1c6d\n'
            'Author: Jane Doe <jane@example.com>\n'
            'Date:   {}\n'
            '\n'
            '    doc update\n'
        )

        for date, epoch, epoch_utc in (
            ('Thu, 24 Dec 2026 16:05:14 -0800', 1798157114, None),
            ('Fri, 25 Dec 2026 00:05:14 +0000', 1798185914, 1798157114),
            ('2026-12-24 16:05:14 -0800', 1798157114, None),
            ('2026-12-25 00:05:14 +0000', 1798185914, 1798157114)
        ):
            with self.subTest(date=date):
                data = commit.format(date)
                result = jc.parsers.git_log.parse(data, quiet=True)
                self.assertEqual(result[0]['date'], date)
                self.assertEqual(result[0]['epoch'], epoch)
                self.assertEqual(result[0]['epoch_utc'], epoch_utc)

    def test_git_log_decorate(self):
        """
        Test 'git log --decorate' with ref names after the hash
        """
        data = [
            'commit a1353a6a4d32759a40419dc6862e72ad7f29c9f8 (HEAD -> dev, origin/dev)',
            'Author: Jane Doe <jane@example.com>',
            'Date:   Mon Dec 28 18:56:42 2026 -0800',
            '',
            '    doc update',
        ]
        result = jc.parsers.git_log.parse('\n'.join(data), quiet=True)
        self.assertEqual(result[0]['commit'], 'a1353a6a4d32759a40419dc6862e72ad7f29c9f8')
        self.assertEqual(result[0]['refs'], 'HEAD -> dev, origin/dev')
        self.assertEqual(result[0]['message'], 'doc update')

    def test_git_log_graph(self):
        """
        Test 'git log --graph' raises ParseError
        """
        data = [
            '*   commit b2c094e795c5a18d1cb4a188567bff254fc2f1e3',
            r'|\  Merge: 4a2aa52 1ee230e',
            '| | Author: Jane Doe <jane@example.com>',
            '| | Date:   Tue Dec 29 13:22:52 2026 -0800',
            '| | ',
            '| |     Merge s',
        ]
        with self.assertRaises(ParseError):
            jc.parsers.git_log.parse('\n'.join(data), quiet=True)

    def test_git_log_graph_stat(self):
        """
        Test 'git log --graph --stat' raises ParseError
        """
        data = [
            '* commit 0397d878a34bd8753bd20dd3f978dd217b76971a',
            '| Author: Joe User <joeuser@example.com>',
            '| Date:   Tue Jan 2 07:15:00 2024 -0800',
            '| ',
            '|     Add the readme',
            '| ',
            '|  README.md | 1 +',
            '|  1 file changed, 1 insertion(+)',
            '| ',
            '* commit cc5cf9675fe8a1716a4137a7ffe3c9bea3d1d4f1',
            '  Author: Joe User <joeuser@example.com>',
            '  Date:   Mon Jan 1 10:15:00 2024 -0800',
            '  ',
            '      First commit',
            '  ',
            '   src/main.c | 4 ++++',
            '   1 file changed, 4 insertions(+)',
        ]
        with self.assertRaises(ParseError):
            jc.parsers.git_log.parse('\n'.join(data), quiet=True)


    def test_git_log_name_status(self):
        """
        Test 'git log --name-status -M -C --find-copies-harder --cc'
        """
        path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/git-log-name-status')
        with open(path + '.out', 'r', encoding='utf-8') as f:
            data = f.read()
        with open(path + '.json', 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())

        self.assertEqual(jc.parsers.git_log.parse(data, quiet=True), expected)

    def test_git_log_oneline_name_status(self):
        """
        Test 'git log --oneline --name-status'
        """
        data = '41d82fe Copy\nA\tcopy.txt\nR097\tnumbers.txt\tnew numbers.txt\n648de0b Merge topic\n'
        self.assertEqual(jc.parsers.git_log.parse(data, raw=True, quiet=True), [
            {
                'commit': '41d82fe',
                'message': 'Copy',
                'stats': {
                    'files': ['copy.txt', 'new numbers.txt'],
                    'file_stats': [
                        {'name': 'copy.txt', 'status': 'A'},
                        {'name': 'new numbers.txt', 'status': 'R', 'similarity': '097', 'old_name': 'numbers.txt'}
                    ]
                }
            },
            {'commit': '648de0b', 'message': 'Merge topic'}
        ])

    def test_git_log_summary_without_stat(self):
        """
        Test 'git log --summary' and '--dirstat' without '--stat': their lines
        are not files
        """
        data = (
            'commit c0d55079ca038e1d1a89953cc3c6f1d2e0f60aca\n'
            'Author: Jane Doe <jane@example.com>\n'
            '\n'
            '    first\n'
            '\n'
            '%s\n'
        )
        for line in (
            ' create mode 100644 a | b.txt',
            ' delete mode 100644 copy.txt',
            ' rename src/{main.c => app.c} (90%)',
            ' mode change 100644 => 100755 src/util.c',
            '  50.0% src/',
        ):
            with self.subTest(line=line):
                result = jc.parsers.git_log.parse(data % line, quiet=True)
                self.assertEqual(result, [{
                    'commit': 'c0d55079ca038e1d1a89953cc3c6f1d2e0f60aca',
                    'author': 'Jane Doe',
                    'author_email': 'jane@example.com',
                    'message': 'first'
                }])

    def test_git_log_z(self):
        """
        Test that 'git log -z' raises ParseError
        """
        hashes = ('c0d55079ca038e1d1a89953cc3c6f1d2e0f60aca', '9fa23f22807050379dfbae9e2fb52028a055b018')
        for data in (
            'commit %s\nAuthor: Jane Doe <jane@example.com>\n\n    second\n\0commit %s\nAuthor: Jane Doe <jane@example.com>\n\n    first\n' % hashes,
            '%s second\0%s first\0' % hashes,
            'c0d5507 second\x009fa23f2 first\0'
        ):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.git_log.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
