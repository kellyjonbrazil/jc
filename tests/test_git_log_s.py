import os
import json
import unittest
import jc.parsers.git_log_s
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# To create streaming output use:
# $ cat git-log.out | jc --git-log-s | jello -c > git-log-streaming.json    # or jq -sc


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log.out'), 'r', encoding='utf-8') as f:
        generic_git_log = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short.out'), 'r', encoding='utf-8') as f:
        generic_git_log_short = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_short_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-shortstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_short_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium.out'), 'r', encoding='utf-8') as f:
        generic_git_log_medium = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_medium_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-shortstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_medium_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full.out'), 'r', encoding='utf-8') as f:
        generic_git_log_full = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_full_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-shortstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_full_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-shortstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-numstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_numstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-numstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_stat_numstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline.out'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-shortstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_shortstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-hash-in-message-fix.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_hash_in_message_fix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-is-hash-regex-fix.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_is_hash_regex_fix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-blank-author-fix.out'), 'r', encoding='utf-8') as f:
        generic_git_log_blank_author_fix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-merge.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_merge = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-binary.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_binary = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-multi.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_multi = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-patch.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_stat_patch = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_short_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_short_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-shortstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_short_shortstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_medium_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_medium_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-medium-shortstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_medium_shortstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_full_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_full_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-full-shortstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_full_shortstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-shortstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_shortstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-numstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_numstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-numstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_stat_numstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_stat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-shortstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_shortstat_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-streaming-ignore-exceptions.json'), 'r', encoding='utf-8') as f:
        generic_git_log_streaming_ignore_exceptions_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-hash-in-message-fix-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_hash_in_message_fix_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-is-hash-regex-fix-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_is_hash_regex_fix_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-blank-author-fix-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_blank_author_fix_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-merge-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_merge_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-binary-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_binary_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-patch-multi-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_patch_multi_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-stat-patch-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_stat_patch_streaming_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-stat-bad-record.out'), 'r', encoding='utf-8') as f:
        generic_git_log_short_stat_bad_record = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-short-stat-bad-record-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_short_stat_bad_record_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-ambiguous-refname.out'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_ambiguous_refname = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-ambiguous-refname-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_ambiguous_refname_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-name-separator.out'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_name_separator = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-name-separator-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_name_separator_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_quoted_paths_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_quoted_paths_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-numstat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_quoted_paths_numstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-quoted-paths-numstat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_quoted_paths_numstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-summary-name.out'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_summary_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-summary-name-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_summary_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-no-bar.out'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_no_bar = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-no-bar-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_no_bar_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes.out'), 'r', encoding='utf-8') as f:
        generic_git_log_notes = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-review.out'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_review = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-review-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_review_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-fuller.out'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_fuller = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-fuller-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_fuller_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-oneline-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_oneline_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-oneline-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_oneline_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-short-stat-patch.out'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_short_stat_patch = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-notes-short-stat-patch-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_notes_short_stat_patch_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-leading-space.out'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_leading_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-stat-leading-space-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_stat_leading_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate.out'), 'r', encoding='utf-8') as f:
        generic_git_log_decorate = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_decorate_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-full.out'), 'r', encoding='utf-8') as f:
        generic_git_log_decorate_full = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-full-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_decorate_full_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-decorate.out'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_decorate = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-oneline-decorate-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_oneline_decorate_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-decorate-stat.out'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_decorate_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-fuller-decorate-stat-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_fuller_decorate_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-parents-source.out'), 'r', encoding='utf-8') as f:
        generic_git_log_decorate_parents_source = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/git-log-decorate-parents-source-streaming.json'), 'r', encoding='utf-8') as f:
        generic_git_log_decorate_parents_source_json = json.loads(f.read())

    def test_git_log_s_nodata(self):
        """
        Test 'git_log' with no data
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse([], quiet=True)), [])

    def test_git_log_s_unparsable(self):
        data = 'unparsable data'
        g = jc.parsers.git_log_s.parse(data.splitlines(), quiet=True)
        with self.assertRaises(ParseError):
            list(g)

    def test_git_log_s_ignore_exceptions_success(self):
        """
        Test 'git log' with -qq (ignore_exceptions) option
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log.splitlines(), quiet=True, ignore_exceptions=True)), self.generic_git_log_streaming_ignore_exceptions_json)

    def test_ping_s_ignore_exceptions_error(self):
        """
        Test 'ping' with -qq (ignore_exceptions) option option and error
        """
        data_in = 'not git log'
        expected = json.loads('[{"_jc_meta":{"success":false,"error":"ParseError: Not git_log_s data","line":"not git log"}}]')
        self.assertEqual(list(jc.parsers.git_log_s.parse(data_in.splitlines(), quiet=True, ignore_exceptions=True)), expected)

    def test_git_log_s(self):
        """
        Test 'git_log'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log.splitlines(), quiet=True)), self.generic_git_log_streaming_json)

    def test_git_log_short_s(self):
        """
        Test 'git_log --format=short'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_short.splitlines(), quiet=True)), self.generic_git_log_short_streaming_json)

    def test_git_log_short_stat_s(self):
        """
        Test 'git_log --format=short --stat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_short_stat.splitlines(), quiet=True)), self.generic_git_log_short_stat_streaming_json)

    def test_git_log_short_shortstat_s(self):
        """
        Test 'git_log --format=short --shortstat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_short_shortstat.splitlines(), quiet=True)), self.generic_git_log_short_shortstat_streaming_json)

    def test_git_log_medium_s(self):
        """
        Test 'git_log --format=medium'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_medium.splitlines(), quiet=True)), self.generic_git_log_medium_streaming_json)

    def test_git_log_medium_stat_s(self):
        """
        Test 'git_log --format=medium --stat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_medium_stat.splitlines(), quiet=True)), self.generic_git_log_medium_stat_streaming_json)

    def test_git_log_medium_shortstat_s(self):
        """
        Test 'git_log --format=medium --shortstat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_medium_shortstat.splitlines(), quiet=True)), self.generic_git_log_medium_shortstat_streaming_json)

    def test_git_log_full_s(self):
        """
        Test 'git_log --format=full'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_full.splitlines(), quiet=True)), self.generic_git_log_full_streaming_json)

    def test_git_log_full_stat_s(self):
        """
        Test 'git_log --format=full --stat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_full_stat.splitlines(), quiet=True)), self.generic_git_log_full_stat_streaming_json)

    def test_git_log_full_shortstat_s(self):
        """
        Test 'git_log --format=full --shortstat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_full_shortstat.splitlines(), quiet=True)), self.generic_git_log_full_shortstat_streaming_json)

    def test_git_log_fuller_s(self):
        """
        Test 'git_log --format=fuller'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller.splitlines(), quiet=True)), self.generic_git_log_fuller_streaming_json)

    def test_git_log_fuller_stat_s(self):
        """
        Test 'git_log --format=fuller --stat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_stat.splitlines(), quiet=True)), self.generic_git_log_fuller_stat_streaming_json)

    def test_git_log_fuller_shortstat_s(self):
        """
        Test 'git_log --format=fuller --shortstat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_shortstat.splitlines(), quiet=True)), self.generic_git_log_fuller_shortstat_streaming_json)

    def test_git_log_fuller_numstat_s(self):
        """
        Test 'git_log --format=fuller --numstat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_numstat.splitlines(), quiet=True)), self.generic_git_log_fuller_numstat_streaming_json)

    def test_git_log_fuller_stat_numstat_s(self):
        """
        Test 'git_log --format=fuller --stat --numstat' (both flags: files
        should not be counted twice)
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_stat_numstat.splitlines(), quiet=True)), self.generic_git_log_fuller_stat_numstat_streaming_json)

    def test_git_log_oneline_s(self):
        """
        Test 'git_log --format=oneline'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_oneline.splitlines(), quiet=True)), self.generic_git_log_oneline_streaming_json)

    def test_git_log_oneline_stat_s(self):
        """
        Test 'git_log --format=oneline --stat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_oneline_stat.splitlines(), quiet=True)), self.generic_git_log_oneline_stat_streaming_json)

    def test_git_log_oneline_shortstat_s(self):
        """
        Test 'git_log --format=oneline --shortstat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_oneline_shortstat.splitlines(), quiet=True)), self.generic_git_log_oneline_shortstat_streaming_json)

    def test_git_log_fuller_hash_in_message_fix(self):
        """
        Test 'git_log --format=fuller --stat' fix for when a commit message
        contains a line that is only a commit hash value.
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_hash_in_message_fix.splitlines(), quiet=True)), self.generic_git_log_fuller_hash_in_message_fix_streaming_json)

    def test_git_log_fuller_is_hash_fix(self):
        """
        Test 'git_log --format=fuller --stat' fix for when a commit message
        contains a line that evaluated as true to an older _is_hash regex
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_is_hash_regex_fix.splitlines(), quiet=True)), self.generic_git_log_fuller_is_hash_regex_fix_streaming_json)

    def test_git_log_blank_author_fix(self):
        """
        Test 'git_log' fix for when a commit author has a blank name,
        empty email, or both
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_blank_author_fix.splitlines(), quiet=True)), self.generic_git_log_blank_author_fix_streaming_json)

    def test_git_log_fuller_patch_s(self):
        """
        Test 'git_log --format=fuller --patch'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_patch.splitlines(), quiet=True)), self.generic_git_log_fuller_patch_streaming_json)

    def test_git_log_fuller_patch_merge_s(self):
        """
        Test 'git_log --format=fuller --patch' on a merge commit, which has
        no patch of its own
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_patch_merge.splitlines(), quiet=True)), self.generic_git_log_fuller_patch_merge_streaming_json)

    def test_git_log_fuller_patch_binary_s(self):
        """
        Test 'git_log --format=fuller --patch' on a commit that only touches
        a binary file
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_patch_binary.splitlines(), quiet=True)), self.generic_git_log_fuller_patch_binary_streaming_json)

    def test_git_log_fuller_patch_multi_s(self):
        """
        Test 'git_log --format=fuller --patch' with a multi-commit stream
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_patch_multi.splitlines(), quiet=True)), self.generic_git_log_fuller_patch_multi_streaming_json)

    def test_git_log_fuller_stat_patch_s(self):
        """
        Test 'git_log --format=fuller --stat --patch'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_stat_patch.splitlines(), quiet=True)), self.generic_git_log_fuller_stat_patch_streaming_json)


    def test_git_log_s_crlf_lines(self):
        """
        Test git_log with CRLF line endings, split on LF or with line endings kept
        """
        crlf_data = self.generic_git_log.replace('\n', '\r\n')
        self.assertEqual(list(jc.parsers.git_log_s.parse(crlf_data.split('\n'), quiet=True)), self.generic_git_log_streaming_json)
        self.assertEqual(list(jc.parsers.git_log_s.parse(crlf_data.splitlines(keepends=True), quiet=True)), self.generic_git_log_streaming_json)

    def test_git_log_s_bad_record_ignore_exceptions(self):
        """
        Test 'git log --stat 2>&1' with a git warning line before the first
        commit: one error record is emitted and the commits parse normally
        """
        result = list(jc.parsers.git_log_s.parse(self.generic_git_log_stat_ambiguous_refname.splitlines(), quiet=True, ignore_exceptions=True))
        self.assertEqual(result, self.generic_git_log_stat_ambiguous_refname_streaming_json)
        self.assertEqual([r['_jc_meta']['success'] for r in result], [False, True, True])
        self.assertEqual(result[0]['_jc_meta']['line'], "warning: refname 'release' is ambiguous.")

    def test_git_log_s_huge_line_count(self):
        """
        Test 'git log --stat' with a file line count too large for a float:
        the count is null and the commit parses normally
        """
        result = list(jc.parsers.git_log_s.parse(self.generic_git_log_short_stat_bad_record.splitlines(), quiet=True, ignore_exceptions=True))
        self.assertEqual(result, self.generic_git_log_short_stat_bad_record_streaming_json)
        self.assertEqual(result[1]['stats']['file_stats'][0], {'name': 'docs/big.md', 'lines_changed': None})

    def test_git_log_stat_name_separator_s(self):
        """
        Test 'git_log --stat' with file names that contain ' | ' and '|'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_stat_name_separator.splitlines(), quiet=True)), self.generic_git_log_stat_name_separator_json)


    def test_git_log_quoted_paths_stat_s(self):
        """
        Test 'git_log --stat' with quoted file names (non-ASCII, escapes, renames)
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_quoted_paths_stat.splitlines(), quiet=True)), self.generic_git_log_quoted_paths_stat_json)

    def test_git_log_quoted_paths_numstat_s(self):
        """
        Test 'git_log --numstat' with quoted file names (non-ASCII, escapes, renames)
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_quoted_paths_numstat.splitlines(), quiet=True)), self.generic_git_log_quoted_paths_numstat_json)


    def test_git_log_stat_summary_name_s(self):
        """
        Test 'git_log --stat' with file names that contain 'changed, '
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_stat_summary_name.splitlines(), quiet=True)), self.generic_git_log_stat_summary_name_json)


    def test_git_log_stat_no_bar_s(self):
        """
        Test 'git_log --stat --summary' with lines that have no '|' separator
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_stat_no_bar.splitlines(), quiet=True)), self.generic_git_log_stat_no_bar_json)

    def test_git_log_s_oneline_empty_subject(self):
        """
        Test oneline output with an empty subject and a 64 digit (sha256) hash
        """
        h1 = '0123456789abcdef' * 4
        h2 = 'a' * 40
        data = h1 + ' first\n' + h2 + ' \n' + 'b' * 40 + ' last\n'
        result = list(jc.parsers.git_log_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(r['commit'], r['message']) for r in result], [(h1, 'first'), (h2, ''), ('b' * 40, 'last')])

    def test_git_log_s_oneline_abbreviated_hash(self):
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
        result = list(jc.parsers.git_log_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(
            [(r['commit'], r['message'], r['stats']['files']) for r in result],
            [('614849d', 'Add logo | update README', ['README.md', 'logo.bin']), ('6a635da', '', ['app.py'])]
        )

    def test_git_log_s_oneline_abbreviated_hash_numstat(self):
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
        result = list(jc.parsers.git_log_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(
            [(r['commit'], r['message'], r['stats']['file_stats']) for r in result],
            [
                ('8fcebe9', 'Add 1200 lines of data', [{'name': 'data.txt', 'insertions': 1200, 'deletions': 0}]),
                ('7125db3', 'Add README', [{'name': 'README.md', 'insertions': 1, 'deletions': 0}])
            ]
        )

    def test_git_log_s_name_only_file_name_is_not_a_commit(self):
        """
        Test 'git log --format=oneline --name-only' with a file name that
        starts like an abbreviated hash. --name-only is not supported
        """
        data = ['a' * 40 + ' Add report', '2026 report.txt']
        with self.assertRaises(ParseError):
            list(jc.parsers.git_log_s.parse(data, quiet=True))

    def test_git_log_s_author_email_forms(self):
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
        result = list(jc.parsers.git_log_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([(r['author'], r['author_email']) for r in result], [('Jane', 'user at example.com'), ('Jane Q. Doe', 'jane@example.com')])
        self.assertEqual((result[1]['commit_by'], result[1]['commit_by_email']), (None, 'only@example.com'))

    def test_git_log_s_message_indentation(self):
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
        result = list(jc.parsers.git_log_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(result[0]['message'], 'subject\n  indented  \n\ntail')

    def test_git_log_s_oneline_empty_subject_resets_state(self):
        """
        Test lines after an unparsable oneline record do not leak into the next commit
        """
        data = [
            'a' * 40 + ' one',
            'diff --git a/x b/x',
            '+leak',
            'b' * 40 + ' ',
            'c' * 40 + ' next',
        ]
        result = list(jc.parsers.git_log_s.parse(data, quiet=True, ignore_exceptions=True))
        self.assertEqual([(r['commit'], r['message']) for r in result], [('a' * 40, 'one'), ('b' * 40, ''), ('c' * 40, 'next')])
        self.assertNotIn('patch', result[2])

    def test_git_log_notes_s(self):
        """
        Test 'git log' with git notes on the default notes ref
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_notes.splitlines(), quiet=True)), self.generic_git_log_notes_json)

    def test_git_log_notes_review_s(self):
        """
        Test 'git log --notes=review' with notes on another notes ref
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_notes_review.splitlines(), quiet=True)), self.generic_git_log_notes_review_json)

    def test_git_log_notes_stat_s(self):
        """
        Test 'git log --stat' with notes on two notes refs
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_notes_stat.splitlines(), quiet=True)), self.generic_git_log_notes_stat_json)

    def test_git_log_notes_fuller_s(self):
        """
        Test 'git log --format=fuller' with notes on two notes refs
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_notes_fuller.splitlines(), quiet=True)), self.generic_git_log_notes_fuller_json)

    def test_git_log_notes_oneline_stat_s(self):
        """
        Test 'git log --format=oneline --stat' with notes on two notes refs
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_notes_oneline_stat.splitlines(), quiet=True)), self.generic_git_log_notes_oneline_stat_json)

    def test_git_log_notes_short_stat_patch_s(self):
        """
        Test 'git log --format=short --stat --patch' with notes on two notes refs
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_notes_short_stat_patch.splitlines(), quiet=True)), self.generic_git_log_notes_short_stat_patch_json)

    def test_git_log_stat_leading_space_s(self):
        """
        Test 'git log --stat' with file names that start with spaces
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_stat_leading_space.splitlines(), quiet=True)), self.generic_git_log_stat_leading_space_json)

    def test_git_log_medium_decorate_s(self):
        """
        Test 'git log --decorate'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_decorate.splitlines(), quiet=True)), self.generic_git_log_decorate_json)

    def test_git_log_decorate_full_s(self):
        """
        Test 'git log --decorate=full'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_decorate_full.splitlines(), quiet=True)), self.generic_git_log_decorate_full_json)

    def test_git_log_oneline_decorate_s(self):
        """
        Test 'git log --oneline --decorate' (the ref names stay in the message)
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_oneline_decorate.splitlines(), quiet=True)), self.generic_git_log_oneline_decorate_json)

    def test_git_log_fuller_decorate_stat_s(self):
        """
        Test 'git log --format=fuller --decorate --stat'
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_fuller_decorate_stat.splitlines(), quiet=True)), self.generic_git_log_fuller_decorate_stat_json)

    def test_git_log_decorate_parents_source_s(self):
        """
        Test 'git log --parents --source --all -m --decorate --stat' (only the hash and the ref names are kept)
        """
        self.assertEqual(list(jc.parsers.git_log_s.parse(self.generic_git_log_decorate_parents_source.splitlines(), quiet=True)), self.generic_git_log_decorate_parents_source_json)

    def test_git_log_commit_line_s(self):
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
                self.assertEqual(list(jc.parsers.git_log_s.parse([line, 'Author: Jane Doe <jane@example.com>'], quiet=True)), [expected])

    def test_git_log_date_formats_s(self):
        """
        Test 'git log --date=rfc' and 'git log --date=iso'
        """
        for date, epoch, epoch_utc in (
            ('Thu, 24 Dec 2026 16:05:14 -0800', 1798157114, None),
            ('Fri, 25 Dec 2026 00:05:14 +0000', 1798185914, 1798157114),
            ('2026-12-24 16:05:14 -0800', 1798157114, None),
            ('2026-12-25 00:05:14 +0000', 1798185914, 1798157114)
        ):
            with self.subTest(date=date):
                data = [
                    'commit 5fae8c354dd07725f594d4ce62b8a75910fb1c6d',
                    'Author: Jane Doe <jane@example.com>',
                    f'Date:   {date}',
                    '',
                    '    doc update'
                ]
                result = list(jc.parsers.git_log_s.parse(data, quiet=True))
                self.assertEqual(result[0]['date'], date)
                self.assertEqual(result[0]['epoch'], epoch)
                self.assertEqual(result[0]['epoch_utc'], epoch_utc)

    def test_git_log_decorate_s(self):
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
        result = list(jc.parsers.git_log_s.parse(data, quiet=True))
        self.assertEqual(result[0]['commit'], 'a1353a6a4d32759a40419dc6862e72ad7f29c9f8')
        self.assertEqual(result[0]['refs'], 'HEAD -> dev, origin/dev')
        self.assertEqual(result[0]['message'], 'doc update')


    def test_git_log_s_name_status(self):
        """
        Test 'git log --name-status -M -C --find-copies-harder --cc'
        """
        path = os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-24.04/git-log-name-status')
        with open(path + '.out', 'r', encoding='utf-8') as f:
            data = f.read()
        with open(path + '.json', 'r', encoding='utf-8') as f:
            expected = json.loads(f.read())

        self.assertEqual(list(jc.parsers.git_log_s.parse(data.splitlines(True), quiet=True)), expected)

    def test_git_log_s_summary_without_stat(self):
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
                result = list(jc.parsers.git_log_s.parse((data % line).splitlines(), quiet=True))
                self.assertEqual(result, [{
                    'commit': 'c0d55079ca038e1d1a89953cc3c6f1d2e0f60aca',
                    'author': 'Jane Doe',
                    'author_email': 'jane@example.com',
                    'message': 'first'
                }])

    def test_git_log_s_z(self):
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
                    list(jc.parsers.git_log_s.parse(data.splitlines(), quiet=True))


if __name__ == '__main__':
    unittest.main()
