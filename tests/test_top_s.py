import os
import io
import contextlib
import json
import unittest
from unittest import mock
import jc.parsers.top_s
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# To create streaming output use:
# $ cat top.out | jc --top-s | jq -cs > top-streaming.json


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/top-b-n3.out'), 'r', encoding='utf-8') as f:
        centos_7_7_top_b_n3 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/top-b-n1-gib.out'), 'r', encoding='utf-8') as f:
        centos_7_7_top_b_n1_gib = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/top-b-n1-gib-allfields-w.out'), 'r', encoding='utf-8') as f:
        centos_7_7_top_b_n1_gib_allfields_w = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/top-b-n1.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_top_b_n1 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/top-b-allfields.out'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_top_b_allfields = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/top-b-n3-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_top_b_n3_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/top-b-n1-gib-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_top_b_n1_gib_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/top-b-n1-gib-allfields-w-streaming.json'), 'r', encoding='utf-8') as f:
        centos_7_7_top_b_n1_gib_allfields_w_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/top-b-n1-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_top_b_n1_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-20.10/top-b-allfields-streaming.json'), 'r', encoding='utf-8') as f:
        ubuntu_20_10_top_b_allfields_streaming_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-bad-state.out'), 'r', encoding='utf-8') as f:
        generic_top_b_bad_state = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-bad-state-streaming.json'), 'r', encoding='utf-8') as f:
        generic_top_b_bad_state_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-procps4-columns.out'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_procps4_columns = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-procps4-columns-streaming.json'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_procps4_columns_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n2-command-first.out'), 'r', encoding='utf-8') as f:
        generic_top_b_n2_command_first = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-procps4-d-sleep.out'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_procps4_d_sleep = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-procps4-d-sleep-streaming.json'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_procps4_d_sleep_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-procps4-memory-order.out'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_procps4_memory_order = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-procps4-memory-order-streaming.json'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_procps4_memory_order_streaming_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-H-procps4-threads.out'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_h_procps4_threads = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/top-b-n1-H-procps4-threads-streaming.json'), 'r', encoding='utf-8') as f:
        generic_top_b_n1_h_procps4_threads_streaming_json = json.loads(f.read())

    def test_top_s_nodata(self):
        """
        Test 'top' with no data
        """
        self.assertEqual(list(jc.parsers.top_s.parse([], quiet=True)), [])

    def test_top_s_unparsable(self):
        data = 'unparsable data'
        g = jc.parsers.top_s.parse(data.splitlines(), quiet=True)
        with self.assertRaises(ParseError):
            list(g)

    def test_top_s_b_n3_centos_7_7(self):
        """
        Test 'top -b -n3' on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.centos_7_7_top_b_n3.splitlines(), quiet=True)), self.centos_7_7_top_b_n3_streaming_json)

    def test_top_s_b_n1_gib_centos_7_7(self):
        """
        Test 'top -b -n1' with GiB units on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.centos_7_7_top_b_n1_gib.splitlines(), quiet=True)), self.centos_7_7_top_b_n1_gib_streaming_json)

    def test_top_s_b_n1_gib_allfields_w_centos_7_7(self):
        """
        Test 'top -b -n1 -w' with GiB units, all fields selected and wide output on Centos 7.7
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.centos_7_7_top_b_n1_gib_allfields_w.splitlines(), quiet=True)), self.centos_7_7_top_b_n1_gib_allfields_w_streaming_json)

    def test_top_s_b_n1_ubuntu_20_10(self):
        """
        Test 'top -b -n1' with MiB units on Ubuntu 20.10
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.ubuntu_20_10_top_b_n1.splitlines(), quiet=True)), self.ubuntu_20_10_top_b_n1_streaming_json)

    def test_top_s_b_allfields_ubuntu_20_10(self):
        """
        Test 'top -b -n1' with MiB units and all fields on Ubuntu 20.10
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.ubuntu_20_10_top_b_allfields.splitlines(), quiet=True)), self.ubuntu_20_10_top_b_allfields_streaming_json)

    def test_top_s_bad_record_ignore_exceptions(self):
        """
        Test 'top -b' where the first sample has an unknown process state: one
        error record is emitted and the following samples parse normally
        """
        result = list(jc.parsers.top_s.parse(self.generic_top_b_bad_state.splitlines(), quiet=True, ignore_exceptions=True))
        self.assertEqual(result, self.generic_top_b_bad_state_streaming_json)
        self.assertEqual([r['_jc_meta']['success'] for r in result], [False, True, True])

    def test_top_s_bad_last_record_ignore_exceptions(self):
        """
        Test 'top -b' where the final sample is bad: the error is yielded and not raised
        """
        last_bad = self.centos_7_7_top_b_n3.splitlines()
        idx = max(i for i, l in enumerate(last_bad) if l.startswith('     1 '))
        last_bad[idx] = last_bad[idx].replace(' S ', ' X ', 1)
        result = list(jc.parsers.top_s.parse(last_bad, quiet=True, ignore_exceptions=True))
        self.assertEqual([r['_jc_meta']['success'] for r in result], [True, True, False])

    def test_top_s_bad_record_raises(self):
        """
        Test 'top -b' with a bad record still raises when ignore_exceptions is not set
        """
        with self.assertRaises(KeyError):
            list(jc.parsers.top_s.parse(self.generic_top_b_bad_state.splitlines(), quiet=True))


    def test_top_s_glued_summary_fields(self):
        """
        Test 'top -b' summary lines where a full-width number touches its label
        """
        data = ('top - 11:10:47 up  1:08,  2 users,  load average: 0.00, 0.01, 0.05\n'
                'Tasks:12345 total,1000 running,11345 sleeping,   0 stopped,   0 zombie\n'
                '%Cpu(s):100.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st\n'
                'KiB Mem :1234567890 total,1234567891 free,1234567892 used,1234567893 buff/cache\n'
                'KiB Swap:1234567894 total,1234567895 free,1234567896 used.1234567897 avail Mem \n')
        result = list(jc.parsers.top_s.parse(data.splitlines(True), raw=True, quiet=True))
        r = result[0]
        self.assertEqual((r['tasks_total'], r['tasks_running'], r['tasks_sleeping'], r['tasks_stopped'], r['tasks_zombie']),
                         ('12345', '1000', '11345', '0', '0'))
        self.assertEqual((r['cpu_user'], r['cpu_sys'], r['cpu_nice'], r['cpu_idle'], r['cpu_wait'], r['cpu_hardware'], r['cpu_software'], r['cpu_steal']),
                         ('100.0', '0.0', '0.0', '100.0', '0.0', '0.0', '0.0', '0.0'))
        self.assertEqual((r['mem_total'], r['mem_free'], r['mem_used'], r['mem_buff_cache']),
                         ('1234567890', '1234567891', '1234567892', '1234567893'))
        self.assertEqual((r['swap_total'], r['swap_free'], r['swap_used'], r['mem_available']),
                         ('1234567894', '1234567895', '1234567896', '1234567897'))


    def test_top_s_no_process_table(self):
        """
        Test 'top -b -n1' output cut before the process table, e.g.
        `top -b -n1 | head -5 | jc --top-s`. _process() used to index
        proc_data['processes'] unconditionally and raise KeyError.
        """
        summary_only = (
            'top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'Tasks: 123 total,   1 running, 122 sleeping,   0 stopped,   0 zombie\n'
        )
        result = list(jc.parsers.top_s.parse(summary_only.splitlines(True), quiet=True))
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['tasks_total'], 123)
        self.assertNotIn('processes', result[0])

    def test_top_s_truncated_number_is_null(self):
        """
        Test 'top_s' with a number cut short by top (ends with '+')
        """
        data = (
            'top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'Tasks:   2 total,   1 running,   1 sleeping,   0 stopped,   0 zombie\n'
            '%Cpu(s):  0.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st\n'
            'MiB Mem :   1000.0 total,    500.0 free,    300.0 used,    200.0 buff/cache\n'
            'MiB Swap:      0.0 total,      0.0 free,      0.0 used.    600.0 avail Mem\n\n'
            '    PID   UID  %CPU COMMAND\n'
            '    246 1001+   0.0 tar -xzf -\n'
            '    247  1002  0.0+ ssh -d -\n')
        procs = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))[0]['processes']
        self.assertEqual((procs[0]['uid'], procs[0]['percent_cpu']), (None, 0.0))
        self.assertEqual((procs[1]['uid'], procs[1]['percent_cpu']), (1002, None))

    def test_top_s_command_keeps_trailing_dash(self):
        """
        Test 'top_s' with commands that end in ' -'
        """
        data = (
            'top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'Tasks:   2 total,   1 running,   1 sleeping,   0 stopped,   0 zombie\n'
            '%Cpu(s):  0.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st\n'
            'MiB Mem :   1000.0 total,    500.0 free,    300.0 used,    200.0 buff/cache\n'
            'MiB Swap:      0.0 total,      0.0 free,      0.0 used.    600.0 avail Mem\n\n'
            '    PID COMMAND\n'
            '    246 tar -xzf -\n'
            '    247 ssh -d -\n')
        procs = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))[0]['processes']
        self.assertEqual([p['command'] for p in procs], ['tar -xzf -', 'ssh -d -'])

    def test_top_s_hanging_dash_before_empty_namespace(self):
        """
        Test 'top_s' still removes the placeholder dash before an empty namespace column
        """
        data = (
            'top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'Tasks:   2 total,   1 running,   1 sleeping,   0 stopped,   0 zombie\n'
            '%Cpu(s):  0.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st\n'
            'MiB Mem :   1000.0 total,    500.0 free,    300.0 used,    200.0 buff/cache\n'
            'MiB Swap:      0.0 total,      0.0 free,      0.0 used.    600.0 avail Mem\n\n'
            '    PID COMMAND               nsIPC\n'
            '    246 sshd -                    -\n'
            '    247 tar -xzf -       4026531839\n')
        procs = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))[0]['processes']
        self.assertEqual([p['command'] for p in procs], ['sshd', 'tar -xzf -'])
        self.assertEqual([p['ipc_namespace_inode'] for p in procs], [None, 4026531839])

    def test_top_s_environ_plus_item_kept(self):
        """
        Test 'top_s' keeps items inside the environment list that end in '+'
        """
        data = (
            'top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
            'Tasks:   2 total,   1 running,   1 sleeping,   0 stopped,   0 zombie\n'
            '%Cpu(s):  0.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st\n'
            'MiB Mem :   1000.0 total,    500.0 free,    300.0 used,    200.0 buff/cache\n'
            'MiB Swap:      0.0 total,      0.0 free,      0.0 used.    600.0 avail Mem\n\n'
            '    PID ENVIRON\n'
            '    246 A=1 LD_LIBRARY_PATH=/tmp/lib+ B=2\n'
            '    247 A=1 B=2 HOSTNAME=loc+\n')
        procs = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))[0]['processes']
        self.assertEqual(procs[0]['environment_variables'], ['A=1', 'LD_LIBRARY_PATH=/tmp/lib+', 'B=2'])
        self.assertEqual(procs[1]['environment_variables'], ['A=1', 'B=2'])

    def test_top_s_summary_like_command_names(self):
        """
        Test 'top -b -n 2' with COMMAND as the first column and processes
        named like the summary lines ('top - ', 'Tasks:', '%Cpu(s):',
        'MiB Mem :', 'MiB Swap:'). They are rows of the process table and do
        not start a new sample or change the summary.
        """
        result = list(jc.parsers.top_s.parse(self.generic_top_b_n2_command_first.splitlines(True), quiet=True, ignore_exceptions=True))
        self.assertEqual([sample['_jc_meta']['success'] for sample in result], [True, True])
        self.assertEqual([sample['time'] for sample in result], ['19:12:44', '19:12:45'])
        for sample in result:
            self.assertEqual([p['pid'] for p in sample['processes']], [298, 299, 300, 301, 302, 303, 304])
            self.assertEqual((sample['tasks_total'], sample['cpu_user'], sample['mem_total'], sample['swap_total']),
                             (7, 50.0, 7939.2, 0.0))

    def test_top_s_leading_blank_line(self):
        """
        Test 'top -b -n 1' output that starts with a blank line
        """
        self.assertEqual(list(jc.parsers.top_s.parse(('\n' + self.ubuntu_20_10_top_b_n1).splitlines(), quiet=True)), self.ubuntu_20_10_top_b_n1_streaming_json)

    def test_top_s_n1_outputs_joined(self):
        """
        Test the output of two 'top -b -n 1' runs with no blank line between them
        """
        result = list(jc.parsers.top_s.parse((self.ubuntu_20_10_top_b_n1 + self.ubuntu_20_10_top_b_n1).splitlines(True), quiet=True))
        self.assertEqual(result, self.ubuntu_20_10_top_b_n1_streaming_json + self.ubuntu_20_10_top_b_n1_streaming_json)

    def test_top_s_summary_line_in_command_line(self):
        """
        Test 'top -b -c -w' with COMMAND as the first column and a command
        line that is a complete first summary line. The row has more columns
        after it, so it does not start a new sample.
        """
        data = ('top - 19:13:09 up 1 min,  0 user,  load average: 0.24, 0.07, 0.02\n'
                'Tasks:   3 total,   0 running,   3 sleeping,   0 stopped,   0 zombie\n'
                '\n'
                'COMMAND                                                                      PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+\n'
                'sleep 30                                                                     431 1002      20   0    2868    872    784 S   0.0   0.0   0:00.00\n'
                'top - 11:11:11 up 1 min,  1 user,  load average: 0.00, 0.00, 0.00 30         432 1002      20   0    2868    884    792 S   0.0   0.0   0:00.00\n'
                'sleep 31                                                                     433 1001      20   0    2868    892    800 S   0.0   0.0   0:00.00\n')
        result = list(jc.parsers.top_s.parse(data.splitlines(True), quiet=True))
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['time'], '19:13:09')
        self.assertEqual([p['pid'] for p in result[0]['processes']], [431, 432, 433])

    def test_top_s_joined_samples_uptime_formats(self):
        """
        Test joined 'top -b -n 1' outputs whose first summary lines show days and an unknown user count
        """
        data = ('top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
                '\n'
                '    PID COMMAND\n'
                '      1 systemd\n'
                'top - 10:00:03 up 400 days, 10 min, ? users,  load average: 1.00, 0.50, 0.25\n'
                '\n'
                '    PID COMMAND\n'
                '      2 kthreadd\n')
        result = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))
        self.assertEqual([s['time'] for s in result], ['10:00:00', '10:00:03'])
        self.assertEqual([[p['pid'] for p in s['processes']] for s in result], [[1], [2]])

    def test_top_s_unsuffixed_mem_is_kib(self):
        """
        Test 'top' process memory values: no unit suffix means KiB
        """
        data = ('top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
                '\n'
                '    PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND\n'
                '    180 root      20   0 1140264   1.1g   5312 S   0.0  14.0   0:00.29 python3\n')
        proc = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))[0]['processes'][0]
        self.assertEqual((proc['virtual_mem'], proc['virtual_mem_unit'], proc['virtual_mem_bytes']), (1140264.0, 'k', 1167630336))
        self.assertEqual((proc['resident_mem'], proc['resident_mem_unit'], proc['resident_mem_bytes']), (1.1, 'g', 1181116006))
        self.assertEqual((proc['shared_mem'], proc['shared_mem_unit'], proc['shared_mem_bytes']), (5312.0, 'k', 5439488))

    def test_top_s_scaled_int_columns(self):
        """
        Test 'top' integer columns that top shows with a scale suffix: RS* columns are KiB, fault columns are counts
        """
        data = ('top - 10:00:00 up 1 day,  2:03,  1 user,  load average: 0.00, 0.01, 0.05\n'
                '\n'
                '    PID COMMAND      RSan   RSfd   RSlk   RSsh nMaj nMin  vMj  vMn\n'
                '    183 python3      1.2g 992.6m      0   9164 1.5m 489k    0   12\n')
        proc = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))[0]['processes'][0]
        self.assertEqual(
            (proc['resident_anon_mem'], proc['resident_file_backed_mem'], proc['resident_locked_mem'], proc['resident_shared_mem']),
            (1258291, 1016422, 0, 9164))
        self.assertEqual(
            (proc['major_page_fault_count'], proc['minor_page_fault_count'],
             proc['major_page_fault_count_delta'], proc['minor_page_fault_count_delta']),
            (1572864, 500736, 0, 12))

    def test_top_s_d_sleep(self):
        """
        Test 'top -b -n1' (procps-ng 4.0.6), which counts uninterruptible sleep on its own
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.generic_top_b_n1_procps4_d_sleep.splitlines(), quiet=True)), self.generic_top_b_n1_procps4_d_sleep_streaming_json)

    def test_top_s_memory_order(self):
        """
        Test 'top -b -n 1' (procps-ng 4.0.8), which shows the memory values in another order
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.generic_top_b_n1_procps4_memory_order.splitlines(), quiet=True)), self.generic_top_b_n1_procps4_memory_order_streaming_json)

    def test_top_s_threads(self):
        """
        Test 'top -b -n1 -H' (procps-ng 4.0.6), which counts threads instead of tasks
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.generic_top_b_n1_h_procps4_threads.splitlines(), quiet=True)), self.generic_top_b_n1_h_procps4_threads_streaming_json)

    def test_top_s_busybox(self):
        """
        Test 'top -b -n1' from BusyBox, which is not supported. Should raise ParseError
        """
        data = (
            'Mem: 7871464K used, 159712K free, 563548K shrd, 20K buff, 4062304K cached\n'
            'CPU:  29% usr   8% sys   0% nic   7% idle  53% io   0% irq   1% sirq\n'
            'Load average: 0.96 0.35 0.26 3/747 674\n'
            '  PID  PPID USER     STAT   RSS %RSS CPU %CPU COMMAND\n'
            '    1     0 root     S     1072   0%   7   0% sh\n'
        )
        with self.assertRaises(ParseError):
            list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))

    def test_top_s_procps4_columns(self):
        """
        Test 'top -b -n 1' (procps-ng 4) with the RSS, PSS, USS, ioR, ioW and ELAPSED columns
        """
        self.assertEqual(list(jc.parsers.top_s.parse(self.generic_top_b_n1_procps4_columns.splitlines(), quiet=True)), self.generic_top_b_n1_procps4_columns_streaming_json)

    def test_top_s_unknown_column(self):
        """
        Test 'top' with a column jc doesn't know: the header is the key and one warning is printed for all samples
        """
        sample = ('top - 10:00:00 up 2 min,  1 user,  load average: 0.00, 0.01, 0.05\n'
                  '\n'
                  '    PID COMMAND      RSS ELAPSED\n'
                  '      1 systemd    21356 11d+10h\n'
                  '      2 kthreadd       - 11d+10h\n')
        data = sample + '\n' + sample
        stderr = io.StringIO()
        with mock.patch('sys.platform', 'linux'), contextlib.redirect_stderr(stderr):
            result = list(jc.parsers.top_s.parse(data.splitlines(), quiet=False))
        self.assertEqual(len(result), 2)
        for s in result:
            self.assertEqual([(p['pid'], p['RSS'], p['ELAPSED']) for p in s['processes']], [(1, '21356', '11d+10h'), (2, None, '11d+10h')])
        self.assertEqual(stderr.getvalue().count('Unknown field detected'), 2)
        self.assertIn('Unknown field detected at item[0]["processes"]: RSS', stderr.getvalue())

        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(stderr.getvalue(), '')

    def test_top_s_uptime_fields(self):
        """
        Test 'top' uptime: the text as top prints it, plus days, hours, minutes and total seconds
        """
        data = ''
        for uptime in ('2 min', '1:18', '1 day, 23 min', '11 days, 10:43'):
            data += 'top - 10:00:00 up ' + uptime + ',  1 user,  load average: 0.00, 0.01, 0.05\n\n'
        result = list(jc.parsers.top_s.parse(data.splitlines(), quiet=True))
        self.assertEqual(
            [(s['uptime'], s['uptime_days'], s['uptime_hours'], s['uptime_minutes'], s['uptime_total_seconds']) for s in result],
            [('2 min', 0, 0, 2, 120), ('1:18', 0, 1, 18, 4680), ('1 day, 23 min', 1, 0, 23, 87780), ('11 days, 10:43', 11, 10, 43, 988980)])
        self.assertEqual(list(result[0])[:7], ['time', 'uptime', 'uptime_days', 'uptime_hours', 'uptime_minutes', 'uptime_total_seconds', 'users'])

        raw_result = list(jc.parsers.top_s.parse(data.splitlines(), raw=True, quiet=True))
        self.assertEqual([s['uptime'] for s in raw_result], ['2 min', '1:18', '1 day, 23 min', '11 days, 10:43'])
        self.assertNotIn('uptime_days', raw_result[0])


if __name__ == '__main__':
    unittest.main()
