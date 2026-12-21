import os
import sys
import unittest
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc
from jc.cli import JcCli
import jc.parsers.pmset


THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    def test_pmset_nodata(self):
        """
        Test 'pmset' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_pmset_all_fixtures(self):
        """
        Test 'pmset' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_pmset_raw(self):
        """
        Test 'pmset -g' raw output keeps unsplit strings and omits derived fields
        """
        with open(os.path.join(THIS_DIR, 'fixtures/generic/pmset--g.out'), 'r', encoding='utf-8') as f:
            data = f.read()

        result = jc.parsers.pmset.parse(data, raw=True, quiet=True)
        self.assertEqual(result[0], {'section': 'System-wide power settings'})
        live = result[1]
        self.assertEqual(live['section'], 'Currently in use')
        self.assertEqual(live['standby'], '1')
        self.assertEqual(live['sleep_on_power_button'], '1')
        self.assertEqual(live['hibernatefile'], '/var/vm/sleepimage')
        self.assertEqual(live['sleep'], '1 (sleep prevented by caffeinate, powerd)')
        self.assertEqual(live['displaysleep'], '2 (display sleep prevented by caffeinate)')
        self.assertNotIn('sleep_prevented_by', live)
        self.assertNotIn('displaysleep_prevented_by', live)
        self.assertNotIn('displaysleep_graphics_dim_captured', live)

    def test_pmset_idle_sleep_and_graphics_dim_captured(self):
        """
        Test sleep with no preventers and displaysleep with '(Graphics dim captured)'
        """
        live_data = (
            'Currently in use:\n'
            ' sleep                10\n'
            ' displaysleep         5 (Graphics dim captured)\n'
        )
        live, = jc.parse('pmset', live_data, quiet=True)
        self.assertEqual(live['sleep'], 10)
        self.assertEqual(live['sleep_prevented_by'], [])
        self.assertEqual(live['displaysleep'], 5)
        self.assertEqual(live['displaysleep_prevented_by'], [])
        self.assertIs(live['displaysleep_graphics_dim_captured'], True)

        both_data = (
            'Currently in use:\n'
            ' displaysleep         2 (display sleep prevented by WindowServer, caffeinate) (Graphics dim captured)\n'
        )
        both, = jc.parse('pmset', both_data, quiet=True)
        self.assertEqual(both['displaysleep'], 2)
        self.assertEqual(both['displaysleep_prevented_by'], ['WindowServer', 'caffeinate'])
        self.assertIs(both['displaysleep_graphics_dim_captured'], True)

        custom_dim_data = (
            'AC Power:\n'
            ' displaysleep         10 (Graphics dim captured)\n'
        )
        custom, = jc.parse('pmset', custom_dim_data, quiet=True)
        self.assertEqual(custom['displaysleep'], 10)
        self.assertIsNone(custom['displaysleep_prevented_by'])
        self.assertIs(custom['displaysleep_graphics_dim_captured'], True)

    def test_pmset_preventer_names_and_truncation(self):
        """
        Test process names containing spaces or parentheses and 254-byte buffer truncation
        """
        data = (
            'Currently in use:\n'
            ' sleep                1 (sleep prevented by Google Chrome Helper (Renderer), coreaudiod)\n'
            ' displaysleep         2 (display sleep prevented by Safari Web Content (Media))\n'
        )
        live, = jc.parse('pmset', data, quiet=True)
        self.assertEqual(live['sleep_prevented_by'], ['Google Chrome Helper (Renderer)', 'coreaudiod'])
        self.assertEqual(live['displaysleep_prevented_by'], ['Safari Web Content (Media)'])

        truncated = (
            'Currently in use:\n'
            ' sleep                1 (sleep prevented by caffeinate, caffein\n'
        )
        trunc_live, = jc.parse('pmset', truncated, quiet=True)
        self.assertEqual(trunc_live['sleep'], 1)
        self.assertEqual(trunc_live['sleep_prevented_by'], ['caffeinate', 'caffein'])

    def test_pmset_special_values_and_line_splitting(self):
        """
        Test non-ASCII spaces, form feeds in paths, negative ints, and leading-zero strings
        """
        data = (
            'Currently in use:\n'
            ' hibernatefile        /Volumes/My  Disk/sleep\u00a0image\x0c1\n'
            ' negative_setting     -1\n'
            ' padded_id            007\n'
        )
        live, = jc.parse('pmset', data, quiet=True)
        self.assertEqual(live['hibernatefile'], '/Volumes/My  Disk/sleep\u00a0image\x0c1')
        self.assertEqual(live['negative_setting'], -1)
        self.assertEqual(live['padded_id'], '007')

    def test_pmset_other_g_modes_return_empty_list(self):
        """
        Test other 'pmset -g' modes return [] instead of wrong data
        """
        other_outputs = [
            # pmset -g batt / ps
            (
                "Now drawing from 'AC Power'\n"
                " -InternalBattery-0 (id=1234567)\t100%; charged; 0:00 remaining present: true\n"
            ),
            # pmset -g cap
            (
                "Capabilities for AC Power:\n"
                " displaysleep\n"
                " disksleep\n"
                " sleep\n"
            ),
            # pmset -g sched
            "No scheduled events.\n",
            (
                "Repeating power events:\n"
                "  wakepoweron at 7:00AM weekdays only\n"
                "Scheduled power events:\n"
                " [0]  wake at 12/21/2026 08:00:00 by 'com.apple.alarm'\n"
            ),
            # pmset -g ups
            (
                "UPS settings:\n"
                "  haltlevel\toff\t0\n"
                "  haltafter\toff\t0\n"
                "  haltremain\toff\t0\n"
            ),
            # pmset -g assertions
            (
                "2026-12-06 10:00:00 -0800 \n"
                "Assertion status system-wide:\n"
                "   BackgroundTask                 0\n"
                "   PreventUserIdleSystemSleep     1\n"
            ),
            # pmset -g adapter
            (
                " Wattage = 96W\n"
                " Current = 4800mA\n"
                " Voltage = 20000mV\n"
            ),
            # pmset -g sysload
            (
                "2026-12-06 10:00:00 -0800 \n"
                "  combined level = Great\n"
                "  - user level = Great\n"
            ),
            # pmset -g stats
            (
                "Sleep Count:12\n"
                "Dark Wake Count:3\n"
                "User Wake Count:9\n"
            ),
            # pmset -g uuid
            "4E5F6A7B-1234-5678-9ABC-DEF012345678\n",
            # pmset -g everything
            (
                "pmset is invoking all non-blocking -g arguments\n"
                "INVOKE: pmset -g live\n"
                "System-wide power settings:\n"
                "Currently in use:\n"
                " sleep                1\n"
                "INVOKE: pmset -g cap\n"
                "Capabilities for AC Power:\n"
                " displaysleep\n"
            ),
        ]

        for sample in other_outputs:
            with self.subTest(sample=sample.splitlines()[0]):
                self.assertEqual(jc.parse('pmset', sample, quiet=True), [])
                self.assertEqual(jc.parse('pmset', sample, raw=True, quiet=True), [])

    def test_pmset_cli_magic_command(self):
        """
        Test magic syntax maps 'pmset -g' variants to --pmset and does not match bare 'pmset'
        """
        commands = {
            'jc pmset -g': ('--pmset', [], ['pmset', '-g']),
            'jc -p pmset -g custom': ('--pmset', ['p'], ['pmset', '-g', 'custom']),
            'jc -p pmset -g disk': ('--pmset', ['p'], ['pmset', '-g', 'disk']),
            'jc pmset -g batt': ('--pmset', [], ['pmset', '-g', 'batt']),
            'jc pmset -a sleep 10': (None, [], ['pmset', '-a', 'sleep', '10']),
        }

        for command, expected in commands.items():
            cli = JcCli()
            cli.args = command.split()
            cli.magic_parser()
            self.assertEqual(
                (cli.magic_found_parser, cli.magic_options, cli.magic_run_command),
                expected,
            )


if __name__ == '__main__':
    unittest.main()
