import os
import json
import unittest
import jc.parsers.rsync_s

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


# To create streaming output use:
# $ cat rsync.out | jc --rsync-s | jello -c > rsync-streaming.json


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
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-ivvv-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_ivvv_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_ivvv_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-ivvv-nochange-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_ivvv_nochange_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-nochange-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_ivvv_nochange_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-logfile-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_logfile_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-v-logfile-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_v_logfile_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vv-logfile-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vv_logfile_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vvv-logfile-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vvv_logfile_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/rsync-i-vvv-logfile-nochange-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_rsync_i_vvv_logfile_nochange_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/rsync-i-vvv-logfile-nochange-streaming.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_rsync_i_vvv_logfile_nochange_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-stats-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_stats_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-ai-stats-openrsync-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_ai_stats_openrsync_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aih-stats-openrsync-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aih_stats_openrsync_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-delete-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_delete_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-i-delete-logfile-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_i_delete_logfile_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivvu-summary-name-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aivvu_summary_name_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivvuh-logfile-summary-name-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aivvuh_logfile_summary_name_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aivh-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aivh_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/rsync-aiuv-info-skip-first-streaming.json'), 'r', encoding='utf-8') as f:
        generic_rsync_aiuv_info_skip_first_streaming_json = json.loads(f.read())


    def test_rsync_s_nodata(self):
        """
        Test 'rsync' with no data
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse([], quiet=True)), [])

    def test_rsync_s_i_centos_7_7(self):
        """
        Test 'rsync -i' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_i.splitlines(), quiet=True)), self.centos_7_7_rsync_i_streaming_json)

    def test_rsync_s_logfile_run_without_file_lines(self):
        """
        Test 'rsync_s' log file with a run that has a summary but no file lines
        """
        data = [
            '2022/01/28 03:53:52 [9190] building file list',
            '2022/01/28 03:53:52 [9190] >f+++++++++ a.txt',
            '2022/01/28 03:53:52 [9190] sent 1,713 bytes  received 507 bytes  total size 235',
            '2022/01/28 03:55:00 [9198] building file list',
            '2022/01/28 03:55:00 [9198] sent 120 bytes  received 12 bytes  total size 235'
        ]
        result = list(jc.parsers.rsync_s.parse(data, quiet=True))
        self.assertEqual([(x['type'], x['process']) for x in result],
                         [('file', 9190), ('summary', 9190), ('summary', 9198)])
        self.assertEqual(result[0]['filename'], 'a.txt')
        self.assertEqual(result[1]['sent'], 1713)
        self.assertEqual(result[2]['sent'], 120)
        self.assertEqual(result[2]['received'], 12)

    def test_rsync_s_i_generic(self):
        """
        Test 'rsync -i'
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_i.splitlines(), quiet=True)), self.generic_rsync_i_streaming_json)

    def test_rsync_s_ivvv_centos_7_7(self):
        """
        Test 'rsync -ivvv' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_ivvv.splitlines(), quiet=True)), self.centos_7_7_rsync_ivvv_streaming_json)

    def test_rsync_s_ivvv_osx_10_14_6(self):
        """
        Test 'rsync -ivvv' on OSX 10.14.6
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.osx_10_14_6_rsync_ivvv.splitlines(), quiet=True)), self.osx_10_14_6_rsync_ivvv_streaming_json)

    def test_rsync_s_ivvv_nochange_centos_7_7(self):
        """
        Test 'rsync -ivvv' on Centos 7.7 with no file changes
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_ivvv_nochange.splitlines(), quiet=True)), self.centos_7_7_rsync_ivvv_nochange_streaming_json)

    def test_rsync_s_ivvv_nochange_osx_10_14_6(self):
        """
        Test 'rsync -ivvv' on OSX 10.14.6 with no file changes
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.osx_10_14_6_rsync_ivvv_nochange.splitlines(), quiet=True)), self.osx_10_14_6_rsync_ivvv_nochange_streaming_json)

    def test_rsync_s_i_logfile_centos_7_7(self):
        """
        Test 'rsync -i --logfile=xxx' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_i_logfile.splitlines(), quiet=True)), self.centos_7_7_rsync_i_logfile_streaming_json)

    def test_rsync_s_i_v_logfile_centos_7_7(self):
        """
        Test 'rsync -iv --logfile=xxx' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_i_v_logfile.splitlines(), quiet=True)), self.centos_7_7_rsync_i_v_logfile_streaming_json)

    def test_rsync_s_i_vv_logfile_centos_7_7(self):
        """
        Test 'rsync -ivv --logfile=xxx' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_i_vv_logfile.splitlines(), quiet=True)), self.centos_7_7_rsync_i_vv_logfile_streaming_json)

    def test_rsync_s_i_vvv_logfile_centos_7_7(self):
        """
        Test 'rsync -ivvv --logfile=xxx' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_i_vvv_logfile.splitlines(), quiet=True)), self.centos_7_7_rsync_i_vvv_logfile_streaming_json)

    def test_rsync_s_i_vvv_logfile_nochange_centos_7_7(self):
        """
        Test 'rsync -ivvv --logfile=xxx' on Centos 7.7 with no file changes
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.centos_7_7_rsync_i_vvv_logfile_nochange.splitlines(), quiet=True)), self.centos_7_7_rsync_i_vvv_logfile_nochange_streaming_json)

    def test_rsync_s_i_vvv_logfile_nochange_osx_10_14_6(self):
        """
        Test 'rsync -ivvv --logfile=xxx' on OSX 10.14.6 with no file changes
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.osx_10_14_6_rsync_i_vvv_logfile_nochange.splitlines(), quiet=True)), self.osx_10_14_6_rsync_i_vvv_logfile_nochange_streaming_json)

    def test_rsync_s_simple_summary(self):
        """
        Test 'rsync avh' output with a simple summary
        """
        data = '''sending incremental file list

sent 8.71M bytes  received 29.88K bytes  10.99K bytes/sec
total size is 221.79G  speedup is 25,388.23
'''
        expected = [{"type":"summary","sent":8710000,"received":29880,"bytes_sec":10990.0,"total_size":221790000000,"speedup":25388.23}]
        self.assertEqual(list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True)), expected)

    def test_rsync_s_i_stats(self):
        """
        Test 'rsync -i --stats' or 'rsync -i --info=stats[1-3]'
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_i_stats.splitlines(), quiet=True)), self.generic_rsync_i_stats_streaming_json)

    def test_rsync_s_ai_stats_openrsync(self):
        """
        Test 'rsync -ai --stats' with the openrsync of macOS
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_ai_stats_openrsync.splitlines(), quiet=True)), self.generic_rsync_ai_stats_openrsync_streaming_json)

    def test_rsync_s_aih_stats_openrsync(self):
        """
        Test 'rsync -aih --stats' with the openrsync of macOS
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_aih_stats_openrsync.splitlines(), quiet=True)), self.generic_rsync_aih_stats_openrsync_streaming_json)

    def test_rsync_s_binary_units(self):
        """
        Test the units of 'rsync -hh --stats' 3.5.2 (Mi)
        """
        data = (
            'Total transferred file size: 1.50Mi bytes\nLiteral data: 1.50Mi bytes\nMatched data: 0 bytes\n'
            '\nsent 1.50Mi bytes  received 112 bytes  3.00Mi bytes/sec\ntotal size is 1.50Mi  speedup is 1.00\n'
        )
        expected = {
            'type': 'summary',
            'transferred_file_size': 1572864, 'literal_data': 1572864, 'matched_data': 0,
            'sent': 1572864, 'received': 112, 'bytes_sec': 3145728.0, 'total_size': 1572864, 'speedup': 1.0
        }
        self.assertEqual(list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))[0], expected)

    def test_rsync_s_binary_units_openrsync(self):
        """
        Test the units of 'rsync -hh --stats' with the openrsync of macOS (format from Apple's source code)
        """
        data = (
            'Total transferred file size: 3418 KiB\nUnmatched data: 1.5 MiB\nMatched data: 0 B\nFile list size: 190 B\n'
            '\nsent 98 bytes  received 112 bytes  210 bytes/sec\ntotal size is 98  speedup is 1.00\n'
        )
        result = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))[0]
        self.assertEqual(result['transferred_file_size'], 3500032)
        self.assertEqual(result['literal_data'], 1572864)
        self.assertEqual(result['matched_data'], 0)
        self.assertEqual(result['file_list_size'], 190)

    def test_rsync_s_binary_units_log(self):
        """
        Test the summary of 'rsync -vvhh --log-file' 3.5.2
        """
        data = (
            '2026/12/29 02:27:25 [27] >f+++++++++ v\n'
            '2026/12/29 02:27:25 [27] sent 1.50Mi bytes  received 130 bytes  3.00Mi bytes/sec\n'
            '2026/12/29 02:27:25 [27] total size is 1.50Mi  speedup is 1.00\n'
        )
        summary = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))[-1]
        self.assertEqual(summary['sent'], 1572864)
        self.assertEqual(summary['bytes_sec'], 3145728.0)
        self.assertEqual(summary['total_size'], 1572864)

    def test_rsync_s_i_delete(self):
        """
        Test 'rsync -i --delete' with deleted files
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_i_delete.splitlines(), quiet=True)), self.generic_rsync_i_delete_streaming_json)

    def test_rsync_s_i_delete_logfile(self):
        """
        Test 'rsync -i --delete --log-file' with deleted files in two runs
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_i_delete_logfile.splitlines(), quiet=True)), self.generic_rsync_i_delete_logfile_streaming_json)

    def test_rsync_s_logfile_skipping_message(self):
        """
        Test 'rsync --log-file' with a "*** Skipping" message, which is not a file
        """
        data = (
            '2022/01/28 03:53:52 [9190] *** Skipping any contents from this failed directory ***\n'
            '2022/01/28 03:53:52 [9190] *deleting   old/stale.conf\n'
        )
        result = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([x['filename'] for x in result], ['old/stale.conf'])
        self.assertEqual(result[0]['metadata'], '*deleting')
        self.assertEqual(result[0]['update_type'], 'message')
        self.assertEqual(result[0]['process'], 9190)


    def test_rsync_s_crlf_lines(self):
        """
        Test rsync with CRLF line endings, split on LF or with line endings kept
        """
        crlf_data = self.centos_7_7_rsync_i.replace('\n', '\r\n')
        self.assertEqual(list(jc.parsers.rsync_s.parse(crlf_data.split('\n'), quiet=True)), self.centos_7_7_rsync_i_streaming_json)
        self.assertEqual(list(jc.parsers.rsync_s.parse(crlf_data.splitlines(keepends=True), quiet=True)), self.centos_7_7_rsync_i_streaming_json)

    def test_rsync_s_logfile_several_runs(self):
        """
        Test rsync log file with several runs, each with its own summary
        """
        data = (
            '2022/01/28 03:53:52 [9190] building file list\n'
            '2022/01/28 03:53:52 [9190] .d..t...... ./\n'
            '2022/01/28 03:53:52 [9190] >f+++++++++ a.txt\n'
            '2022/01/28 03:53:52 [9190] sent 1713 bytes  received 507 bytes  total size 235\n'
            '2022/01/28 03:55:00 [9198] building file list\n'
            '2022/01/28 03:55:00 [9198] >f.st...... a.txt\n'
            '2022/01/28 03:55:00 [9198] sent 999 bytes  received 42 bytes  total size 1000\n'
            '2022/01/28 03:56:00 [9205] building file list\n'
            '2022/01/28 03:56:00 [9205] .d..t...... ./\n'
            '2022/01/28 03:56:00 [9205] sent 10 bytes  received 20 bytes  total size 30\n'
        )
        result = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(
            [(x['type'], x['process'], x.get('filename'), x.get('sent')) for x in result],
            [
                ('file', 9190, './', None),
                ('file', 9190, 'a.txt', None),
                ('summary', 9190, None, 1713),
                ('file', 9198, 'a.txt', None),
                ('summary', 9198, None, 999),
                ('file', 9205, './', None),
                ('summary', 9205, None, 10)
            ]
        )
        self.assertEqual(result[2], {'type': 'summary', 'date': '2022/01/28', 'time': '03:53:52', 'process': 9190, 'sent': 1713, 'received': 507, 'total_size': 235, 'epoch': 1643370832})
        self.assertEqual(result[4]['received'], 42)
        self.assertEqual(result[4]['total_size'], 1000)

    def test_rsync_s_i_v_logfile_summary_type(self):
        """
        Test 'rsync -i -v --log-file' where the summary starts with the 'sent' and 'total size' log lines
        """
        data = [
            '2022/01/28 11:07:21 [10540] >f+++++++++ folder/file9',
            '2022/01/28 11:07:21 [10540] sent 1,708 bytes  received 502 bytes  4,420.00 bytes/sec',
            '2022/01/28 11:07:21 [10540] total size is 235  speedup is 0.11',
            '2022/01/28 11:07:30 [10541] total size is 300  speedup is 0.50'
        ]
        result = list(jc.parsers.rsync_s.parse(data, quiet=True))
        self.assertEqual([r['type'] for r in result], ['file', 'summary', 'summary'])
        self.assertEqual(result[1], {'type': 'summary', 'sent': 1708, 'received': 502, 'bytes_sec': 4420.0, 'total_size': 235, 'speedup': 0.11})
        self.assertEqual(result[2], {'type': 'summary', 'total_size': 300, 'speedup': 0.5})

    def test_rsync_s_itemize_flags(self):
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
        files = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))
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

    def test_rsync_s_stats_type_counts(self):
        """
        Test --stats counts with other file types listed or no list at all
        """
        data = (
            'Number of files: 10 (reg: 5, dir: 3, link: 2)\n'
            'Number of created files: 0\n'
            'Number of deleted files: 1,300 (reg: 1,300)\n'
            'Number of regular files transferred: 1\n'
        )
        summary = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))[0]
        self.assertEqual(summary, {
            'total_files': 10, 'regular_files': 5, 'dir_files': 3,
            'total_created_files': 0, 'created_regular_files': 0, 'created_dir_files': 0,
            'deleted_files': 1300, 'transferred_files': 1
        })

    def test_rsync_s_two_runs(self):
        """
        Test two concatenated runs keep both summaries
        """
        data = (
            'sent 1 bytes  received 2 bytes  3.00 bytes/sec\n'
            'total size is 5  speedup is 0.50\n'
            'sent 7 bytes  received 8 bytes  9.00 bytes/sec\n'
            'total size is 6  speedup is 0.60\n'
        )
        result = list(jc.parsers.rsync_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(result, [
            {'type': 'summary', 'sent': 1, 'received': 2, 'bytes_sec': 3.0, 'total_size': 5, 'speedup': 0.5},
            {'type': 'summary', 'sent': 7, 'received': 8, 'bytes_sec': 9.0, 'total_size': 6, 'speedup': 0.6}
        ])

    def test_rsync_s_bad_summary_does_not_repeat(self):
        """
        Test a summary that can not be converted is reported once and later runs parse normally
        """
        data = [
            '2022/01/28 03:50:00 [9189] sent 1,708 bytes  received 502 bytes  ' + '9' * 400 + 'K bytes/sec',
            '2022/01/28 03:53:52 [9190] >f+++++++++ a.txt',
            '2022/01/28 03:53:52 [9190] sent 1,713 bytes  received 507 bytes  total size 235',
            '2022/01/28 03:55:00 [9198] >f+++++++++ b.txt',
            '2022/01/28 03:55:00 [9198] sent 999 bytes  received 42 bytes  total size 1000',
            '2022/01/28 03:56:00 [9199] >f+++++++++ c.txt',
        ]
        result = list(jc.parsers.rsync_s.parse(data, quiet=True, ignore_exceptions=True))
        self.assertEqual([r['_jc_meta']['success'] for r in result], [False, True, True, True, True, True])
        self.assertEqual([r.get('filename') for r in result[1:]], ['a.txt', None, 'b.txt', None, 'c.txt'])
        self.assertEqual(result[2]['sent'], 1713)
        self.assertEqual(result[4]['sent'], 999)


    def test_rsync_s_aivvu_summary_name(self):
        """
        Test 'rsync -aivvu' where a skipped file name looks like a log file summary line
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_aivvu_summary_name.splitlines(), quiet=True)), self.generic_rsync_aivvu_summary_name_streaming_json)

    def test_rsync_s_aivvuh_logfile_summary_name(self):
        """
        Test 'rsync -aivvuh --log-file' where a skipped file name looks like a summary line
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_aivvuh_logfile_summary_name.splitlines(), quiet=True)), self.generic_rsync_aivvuh_logfile_summary_name_streaming_json)

    def test_rsync_s_aivh(self):
        """
        Test 'rsync -aivh' with human-readable summary numbers
        """
        self.assertEqual(list(jc.parsers.rsync_s.parse(self.generic_rsync_aivh.splitlines(), quiet=True)), self.generic_rsync_aivh_streaming_json)

    def test_rsync_s_summary_shaped_name_without_summary(self):
        """
        Test a skipped file name that looks like a summary line in a run without a summary
        """
        data = [
            'total size is 9  speedup is 9 is newer',
            '>f+++++++++ a.txt'
        ]
        result = list(jc.parsers.rsync_s.parse(data, quiet=True))
        self.assertEqual([x['type'] for x in result], ['file'])
        self.assertEqual(result[0]['filename'], 'a.txt')

        data = [
            '2026/12/20 21:50:41 [63255] sent 0 bytes  received 0 bytes  total size 0 is newer',
            '2026/12/20 21:50:41 [63255] >f+++++++++ a.txt',
            '2026/12/20 21:50:41 [63255] rsync error: received SIGINT, SIGTERM, or SIGHUP (code 20) at rsync.c(713) [sender=3.4.1]'
        ]
        result = list(jc.parsers.rsync_s.parse(data, quiet=True))
        self.assertEqual([x['type'] for x in result], ['file'])
        self.assertEqual(result[0]['process'], 63255)

    def test_rsync_s_aiuv_info_skip_first(self):
        """
        Test 'rsync -aiuv --info=skip' where the first line is a skip message with a log-line-shaped file name
        """
        result = list(jc.parsers.rsync_s.parse(self.generic_rsync_aiuv_info_skip_first.splitlines(), quiet=True))
        self.assertEqual(result, self.generic_rsync_aiuv_info_skip_first_streaming_json)
        self.assertEqual([x.get('filename') for x in result][1:], ['2026/10/b.txt', '2026/10/c.txt', None])
        self.assertEqual(result[-1], {'type': 'summary', 'sent': 272, 'received': 107, 'bytes_sec': 758.0, 'total_size': 5, 'speedup': 0.01})

if __name__ == '__main__':
    unittest.main()
