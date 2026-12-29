import os
import unittest
import json
import jc.parsers.rsync

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i.out'), 'r', encoding='utf-8') as f:
        generic_rsync_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-ivvv.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_ivvv = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_ivvv = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-ivvv-nochange.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_ivvv_nochange = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-nochange.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_ivvv_nochange = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-logfile.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_logfile = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-v-logfile.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_v_logfile = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vv-logfile.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vv_logfile = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vvv-logfile.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vvv_logfile = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vvv-logfile-nochange.out'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vvv_logfile_nochange = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-logfile-nochange.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_i_vvv_logfile_nochange = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-stats.out'), 'r', encoding='utf-8') as f:
        generic_rsync_i_stats = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-ai-stats-openrsync.out'), 'r', encoding='utf-8') as f:
        generic_rsync_ai_stats_openrsync = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aih-stats-openrsync.out'), 'r', encoding='utf-8') as f:
        generic_rsync_aih_stats_openrsync = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-delete.out'), 'r', encoding='utf-8') as f:
        generic_rsync_i_delete = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-delete-logfile.out'), 'r', encoding='utf-8') as f:
        generic_rsync_i_delete_logfile = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivvu-summary-name.out'), 'r', encoding='utf-8') as f:
        generic_rsync_aivvu_summary_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivvuh-logfile-summary-name.out'), 'r', encoding='utf-8') as f:
        generic_rsync_aivvuh_logfile_summary_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivh.out'), 'r', encoding='utf-8') as f:
        generic_rsync_aivh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aiuv-info-skip-first.out'), 'r', encoding='utf-8') as f:
        generic_rsync_aiuv_info_skip_first = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-ivvv.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_ivvv_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_ivvv_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-ivvv-nochange.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_ivvv_nochange_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-nochange.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_ivvv_nochange_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-logfile.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_logfile_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-v-logfile.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_v_logfile_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vv-logfile.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vv_logfile_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vvv-logfile.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vvv_logfile_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vvv-logfile-nochange.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vvv_logfile_nochange_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-logfile-nochange.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_i_vvv_logfile_nochange_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-stats.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_stats_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-ai-stats-openrsync.json'), 'r', encoding='utf-8') as f:
        generic_rsync_ai_stats_openrsync_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aih-stats-openrsync.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aih_stats_openrsync_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-delete.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_delete_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-delete-logfile.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_delete_logfile_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivvu-summary-name.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aivvu_summary_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivvuh-logfile-summary-name.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aivvuh_logfile_summary_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivh.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aivh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aiuv-info-skip-first.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aiuv_info_skip_first_json = json.loads(f.read())


    def test_rsync_line_separators(self):
        """
        Test 'rsync' with line-break characters other than LF in a file name
        """
        data = '>f+++++++++ some/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j.txt\n.f....og..x some/dir/b.txt\n'
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual(result[0]['files'][0]['filename'], 'some/a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j.txt')
        self.assertEqual(result[0]['files'][1]['filename'], 'some/dir/b.txt')

    def test_rsync_nodata(self):
        """
        Test 'rsync' with no data
        """
        self.assertEqual(jc.parsers.rsync.parse('', quiet=True), [])

    def test_rsync_centos_7_7_rsync_i(self):
        """
        Test 'rsync -i' on Centos 7.7
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_i, quiet=True), self.centos_7_7_rsync_i_json)

    def test_rsync_logfile_run_without_file_lines(self):
        """
        Test 'rsync' log file with a run that has a summary but no file lines
        """
        data = (
            '2022/01/28 03:53:52 [9190] building file list\n'
            '2022/01/28 03:53:52 [9190] >f+++++++++ a.txt\n'
            '2022/01/28 03:53:52 [9190] sent 1,713 bytes  received 507 bytes  total size 235\n'
            '2022/01/28 03:55:00 [9198] building file list\n'
            '2022/01/28 03:55:00 [9198] sent 120 bytes  received 12 bytes  total size 235\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual([x['filename'] for x in result[0]['files']], ['a.txt'])
        self.assertEqual(result[0]['summary']['process'], 9190)
        self.assertEqual(result[0]['summary']['sent'], 1713)
        self.assertEqual(result[1]['files'], [])
        self.assertEqual(result[1]['summary']['process'], 9198)
        self.assertEqual(result[1]['summary']['sent'], 120)
        self.assertEqual(result[1]['summary']['received'], 12)

    def test_rsync_generic_rsync_i(self):
        """
        Test 'rsync -i'
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_i, quiet=True), self.generic_rsync_i_json)

    def test_rsync_centos_7_7_rsync_ivvv(self):
        """
        Test 'rsync -ivvv' on Centos 7.7
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_ivvv, quiet=True), self.centos_7_7_rsync_ivvv_json)

    def test_rsync_osx_10_14_6_rsync_ivvv(self):
        """
        Test 'rsync -ivvv' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.rsync.parse(self.osx_10_14_6_rsync_ivvv, quiet=True), self.osx_10_14_6_rsync_ivvv_json)

    def test_rsync_osx_10_14_6_rsync_ivvv_nochange(self):
        """
        Test 'rsync -ivvv' on OSX 10.14.6 with no file changes
        """
        self.assertEqual(jc.parsers.rsync.parse(self.osx_10_14_6_rsync_ivvv_nochange, quiet=True), self.osx_10_14_6_rsync_ivvv_nochange_json)

    def test_rsync_centos_7_7_rsync_ivvv_nochange(self):
        """
        Test 'rsync -ivvv' on Centos 7.7 with no file changes
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_ivvv_nochange, quiet=True), self.centos_7_7_rsync_ivvv_nochange_json)

    def test_rsync_centos_7_7_rsync_i_logfile(self):
        """
        Test 'rsync -i --log-file=xxx' on Centos 7.7
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_i_logfile, quiet=True), self.centos_7_7_rsync_i_logfile_json)

    def test_rsync_centos_7_7_rsync_i_v_logfile(self):
        """
        Test 'rsync -iv --log-file=xxx' on Centos 7.7
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_i_v_logfile, quiet=True), self.centos_7_7_rsync_i_v_logfile_json)

    def test_rsync_centos_7_7_rsync_i_vv_logfile(self):
        """
        Test 'rsync -ivv --log-file=xxx' on Centos 7.7
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_i_vv_logfile, quiet=True), self.centos_7_7_rsync_i_vv_logfile_json)

    def test_rsync_centos_7_7_rsync_i_vvv_logfile(self):
        """
        Test 'rsync -ivvv --log-file=xxx' on Centos 7.7
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_i_vvv_logfile, quiet=True), self.centos_7_7_rsync_i_vvv_logfile_json)

    def test_rsync_centos_7_7_rsync_i_vvv_logfile_nochange(self):
        """
        Test 'rsync -ivvv --log-file=xxx' on Centos 7.7 with no file changes
        """
        self.assertEqual(jc.parsers.rsync.parse(self.centos_7_7_rsync_i_vvv_logfile_nochange, quiet=True), self.centos_7_7_rsync_i_vvv_logfile_nochange_json)

    def test_rsync_osx_10_14_6_rsync_i_vvv_logfile_nochange(self):
        """
        Test 'rsync -ivvv --log-file=xxx' on OSX 10.14.6 with no file changes
        """
        self.assertEqual(jc.parsers.rsync.parse(self.osx_10_14_6_rsync_i_vvv_logfile_nochange, quiet=True), self.osx_10_14_6_rsync_i_vvv_logfile_nochange_json)

    def test_rsync_simple_summary(self):
        """
        Test 'rsync avh' output with a simple summary
        """
        data = '''sending incremental file list

sent 8.71M bytes  received 29.88K bytes  10.99K bytes/sec
total size is 221.79G  speedup is 25,388.23
'''
        expected = [{"summary":{"sent":8710000,"received":29880,"bytes_sec":10990.0,"total_size":221790000000,"speedup":25388.23},"files":[]}]
        self.assertEqual(jc.parsers.rsync.parse(data, quiet=True), expected)

    def test_rsync_with_stats(self):
        """
        Test 'rsync -i --stats' or 'rsync -i --info=stats[1-3]'
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_i_stats, quiet=True), self.generic_rsync_i_stats_json)

    def test_rsync_ai_stats_openrsync(self):
        """
        Test 'rsync -ai --stats' with the openrsync of macOS
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_ai_stats_openrsync, quiet=True), self.generic_rsync_ai_stats_openrsync_json)

    def test_rsync_aih_stats_openrsync(self):
        """
        Test 'rsync -aih --stats' with the openrsync of macOS
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_aih_stats_openrsync, quiet=True), self.generic_rsync_aih_stats_openrsync_json)

    def test_rsync_binary_units(self):
        """
        Test the units of 'rsync -hh --stats' 3.5.2 (Mi)
        """
        data = (
            'Total transferred file size: 1.50Mi bytes\nLiteral data: 1.50Mi bytes\nMatched data: 0 bytes\n'
            '\nsent 1.50Mi bytes  received 112 bytes  3.00Mi bytes/sec\ntotal size is 1.50Mi  speedup is 1.00\n'
        )
        expected = {
            'transferred_file_size': 1572864, 'literal_data': 1572864, 'matched_data': 0,
            'sent': 1572864, 'received': 112, 'bytes_sec': 3145728.0, 'total_size': 1572864, 'speedup': 1.0
        }
        self.assertEqual(jc.parsers.rsync.parse(data, quiet=True)[0]['summary'], expected)

    def test_rsync_binary_units_openrsync(self):
        """
        Test the units of 'rsync -hh --stats' with the openrsync of macOS (format from Apple's source code)
        """
        data = (
            'Total transferred file size: 3418 KiB\nUnmatched data: 1.5 MiB\nMatched data: 0 B\nFile list size: 190 B\n'
            '\nsent 98 bytes  received 112 bytes  210 bytes/sec\ntotal size is 98  speedup is 1.00\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)[0]['summary']
        self.assertEqual(result['transferred_file_size'], 3500032)
        self.assertEqual(result['literal_data'], 1572864)
        self.assertEqual(result['matched_data'], 0)
        self.assertEqual(result['file_list_size'], 190)

    def test_rsync_binary_units_log(self):
        """
        Test the summary of 'rsync -vvhh --log-file' 3.5.2
        """
        data = (
            '2026/12/29 02:27:25 [27] >f+++++++++ v\n'
            '2026/12/29 02:27:25 [27] sent 1.50Mi bytes  received 130 bytes  3.00Mi bytes/sec\n'
            '2026/12/29 02:27:25 [27] total size is 1.50Mi  speedup is 1.00\n'
        )
        summary = jc.parsers.rsync.parse(data, quiet=True)[0]['summary']
        self.assertEqual(summary['sent'], 1572864)
        self.assertEqual(summary['bytes_sec'], 3145728.0)
        self.assertEqual(summary['total_size'], 1572864)

    def test_rsync_i_delete(self):
        """
        Test 'rsync -i --delete' with deleted files
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_i_delete, quiet=True), self.generic_rsync_i_delete_json)

    def test_rsync_i_delete_logfile(self):
        """
        Test 'rsync -i --delete --log-file' with deleted files in two runs
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_i_delete_logfile, quiet=True), self.generic_rsync_i_delete_logfile_json)

    def test_rsync_logfile_skipping_message(self):
        """
        Test 'rsync --log-file' with a "*** Skipping" message, which is not a file
        """
        data = (
            '2022/01/28 03:53:52 [9190] *** Skipping any contents from this failed directory ***\n'
            '2022/01/28 03:53:52 [9190] *deleting   old/stale.conf\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual([x['filename'] for x in result[0]['files']], ['old/stale.conf'])
        self.assertEqual(result[0]['files'][0]['metadata'], '*deleting')
        self.assertEqual(result[0]['files'][0]['update_type'], 'message')

    def test_rsync_itemize_flags(self):
        """
        Test symlink, T, u/U/n/b flags, blank flags only as a whole and unpadded *deleting
        """
        data = (
            '>f+++++++ x authorized_keys\n'
            'cL+++++++++ docs/latest -> readme.txt\n'
            '>f.sT...... app.conf\n'
            '.f......u.. atime.txt\n'
            '*deleting old.conf\n'
            '*deleting a payroll.xlsx\n'
        )
        files = jc.parsers.rsync.parse(data, quiet=True)[0]['files']
        self.assertEqual(
            [(x['filename'], x['metadata'], x['file_type'], x['modification_time_different']) for x in files],
            [
                ('x authorized_keys', '>f+++++++', 'file', None),
                ('docs/latest -> readme.txt', 'cL+++++++++', 'symlink', None),
                ('app.conf', '>f.sT......', 'file', True),
                ('atime.txt', '.f......u..', 'file', False),
                ('old.conf', '*deleting', None, None),
                ('a payroll.xlsx', '*deleting', None, None)
            ]
        )

    def test_rsync_stats_type_counts(self):
        """
        Test --stats counts with other file types listed or no list at all
        """
        data = (
            'Number of files: 10 (reg: 5, dir: 3, link: 2)\n'
            'Number of created files: 0\n'
            'Number of deleted files: 1,300 (reg: 1,300)\n'
            'Number of regular files transferred: 1\n'
        )
        summary = jc.parsers.rsync.parse(data, quiet=True)[0]['summary']
        self.assertEqual(summary, {
            'total_files': 10, 'regular_files': 5, 'dir_files': 3,
            'total_created_files': 0, 'created_regular_files': 0, 'created_dir_files': 0,
            'deleted_files': 1300, 'transferred_files': 1
        })

    def test_rsync_two_runs(self):
        """
        Test two concatenated runs keep both summaries
        """
        data = (
            'sent 1 bytes  received 2 bytes  3.00 bytes/sec\n'
            'total size is 5  speedup is 0.50\n'
            'sent 7 bytes  received 8 bytes  9.00 bytes/sec\n'
            'total size is 6  speedup is 0.60\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual([x['summary'] for x in result], [
            {'sent': 1, 'received': 2, 'bytes_sec': 3.0, 'total_size': 5, 'speedup': 0.5},
            {'sent': 7, 'received': 8, 'bytes_sec': 9.0, 'total_size': 6, 'speedup': 0.6}
        ])


    def test_rsync_aivvu_summary_name(self):
        """
        Test 'rsync -aivvu' where a skipped file name looks like a log file summary line
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_aivvu_summary_name, quiet=True), self.generic_rsync_aivvu_summary_name_json)

    def test_rsync_aivvuh_logfile_summary_name(self):
        """
        Test 'rsync -aivvuh --log-file' where a skipped file name looks like a summary line
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_aivvuh_logfile_summary_name, quiet=True), self.generic_rsync_aivvuh_logfile_summary_name_json)

    def test_rsync_aivh(self):
        """
        Test 'rsync -aivh' with human-readable summary numbers
        """
        self.assertEqual(jc.parsers.rsync.parse(self.generic_rsync_aivh, quiet=True), self.generic_rsync_aivh_json)

    def test_rsync_summary_shaped_name_without_summary(self):
        """
        Test a skipped file name that looks like a summary line in a run without a summary
        """
        data = (
            'total size is 9  speedup is 9 is newer\n'
            '>f+++++++++ a.txt\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['summary'], {})
        self.assertEqual([x['filename'] for x in result[0]['files']], ['a.txt'])

        data = (
            '2026/12/20 21:50:41 [63255] sent 0 bytes  received 0 bytes  total size 0 is newer\n'
            '2026/12/20 21:50:41 [63255] >f+++++++++ a.txt\n'
            '2026/12/20 21:50:41 [63255] rsync error: received SIGINT, SIGTERM, or SIGHUP (code 20) at rsync.c(713) [sender=3.4.1]\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['summary'], {})
        self.assertEqual([x['filename'] for x in result[0]['files']], ['a.txt'])

    def test_rsync_logfile_h_summary(self):
        """
        Test 'rsync -v -h --log-file' summary lines with K/M/G units
        """
        data = (
            '2026/12/20 21:48:47 [58308] >f+++++++++ a.txt\n'
            '2026/12/20 21:48:47 [58308] sent 1.50G bytes  received 73 bytes  10.77K bytes/sec\n'
            '2026/12/20 21:48:47 [58308] total size is 5.01K  speedup is 0.93 (DRY RUN)\n'
        )
        result = jc.parsers.rsync.parse(data, quiet=True)
        self.assertEqual(result[0]['summary'], {
            'sent': 1500000000, 'received': 73, 'bytes_sec': 10770.0,
            'total_size': 5010, 'speedup': 0.93
        })

    def test_rsync_aiuv_info_skip_first(self):
        """
        Test 'rsync -aiuv --info=skip' where the first line is a skip message with a log-line-shaped file name
        """
        result = jc.parsers.rsync.parse(self.generic_rsync_aiuv_info_skip_first, quiet=True)
        self.assertEqual(result, self.generic_rsync_aiuv_info_skip_first_json)
        self.assertEqual(len(result), 1)
        self.assertEqual([x['filename'] for x in result[0]['files']][1:], ['2026/10/b.txt', '2026/10/c.txt'])
        self.assertEqual(result[0]['summary'], {'sent': 272, 'received': 107, 'bytes_sec': 758.0, 'total_size': 5, 'speedup': 0.01})

if __name__ == '__main__':
    unittest.main()
