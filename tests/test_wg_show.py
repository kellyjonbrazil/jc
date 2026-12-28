import unittest
import os
import sys

import jc.parsers.wg_show
from jc.cli import JcCli
from jc.exceptions import ParseError

sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils

sys.path.pop()


class MyTests(unittest.TestCase):
    def test_wg_show_nodata(self):
        """
        Test 'wg-show' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_wg_show_all_fixtures(self):
        """
        Test 'wg-show' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_wg_show_magic_command(self):
        """
        Test that `jc wg show all dump` finds the parser. Magic commands are
        looked up by their first one or two words.
        """
        cli = JcCli()
        cli.args = ['jc', 'wg', 'show', 'all', 'dump']
        cli.magic_parser()
        self.assertEqual(cli.magic_found_parser, '--wg-show')

    def test_wg_show_human_output_raises_parse_error(self):
        """
        Plain `wg show` output is not dump output. It used to crash with
        a bare ValueError from int() on words like 'seconds'.
        """
        data = (
            'interface: wg0\n'
            '  public key: abcDEF123+/=\n'
            '  private key: (hidden)\n'
            '  listening port: 51820\n'
            '\n'
            'peer: xyzABC789+/=\n'
            '  endpoint: 203.0.113.1:51820\n'
            '  allowed ips: 10.0.0.2/32\n'
            '  latest handshake: 23 seconds ago\n'
            '  transfer: 1.23 MiB received, 456.78 KiB sent\n'
            '  persistent keepalive: every 25 seconds\n'
        )
        self.assertRaises(
            ParseError, jc.parsers.wg_show.parse, data, quiet=True
        )

    def test_wg_show_single_device_dump_raises_parse_error(self):
        """
        `wg show <device> dump` lines have no device column. They used
        to be silently dropped, returning an empty list.
        """
        data = (
            'privkey=\tpubkey=\t51820\toff\n'
            'peerkey=\t(none)\t203.0.113.1:51820\t10.0.0.2/32\t'
            '1728809756\t1378724\t406524\toff\n'
        )
        with self.assertRaises(ParseError) as cm:
            jc.parsers.wg_show.parse(data, quiet=True)

        # the first field of the output is the private key
        self.assertNotIn('privkey', str(cm.exception))

    def test_wg_show_peer_before_device_raises_parse_error(self):
        """
        A peer line before any device line used to raise KeyError.
        """
        data = (
            'wg0\tpeerkey=\t(none)\t203.0.113.1:51820\t10.0.0.2/32\t'
            '1728809756\t1378724\t406524\toff\n'
        )
        self.assertRaises(
            ParseError, jc.parsers.wg_show.parse, data, quiet=True
        )

    def test_wg_show_bad_number_raises_parse_error(self):
        """
        Non-numeric port/handshake/transfer fields in dump output used
        to raise a bare ValueError.
        """
        for data in (
            'wg0\tprivkey=\tpubkey=\tnotaport\toff\n',
            'wg0\tprivkey=\tpubkey=\t51820\tnotafwmark\n',
            (
                'wg0\tprivkey=\tpubkey=\t51820\toff\n'
                'wg0\tpeerkey=\t(none)\t203.0.113.1:51820\t10.0.0.2/32\t'
                'never\t1378724\t406524\toff\n'
            ),
        ):
            self.assertRaises(
                ParseError, jc.parsers.wg_show.parse, data, quiet=True
            )


if __name__ == "__main__":
    unittest.main()
