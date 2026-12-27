import os
import json
import unittest
import jc.parsers.jobs
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/jobs.out'), 'r', encoding='utf-8') as f:
        centos_7_7_jobs = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/jobs.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_jobs = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/jobs.json'), 'r', encoding='utf-8') as f:
        centos_7_7_jobs_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/jobs.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_jobs_json = json.loads(f.read())


    def test_jobs_line_separators(self):
        """
        Test 'jobs' with line-break characters other than LF in a command
        """
        data = '[1]   Running                 sleep a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j &\n[2]   Running                 sleep 12 &\n'
        result = jc.parsers.jobs.parse(data, quiet=True)
        self.assertEqual(result[0]['command'], 'sleep a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j &')
        self.assertEqual(result[1]['command'], 'sleep 12 &')

    def test_jobs_nodata(self):
        """
        Test 'jobs' with no data
        """
        self.assertEqual(jc.parsers.jobs.parse('', quiet=True), [])

    def test_jobs_centos_7_7(self):
        """
        Test 'jobs' on Centos 7.7
        """
        self.assertEqual(jc.parsers.jobs.parse(self.centos_7_7_jobs, quiet=True), self.centos_7_7_jobs_json)

    def test_jobs_ubuntu_18_4(self):
        """
        Test 'jobs' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.jobs.parse(self.ubuntu_18_4_jobs, quiet=True), self.ubuntu_18_4_jobs_json)

    def test_jobs_bash_status(self):
        """
        Test bash 'jobs' with a status that has several words
        """
        data = (
            "[1]   Exit 3                  ( exit 3 )\n"
            "[2]   Segmentation fault      sh -c 'kill -SEGV $$'\n"
            "[3]   Segmentation fault      (core dumped) sh -c 'kill -SEGV $$'\n"
            "[4]   CPU time limit exceeded sh -c 'kill -XCPU $$'\n"
            "[5]   File size limit exceeded(core dumped) sh -c 'kill -XFSZ $$'\n"
            "[6]-  Running                 sleep 5 &  (wd: /tmp)\n"
            "[10]+  Stopped                 sleep 6 | cat\n"
        )
        expected = [
            {"job_number":1,"status":"Exit 3","command":"( exit 3 )"},
            {"job_number":2,"status":"Segmentation fault","command":"sh -c 'kill -SEGV $$'"},
            {"job_number":3,"status":"Segmentation fault (core dumped)","command":"sh -c 'kill -SEGV $$'"},
            {"job_number":4,"status":"CPU time limit exceeded","command":"sh -c 'kill -XCPU $$'"},
            {"job_number":5,"status":"File size limit exceeded (core dumped)","command":"sh -c 'kill -XFSZ $$'"},
            {"job_number":6,"history":"previous","status":"Running","command":"sleep 5 &  (wd: /tmp)"},
            {"job_number":10,"history":"current","status":"Stopped","command":"sleep 6 | cat"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_bash_l(self):
        """
        Test bash 'jobs -l' with pipelines and a command that has line breaks
        """
        data = (
            "[4]     97 Running                 sleep 6\n"
            "        98                       | cat\n"
            "        99                       | cat &\n"
            "[6]-   100 Stopped (tty input)     cat\n"
            "[8]+   115 Done                    true\n"
            "       117 Stopped (signal)        | sh -c 'kill -STOP $$'\n"
            "[10]    120 Running                 for i in 1 2;\n"
            "do\n"
            "    sleep 3;\n"
            "done &\n"
        )
        expected = [
            {"job_number":4,"pid":97,"status":"Running","command":"sleep 6"},
            {"job_number":4,"pid":98,"status":"Running","command":"| cat"},
            {"job_number":4,"pid":99,"status":"Running","command":"| cat &"},
            {"job_number":6,"pid":100,"history":"previous","status":"Stopped (tty input)","command":"cat"},
            {"job_number":8,"pid":115,"history":"current","status":"Done","command":"true"},
            {"job_number":8,"pid":117,"history":"current","status":"Stopped (signal)","command":"| sh -c 'kill -STOP $$'"},
            {"job_number":10,"pid":120,"status":"Running","command":"for i in 1 2;\ndo\n    sleep 3;\ndone &"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_zsh(self):
        """
        Test zsh 'jobs', which separates the history marker from the job number
        """
        data = (
            "[1]    running    sleep 5\n"
            "[2]  - suspended (tty input)  cat\n"
            "[8]  + done                true | \n"
            "       suspended (signal)  sh -c 'kill -STOP $$'\n"
            "[9]    exit 200   ( exit 200; ) | \n"
            "       running    sleep 5\n"
        )
        expected = [
            {"job_number":1,"status":"running","command":"sleep 5"},
            {"job_number":2,"history":"previous","status":"suspended (tty input)","command":"cat"},
            {"job_number":8,"history":"current","status":"done","command":"true |"},
            {"job_number":8,"history":"current","status":"suspended (signal)","command":"sh -c 'kill -STOP $$'"},
            {"job_number":9,"status":"exit 200","command":"( exit 200; ) |"},
            {"job_number":9,"status":"running","command":"sleep 5"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_zsh_l(self):
        """
        Test zsh 'jobs -l'
        """
        data = (
            "[2]    116 running    sleep 6 | \n"
            "       117 running    cat | \n"
            "       118 running    cat\n"
            "[3]  - 119 suspended (tty input)  cat\n"
            "[4]  + 120 running    sleep 7\n"
        )
        expected = [
            {"job_number":2,"pid":116,"status":"running","command":"sleep 6 |"},
            {"job_number":2,"pid":117,"status":"running","command":"cat |"},
            {"job_number":2,"pid":118,"status":"running","command":"cat"},
            {"job_number":3,"pid":119,"history":"previous","status":"suspended (tty input)","command":"cat"},
            {"job_number":4,"pid":120,"history":"current","status":"running","command":"sleep 7"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_ksh(self):
        """
        Test ksh93 'jobs' and 'jobs -l'
        """
        data = (
            "[6] + Stopped (SIGSTOP)        sh -c 'kill -STOP $$; exit 0' &\n"
            "[5] -  Running                 (exit 200) | sleep 5 &\n"
            "[4] + 137\tStopped (SIGSTOP)        sh -c 'kill -STOP $$; exit 0' &\n"
            "[3]   138\t Running                 sleep 7 &\n"
        )
        expected = [
            {"job_number":6,"history":"current","status":"Stopped (SIGSTOP)","command":"sh -c 'kill -STOP $$; exit 0' &"},
            {"job_number":5,"history":"previous","status":"Running","command":"(exit 200) | sleep 5 &"},
            {"job_number":4,"pid":137,"history":"current","status":"Stopped (SIGSTOP)","command":"sh -c 'kill -STOP $$; exit 0' &"},
            {"job_number":3,"pid":138,"status":"Running","command":"sleep 7 &"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_dash_l(self):
        """
        Test dash 'jobs -l'
        """
        data = (
            "[4] - 158 Stopped (tty input)    cat\n"
            "[2]   155 Running                sleep 6 |\n"
            "      156                        cat |\n"
            "      157                        cat\n"
        )
        expected = [
            {"job_number":4,"pid":158,"history":"previous","status":"Stopped (tty input)","command":"cat"},
            {"job_number":2,"pid":155,"status":"Running","command":"sleep 6 |"},
            {"job_number":2,"pid":156,"status":"Running","command":"cat |"},
            {"job_number":2,"pid":157,"status":"Running","command":"cat"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_status_longer_than_padding(self):
        """
        Test dash and ksh93 'jobs' with one space between the status and the command
        """
        data = (
            '[7]   Segmentation fault (core dumped) sh -c "kill -SEGV \\$\\$"\n'
            '[6] + Trace/breakpoint trap (core dumped) sh -c "kill -TRAP  $$"\n'
            '[5] + Aborted (core dumped)      sh -c "kill -ABRT $$"\n'
            '[4] + Quit (core dumped) sh -c "kill -QUIT $$"\n'
            '[9]   Exceeded CPU time limit(coredump) <command unknown>\n'
            '[8]   Memory fault(coredump)   sleep 5 &\n'
            '[3]   Abort(coredump)          sleep 6 &\n'
            '[2]   Exceeded file size limit sleep 7 &\n'
        )
        expected = [
            {"job_number":7,"status":"Segmentation fault (core dumped)","command":'sh -c "kill -SEGV \\$\\$"'},
            {"job_number":6,"history":"current","status":"Trace/breakpoint trap (core dumped)","command":'sh -c "kill -TRAP  $$"'},
            {"job_number":5,"history":"current","status":"Aborted (core dumped)","command":'sh -c "kill -ABRT $$"'},
            {"job_number":4,"history":"current","status":"Quit (core dumped)","command":'sh -c "kill -QUIT $$"'},
            {"job_number":9,"status":"Exceeded CPU time limit (coredump)","command":"<command unknown>"},
            {"job_number":8,"status":"Memory fault (coredump)","command":"sleep 5 &"},
            {"job_number":3,"status":"Abort (coredump)","command":"sleep 6 &"},
            {"job_number":2,"status":"Exceeded file size limit","command":"sleep 7 &"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_status_fills_padding(self):
        """
        Test bash 'jobs' with no space between the status and the command
        """
        data = (
            '[1]-  Floating point exceptiondie FPE\n'
            '[2]+  File size limit exceededdie XFSZ\n'
        )
        expected = [
            {"job_number":1,"history":"previous","status":"Floating point exception","command":"die FPE"},
            {"job_number":2,"history":"current","status":"File size limit exceeded","command":"die XFSZ"}
        ]
        self.assertEqual(jc.parsers.jobs.parse(data, quiet=True), expected)

    def test_jobs_not_jobs_data(self):
        """
        Test 'jobs' with data that is not 'jobs' output
        """
        with self.assertRaises(ParseError):
            jc.parsers.jobs.parse('sleep 11\n', quiet=True)


if __name__ == '__main__':
    unittest.main()
