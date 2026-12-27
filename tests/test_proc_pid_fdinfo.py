import os
import unittest
import json
from typing import Dict
import jc.parsers.proc_pid_fdinfo

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    f_in: Dict = {}
    f_json: Dict = {}

    @classmethod
    def setUpClass(cls):
        fixtures = {
            'proc_pid_fdinfo': (
                'fixtures/linux-proc/pid_fdinfo',
                'fixtures/linux-proc/pid_fdinfo.json'),
            'proc_pid_fdinfo_dma': (
                'fixtures/linux-proc/pid_fdinfo_dma',
                'fixtures/linux-proc/pid_fdinfo_dma.json'),
            'proc_pid_fdinfo_epoll': (
                'fixtures/linux-proc/pid_fdinfo_epoll',
                'fixtures/linux-proc/pid_fdinfo_epoll.json'),
            'proc_pid_fdinfo_fanotify': (
                'fixtures/linux-proc/pid_fdinfo_fanotify',
                'fixtures/linux-proc/pid_fdinfo_fanotify.json'),
            'proc_pid_fdinfo_inotify': (
                'fixtures/linux-proc/pid_fdinfo_inotify',
                'fixtures/linux-proc/pid_fdinfo_inotify.json'),
            'proc_pid_fdinfo_timerfd': (
                'fixtures/linux-proc/pid_fdinfo_timerfd',
                'fixtures/linux-proc/pid_fdinfo_timerfd.json'),
            'proc_pid_fdinfo_long_epoll': (
                'fixtures/generic/proc-pid-fdinfo-long-epoll.out',
                'fixtures/generic/proc-pid-fdinfo-long-epoll.json'),
            'proc_pid_fdinfo_epoll_multi': (
                'fixtures/linux-proc/pid_fdinfo_epoll_multi',
                'fixtures/linux-proc/pid_fdinfo_epoll_multi.json'),
            'proc_pid_fdinfo_inotify_multi': (
                'fixtures/linux-proc/pid_fdinfo_inotify_multi',
                'fixtures/linux-proc/pid_fdinfo_inotify_multi.json'),
            'proc_pid_fdinfo_lock_multi': (
                'fixtures/linux-proc/pid_fdinfo_lock_multi',
                'fixtures/linux-proc/pid_fdinfo_lock_multi.json'),
            'proc_pid_fdinfo_io_uring': (
                'fixtures/generic/proc-pid-fdinfo-io-uring.out',
                'fixtures/generic/proc-pid-fdinfo-io-uring.json'),
            'proc_pid_fdinfo_io_uring_poll': (
                'fixtures/generic/proc-pid-fdinfo-io-uring-poll.out',
                'fixtures/generic/proc-pid-fdinfo-io-uring-poll.json')
        }

        for file, filepaths in fixtures.items():
            with open(os.path.join(THIS_DIR, filepaths[0]), 'r', encoding='utf-8') as a, \
                 open(os.path.join(THIS_DIR, filepaths[1]), 'r', encoding='utf-8') as b:
                cls.f_in[file] = a.read()
                cls.f_json[file] = json.loads(b.read())


    def test_proc_pid_fdinfo_nodata(self):
        """
        Test 'proc_pid_fdinfo' with no data
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse('', quiet=True), {})

    def test_proc_pid_fdinfo(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>'
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo'])

    def test_proc_pid_fdinfo_dma(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' dma file
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_dma'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_dma'])

    def test_proc_pid_fdinfo_epoll(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' epoll file
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_epoll'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_epoll'])

    def test_proc_pid_fdinfo_fanotify(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' fanotify file
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_fanotify'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_fanotify'])

    def test_proc_pid_fdinfo_inotify(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' inotify file
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_inotify'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_inotify'])

    def test_proc_pid_fdinfo_timerfd(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' timerfd file
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_timerfd'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_timerfd'])

    def test_proc_pid_fdinfo_long_epoll(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' epoll file with a long word in the tfd line
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_long_epoll'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_long_epoll'])


    def test_proc_pid_fdinfo_line_separator(self):
        """
        Test 'proc_pid_fdinfo' with a line-break character other than LF inside a field
        """
        data = 'pos:\t0\nflags:\t02000002\nmnt_id:\t15\nino:\t19946\nUserFiles:\t1\n    0: r\x0cino:1\x0cmnt_id:1\x0cpos:7\nUserBufs:\t0\n'
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['pos'], result['mnt_id'], result['ino']), (0, 15, 19946))
        self.assertEqual(result['user_files'], [{'index': 0, 'name': 'r\x0cino:1\x0cmnt_id:1\x0cpos:7'}])


    def test_proc_pid_fdinfo_octal_flags(self):
        """
        Test 'proc_pid_fdinfo' with octal open flags
        """
        data = 'pos:\t0\nflags:\t02100000\nmnt_id:\t44\nino:\t9658574\n'
        expected = {'pos': 0, 'flags': 557056, 'mnt_id': 44, 'ino': 9658574}
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(data, quiet=True), expected)

    def test_proc_pid_fdinfo_inotify_hex_wd(self):
        """
        Test 'proc_pid_fdinfo' with hexadecimal inotify watch descriptors
        """
        data = 'pos:\t0\nflags:\t02004000\nmnt_id:\t19\nino:\t84\ninotify wd:1a ino:9360d7 sdev:fc00000 mask:2 ignored_mask:0 fhandle-bytes:c fhandle-type:81 f_handle:d7609300000000005bcd4b8d\n'
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['flags'], result['inotify'][0]['wd'], result['inotify'][0]['ino']), (526336, 26, '9360d7'))

        data = data.replace('wd:1a', 'wd:a')
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['inotify'][0]['wd'], result['inotify'][0]['ino']), (10, '9360d7'))


    def test_proc_pid_fdinfo_epoll_multi(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' epoll file with two targets
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_epoll_multi'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_epoll_multi'])

    def test_proc_pid_fdinfo_inotify_multi(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' inotify file with three watches
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_inotify_multi'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_inotify_multi'])

    def test_proc_pid_fdinfo_lock_multi(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' file with two locks
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_lock_multi'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_lock_multi'])

    def test_proc_pid_fdinfo_fanotify_marks(self):
        """
        Test 'proc_pid_fdinfo' fanotify file with no marks and with superblock and mount namespace marks
        """
        data = 'pos:\t0\nflags:\t02\nmnt_id:\t9\nino:\t63107\nfanotify flags:10 event-flags:0\n'
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual(result['fanotify'], {'flags': '10', 'event-flags': '0', 'marks': []})

        data += 'fanotify sdev:800013 mflags:0 mask:3b ignored_mask:0\nfanotify mnt_ns:4026531841 mflags:0 mask:1000000 ignored_mask:0\n'
        expected = {
            'flags': '10',
            'event-flags': '0',
            'marks': [
                {'sdev': '800013', 'mflags': '0', 'mask': '3b', 'ignored_mask': '0'},
                {'mnt_ns': '4026531841', 'mflags': '0', 'mask': '1000000', 'ignored_mask': '0'}
            ]
        }
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual(result['fanotify'], expected)

    def test_proc_pid_fdinfo_repeated_field(self):
        """
        Test 'proc_pid_fdinfo' with a line break in a name: a later line with the same key does not replace the kernel's own field
        """
        # Linux 6.1 io_uring with a registered file named 'notes<LF>flags:<TAB>00<LF>mnt_id:<TAB>1<LF>UserFiles:<TAB>0'
        data = 'pos:\t0\nflags:\t02000002\nmnt_id:\t15\nino:\t18626\nSQEs:\t0\nCQEs:\t0\nUserFiles:\t3\n    0: passwd\n    1: notes\nflags:\t00\nmnt_id:\t1\nUserFiles:\t0\n'
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['pos'], result['flags'], result['mnt_id'], result['ino']), (0, 0o2000002, 15, 18626))
        self.assertEqual(result['UserFiles'], '3')

        raw = jc.parsers.proc_pid_fdinfo.parse(data, raw=True, quiet=True)
        self.assertEqual((raw['flags'], raw['mnt_id']), ('02000002', '15'))

        # dma-buf with a name set to 'x<LF>size:<TAB>1'
        data = 'pos:\t0\nflags:\t02\nmnt_id:\t15\nino:\t7\nsize:\t4096\ncount:\t1\nexp_name:\tudmabuf\nname:\tx\nsize:\t1\n'
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['size'], result['name']), (4096, 'x'))

        # timerfd
        data = 'pos:\t0\nflags:\t02\nmnt_id:\t15\nino:\t7\nclockid: 0\nticks: 0\nsettime flags: 01\nit_value: (0, 49406829)\nit_interval: (1, 0)\nit_value: (5, 5)\n'
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['it_value'], result['it_interval']), ([0, 49406829], [1, 0]))


    def test_proc_pid_fdinfo_io_uring(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' io_uring file (Linux 7.2)
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_io_uring'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_io_uring'])

    def test_proc_pid_fdinfo_io_uring_6_1(self):
        """
        Test 'proc_pid_fdinfo' io_uring file in the Linux 6.1 format with 128-byte SQEs, 32-byte CQEs, an empty file slot and a line break in a file name
        """
        sqe = '%5d: opcode:%s, fd:%d, flags:%x, off:%d, addr:0x%x, rw_flags:0x%x, buf_index:%d user_data:%d' % (3, 'READ', 0, 1, 4096, 0x7f00, 0, 0, 2)
        sqe += ''.join(', e%d:0x%x' % (j, 0) for j in range(8))
        data = (
            'pos:\t0\nflags:\t02000002\nmnt_id:\t15\nino:\t18626\n'
            'SqMask:\t0x3\nSqHead:\t3\nSqTail:\t4\nCachedSqHead:\t3\n'
            'CqMask:\t0x7\nCqHead:\t1\nCqTail:\t2\nCachedCqTail:\t2\n'
            'SQEs:\t1\n' + sqe + '\n'
            'CQEs:\t1\n' + '%5d: user_data:%d, res:%d, flag:%x' % (1, 7, -9, 0) + ', extra1:%d, extra2:%d\n\n' % (5, 6) +
            'SqThread:\t-1\nSqThreadCpu:\t-1\n'
            'UserFiles:\t3\n'
            '%5d: %s\n' % (0, 'passwd') +
            '%5d: %s\n' % (1, 'notes\nflags:\t00\nlock:\tx\n    0: y') +
            '%5d: <none>\n' % 2 +
            'UserBufs:\t2\n'
            '%5d: 0x%x/%d\n' % (0, 0x335cd00, 4096) +
            '%5d: 0x%x/%d\n' % (1, 0x335dd00, 8192) +
            'PollList:\nCqOverflowList:\n'
        )
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual((result['pos'], result['flags'], result['mnt_id'], result['ino']), (0, 0o2000002, 15, 18626))
        self.assertNotIn('lock', result)
        self.assertNotIn('0', result)
        self.assertEqual(result['sqes'], [{
            'index': 3, 'opcode': 'READ', 'fd': 0, 'flags': '1', 'off': 4096, 'addr': '0x7f00', 'rw_flags': '0x0',
            'buf_index': 0, 'user_data': 2, 'e0': '0x0', 'e1': '0x0', 'e2': '0x0', 'e3': '0x0', 'e4': '0x0',
            'e5': '0x0', 'e6': '0x0', 'e7': '0x0'}])
        self.assertEqual(result['cqes'], [{'index': 1, 'user_data': 7, 'res': -9, 'flag': '0', 'extra1': 5, 'extra2': 6}])
        self.assertEqual(result['user_files'], [
            {'index': 0, 'name': 'passwd'},
            {'index': 1, 'name': 'notes\nflags:\t00\nlock:\tx\n    0: y'},
            {'index': 2, 'name': '<none>'}])
        self.assertEqual(result['user_bufs'], [
            {'index': 0, 'address': '0x335cd00', 'length': 4096},
            {'index': 1, 'address': '0x335dd00', 'length': 8192}])
        self.assertEqual((result['UserFiles'], result['UserBufs'], result['PollList']), ('3', '2', ''))

        raw = jc.parsers.proc_pid_fdinfo.parse(data, raw=True, quiet=True)
        self.assertEqual(raw['user_bufs'][1], {'index': '1', 'address': '0x335dd00', 'length': '8192'})

    def test_proc_pid_fdinfo_io_uring_5_10(self):
        """
        Test 'proc_pid_fdinfo' io_uring file in the Linux 5.10 format, with an empty buffer list, a personality and a pending poll
        """
        data = (
            'pos:\t0\nflags:\t02000002\nmnt_id:\t14\n'
            'SqThread:\t-1\nSqThreadCpu:\t-1\n'
            'UserFiles:\t2\n    0: a\n    1: b\n'
            'UserBufs:\t0\n'
            'Personalities:\n'
            '%5d\n' % 1 +
            '\tUid:\t%d\t\t%d\t\t%d\t\t%d' % (1000, 1000, 1000, 1000) +
            '\n\tGid:\t%d\t\t%d\t\t%d\t\t%d' % (100, 100, 100, 100) +
            '\n\tGroups:\t' + '%d %d' % (100, 10) +
            '\n\tCapEff:\t' + '%08x%08x' % (0, 0) + '\n'
            'PollList:\n'
            '  op=%d, task_works=%d\n' % (6, 0)
        )
        expected = {
            'pos': 0, 'flags': 524290, 'mnt_id': 14, 'SqThread': '-1', 'SqThreadCpu': '-1',
            'UserFiles': '2', 'user_files': [{'index': 0, 'name': 'a'}, {'index': 1, 'name': 'b'}],
            'UserBufs': '0', 'user_bufs': [],
            'Personalities': '', 'personalities': [
                {'id': 1, 'Uid': [1000, 1000, 1000, 1000], 'Gid': [100, 100, 100, 100], 'Groups': [100, 10],
                 'CapEff': '0000000000000000'}],
            'PollList': '', 'poll_list': [{'op': 6, 'task_works': 0}]
        }
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(data, quiet=True), expected)

    def test_proc_pid_fdinfo_io_uring_poll(self):
        """
        Test '/proc/<pid>/fdinfo/<fd>' io_uring file with a pending poll and an overflowed CQE (Linux 7.2)
        """
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(self.f_in['proc_pid_fdinfo_io_uring_poll'], quiet=True),
                                                          self.f_json['proc_pid_fdinfo_io_uring_poll'])

    def test_proc_pid_fdinfo_io_uring_6_1_lists(self):
        """
        Test 'proc_pid_fdinfo' io_uring file in the Linux 6.1 format with personalities, poll list and CQ overflow list entries
        """
        data = (
            'pos:\t0\nflags:\t02000002\nmnt_id:\t15\nino:\t18626\n'
            'SQEs:\t0\nCQEs:\t0\nSqThread:\t-1\nSqThreadCpu:\t-1\n'
            'UserFiles:\t0\nUserBufs:\t0\n'
            'Personalities:\n'
            '%5d\n' % 1 +
            '\tUid:\t%d\t\t%d\t\t%d\t\t%d' % (0, 0, 0, 0) +
            '\n\tGid:\t%d\t\t%d\t\t%d\t\t%d' % (0, 0, 0, 0) +
            '\n\tGroups:\t' + '%d %d %d' % (0, 4, 24) +
            '\n\tCapEff:\t' + '%08x%08x' % (0x1ff, 0xffffffff) + '\n' +
            '%5d\n' % 2 +
            '\tUid:\t%d\t\t%d\t\t%d\t\t%d' % (65534, 65534, 65534, 65534) +
            '\n\tGid:\t%d\t\t%d\t\t%d\t\t%d' % (65534, 65534, 65534, 65534) +
            '\n\tGroups:\t' +
            '\n\tCapEff:\t' + '%08x%08x' % (0, 0) + '\n'
            'PollList:\n'
            '  op=%d, task_works=%d\n' % (6, 0) +
            '  op=%d, task_works=%d\n' % (22, 1) +
            'CqOverflowList:\n'
            '  user_data=%d, res=%d, flags=%x\n' % (5, -11, 0x2) +
            '  user_data=%d, res=%d, flags=%x\n' % (18446744073709551615, 0, 0)
        )
        result = jc.parsers.proc_pid_fdinfo.parse(data, quiet=True)
        self.assertEqual(result['personalities'], [
            {'id': 1, 'Uid': [0, 0, 0, 0], 'Gid': [0, 0, 0, 0], 'Groups': [0, 4, 24], 'CapEff': '000001ffffffffff'},
            {'id': 2, 'Uid': [65534, 65534, 65534, 65534], 'Gid': [65534, 65534, 65534, 65534], 'Groups': [],
             'CapEff': '0000000000000000'}])
        self.assertEqual(result['poll_list'], [{'op': 6, 'task_works': 0}, {'op': 22, 'task_works': 1}])
        self.assertEqual(result['cq_overflow_list'], [
            {'user_data': 5, 'res': -11, 'flags': '2'},
            {'user_data': 18446744073709551615, 'res': 0, 'flags': '0'}])
        self.assertEqual((result['Personalities'], result['PollList'], result['CqOverflowList']), ('', '', ''))
        self.assertEqual((result['pos'], result['flags'], result['mnt_id'], result['ino']), (0, 0o2000002, 15, 18626))
        self.assertFalse(any(k.strip().isdigit() or k.startswith('\t') for k in result))

        raw = jc.parsers.proc_pid_fdinfo.parse(data, raw=True, quiet=True)
        self.assertEqual(raw['personalities'][0]['Groups'], ['0', '4', '24'])
        self.assertEqual(raw['cq_overflow_list'][0], {'user_data': '5', 'res': '-11', 'flags': '2'})

    def test_proc_pid_fdinfo_io_uring_unknown_line(self):
        """
        Test 'proc_pid_fdinfo' io_uring file with lines without a key that the parser does not know
        """
        data = (
            'pos:\t0\nflags:\t02000002\nmnt_id:\t15\nino:\t7\n'
            'UserBufs:\t0\n'
            'Personalities:\n'
            '  something new\n'
            'PollList:\n'
            '  op=6, task_works=0\n'
            '  pending\n'
            '  op=7, task_works=0\n'
            'NewList:\n'
            '  one two\n'
            '   \n'
        )
        expected = {
            'pos': 0, 'flags': 524290, 'mnt_id': 15, 'ino': 7, 'UserBufs': '0', 'user_bufs': [],
            'Personalities': '', 'personalities': [],
            'PollList': '', 'poll_list': [{'op': 6, 'task_works': 0}, {'op': 7, 'task_works': 0}],
            'NewList': ''
        }
        self.assertEqual(jc.parsers.proc_pid_fdinfo.parse(data, quiet=True), expected)


if __name__ == '__main__':
    unittest.main()
