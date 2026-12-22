import io
import json
import os
import sys
import unittest
from contextlib import redirect_stderr
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
import jc
sys.path.pop()


THIS_DIR = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(THIS_DIR, 'fixtures', 'generic')


def _fixture(name):
    with open(os.path.join(FIXTURES, name), 'r', encoding='utf-8') as f:
        return f.read()


class MyTests(unittest.TestCase):

    def test_tnsnames_nodata(self):
        """
        Test 'tnsnames' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_tnsnames_all_fixtures(self):
        """
        Test 'tnsnames' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_tnsnames_alias_list(self):
        """
        Test that a comma-separated alias list keeps every name and that a
        single-address ADDRESS_LIST still gives an `address` list
        """
        result = jc.parse('tnsnames', _fixture('tnsnames--alias-list.out'), quiet=True)

        self.assertEqual(result[0]['name'], 'ORCL')
        self.assertEqual(result[0]['aliases'], ['ORCL', 'ORCL.WORLD'])
        self.assertEqual(
            result[0]['description']['address_list'][0]['address'],
            [{'protocol': 'tcp', 'host': 'orcl1-svr', 'port': '1521', 'port_int': 1521}]
        )

    def test_tnsnames_source_route_hop_order(self):
        """
        Test that `hops` keeps the address order from the file, including
        addresses inside a nested ADDRESS_LIST, and that it is added when
        SOURCE_ROUTE comes after the addresses
        """
        result = jc.parse('tnsnames', _fixture('tnsnames--source-route.out'), quiet=True)

        self.assertEqual(
            [hop['host'] for hop in result[0]['description']['hops']],
            ['hop1', 'hop2', 'hop3']
        )
        self.assertEqual(
            [hop['host'] for hop in result[1]['description']['hops']],
            ['hop1', 'hop2a', 'hop2b', 'hop3']
        )

        # `hops` is only added when source_route is present
        self.assertNotIn('hops', result[0]['description']['address_list'][0])

    def test_tnsnames_address_list_is_always_a_list(self):
        """
        Test that a single ADDRESS_LIST and two ADDRESS_LISTs under one
        DESCRIPTION both give an `address_list` list
        """
        two = jc.parse('tnsnames', _fixture('tnsnames--two-address-lists.out'), quiet=True)
        one = jc.parse('tnsnames', _fixture('tnsnames--alias-list.out'), quiet=True)

        self.assertIsInstance(two[0]['description']['address_list'], list)
        self.assertEqual(len(two[0]['description']['address_list']), 2)
        self.assertIsInstance(one[0]['description']['address_list'], list)
        self.assertEqual(len(one[0]['description']['address_list']), 1)

    def test_tnsnames_raw_keeps_numbers_as_strings(self):
        """
        Test that raw output has no converted fields
        """
        result = jc.parse('tnsnames', _fixture('tnsnames--multi-entry.out'), quiet=True, raw=True)

        self.assertEqual(result, json.loads(_fixture('tnsnames-multi-entry-raw.json')))
        self.assertEqual(result[0]['description']['address_list'][0]['address'][0]['port'], '1521')
        self.assertEqual(
            result[0]['description']['connect_data']['failover_mode']['retries'], '180'
        )
        self.assertNotIn('port_int', json.dumps(result))
        self.assertNotIn('retries_int', json.dumps(result))

    def test_tnsnames_non_numeric_port_and_quoted_hash(self):
        """
        Test that a non-numeric PORT gives a null `port_int`, that a
        numeric-looking SID is not converted, and that a `#` inside quotation
        marks is kept in the value
        """
        result = jc.parse('tnsnames', _fixture('tnsnames--types.out'), quiet=True)

        self.assertEqual(result[0]['description']['address'][0]['port'], '1521X')
        self.assertIsNone(result[0]['description']['address'][0]['port_int'])
        self.assertNotIn('sid_int', result[0]['description']['connect_data'])
        self.assertEqual(result[0]['description']['connect_data']['sid'], '12345')
        self.assertEqual(
            result[0]['description']['connect_data']['service_name'],
            'types#1.example.com'
        )

    def test_tnsnames_top_level_scalar(self):
        """
        Test that a top-level scalar that is not IFILE is skipped with a
        warning instead of becoming a key named after the input
        """
        stderr = io.StringIO()

        with redirect_stderr(stderr):
            result = jc.parse('tnsnames', _fixture('tnsnames--top-level-scalar.out'))

        self.assertEqual(result, json.loads(_fixture('tnsnames--top-level-scalar.json')))
        self.assertNotIn('scalar_line', json.dumps(result))
        self.assertNotIn('h:1521/svc', json.dumps(result))
        self.assertIn('Skipped top-level scalar', stderr.getvalue())

        quiet_stderr = io.StringIO()

        with redirect_stderr(quiet_stderr):
            jc.parse('tnsnames', _fixture('tnsnames--top-level-scalar.out'), quiet=True)

        self.assertEqual(quiet_stderr.getvalue(), '')

    def test_tnsnames_malformed_warns(self):
        """
        Test that a truncated file still returns what it parsed and warns that
        a container was not closed
        """
        stderr = io.StringIO()

        with redirect_stderr(stderr):
            result = jc.parse('tnsnames', _fixture('tnsnames--malformed.out'))

        self.assertEqual(result, json.loads(_fixture('tnsnames--malformed.json')))
        self.assertIn('was not closed', stderr.getvalue())

    def test_tnsnames_plain_text_warns(self):
        """
        Test that input that is not a tnsnames file gives an empty list and a
        warning
        """
        stderr = io.StringIO()

        with redirect_stderr(stderr):
            result = jc.parse('tnsnames', 'this is not a tnsnames file\n')

        self.assertEqual(result, [])
        self.assertIn('Skipped input', stderr.getvalue())

    def test_tnsnames_netca_generated_file(self):
        """
        Test a tnsnames.ora generated by Oracle's netca, captured from
        markddrake/YADAMU---Yet-Another-DAta-Migration-Utility
        (docker/regressionTests/tnsnames.ora)
        """
        result = jc.parse('tnsnames', _fixture('tnsnames--netca.out'), quiet=True)

        self.assertEqual(len(result), 11)
        self.assertEqual(result[0]['name'], 'ORACL01')
        self.assertEqual(result[0]['description']['address'][0]['host'], 'ORACLE-DB1')
        self.assertEqual(result[0]['description']['connect_data']['service_name'], 'PDB19300')

    def test_tnsnames_converted_fields(self):
        """
        Test the converted fields, including timeouts in seconds or with an
        `ms` unit
        """
        data = (
            'A = (DESCRIPTION = (CONNECT_TIMEOUT = 10 ms)(TRANSPORT_CONNECT_TIMEOUT = 3)\n'
            '  (RETRY_COUNT = 2)(SDU = 8192)\n'
            '  (ADDRESS = (PROTOCOL = tcp)(HOST = a-svr)(PORT = 1521))\n'
            '  (CONNECT_DATA = (SERVICE_NAME = a)\n'
            '    (FAILOVER_MODE = (TYPE = SELECT)(RETRIES = x)(DELAY = 5))))\n'
        )
        result = jc.parse('tnsnames', data, quiet=True)
        description = result[0]['description']

        self.assertEqual(description['connect_timeout'], '10 ms')
        self.assertEqual(description['connect_timeout_ms'], 10)
        self.assertEqual(description['transport_connect_timeout'], '3')
        self.assertEqual(description['transport_connect_timeout_ms'], 3000)
        self.assertEqual(description['retry_count_int'], 2)
        self.assertEqual(description['sdu_bytes'], 8192)
        self.assertEqual(description['address'][0]['port_int'], 1521)
        self.assertEqual(description['connect_data']['failover_mode']['retries'], 'x')
        self.assertIsNone(description['connect_data']['failover_mode']['retries_int'])
        self.assertEqual(description['connect_data']['failover_mode']['delay_seconds'], 5)

    def test_tnsnames_deep_nesting(self):
        """
        Test that very deep nesting is skipped with a warning instead of
        raising RecursionError, and that later entries still parse
        """
        data = 'A = ' + '(X = ' * 2000 + '1' + ')' * 2000 + '\nB = (DESCRIPTION = (ADDRESS = (HOST = b-svr)))\n'
        stderr = io.StringIO()

        with redirect_stderr(stderr):
            result = jc.parse('tnsnames', data)

        self.assertEqual([entry['name'] for entry in result], ['A', 'B'])
        self.assertEqual(result[1]['description']['address'][0]['host'], 'b-svr')
        self.assertIn('nested more than', stderr.getvalue())


if __name__ == '__main__':
    unittest.main()
