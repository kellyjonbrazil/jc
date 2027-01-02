import unittest
import os
import sys
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc.parsers.prometheus
from jc.exceptions import ParseError


class MyTests(unittest.TestCase):

    def test_prometheus_nodata(self):
        """
        Test 'prometheus' with no data
        """
        test_utils.run_no_data(self, __file__, [])

    def test_prometheus_all_fixtures(self):
        """
        Test 'prometheus' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_prometheus_metadata(self):
        """
        Test 'prometheus' HELP and TYPE lines with a quoted metric name, and a
        sample name that only looks like it belongs to a metric family
        """
        data = (
            '# HELP "my.dotted.metric" A metric with a dotted name.\n'
            '# TYPE "my.dotted.metric" gauge\n'
            '{"my.dotted.metric"} 1\n'
            '# TYPE foo gauge\n'
            'foo 1\n'
            'foo_total 2\n'
        )
        result = jc.parsers.prometheus.parse(data, quiet=True)
        self.assertEqual([(x['name'], x['type'], x['help']) for x in result], [
            ('my.dotted.metric', 'gauge', 'A metric with a dotted name.'),
            ('foo', 'gauge', None),
            ('foo_total', None, None)
        ])

    def test_prometheus_invalid_lines(self):
        """
        Test 'prometheus' with lines that are not valid samples
        """
        for line in ['foo', 'foo 1 2 3', 'foo{a="1",a="2"} 1', 'foo{a=1} 1', 'foo{a="1" 1', '{"name"} 1 # x 1', '"name" 1', '{__name__=""} 1', 'foo{__name__="bar"} 1', '{"foo", __name__="bar"} 1']:
            with self.subTest(line=line):
                with self.assertRaises(ParseError):
                    jc.parsers.prometheus.parse(line, quiet=True)

    def test_prometheus_whitespace_between_tokens(self):
        """
        Test 'prometheus' with spaces and tabs between the metric name,
        label set braces, '=' operator, and label values (including exemplars)
        """
        data = (
            'http_requests_total {method="post"} 1027\n'
            'http_requests_total { method = "post" , code = "200" } 1027 1395066363000\n'
            'http_requests_total\t{method =\t"get"} 5 # { trace_id = "abc123" } 0.5\n'
        )
        result = jc.parsers.prometheus.parse(data, quiet=True)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]['name'], 'http_requests_total')
        self.assertEqual(result[0]['labels'], {'method': 'post'})
        self.assertEqual(result[0]['value_float'], 1027.0)
        self.assertIsNone(result[0]['timestamp'])
        self.assertEqual(result[1]['name'], 'http_requests_total')
        self.assertEqual(result[1]['labels'], {'method': 'post', 'code': '200'})
        self.assertEqual(result[1]['value'], '1027')
        self.assertEqual(result[1]['value_float'], 1027.0)
        self.assertEqual(result[1]['timestamp'], '1395066363000')
        self.assertEqual(result[2]['labels'], {'method': 'get'})
        self.assertEqual(result[2]['value'], '5')
        self.assertEqual(result[2]['exemplar']['labels'], {'trace_id': 'abc123'})
        self.assertEqual(result[2]['exemplar']['value_float'], 0.5)

    def test_prometheus_explicit_name_label(self):
        """
        Test 'prometheus' UTF-8 metric names given via the explicit __name__ label
        """
        data = (
            '# HELP "my.dotted.metric" A metric with a dotted name.\n'
            '# TYPE "my.dotted.metric" counter\n'
            '{__name__="my.dotted.metric_total", method="get"} 7\n'
            '{method="post", __name__ = "other.metric"} 3\n'
        )
        result = jc.parsers.prometheus.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['name'], 'my.dotted.metric_total')
        self.assertEqual(result[0]['labels'], {'method': 'get'})
        self.assertEqual(result[0]['type'], 'counter')
        self.assertEqual(result[0]['help'], 'A metric with a dotted name.')
        self.assertEqual(result[0]['value_float'], 7.0)
        self.assertEqual(result[1]['name'], 'other.metric')
        self.assertEqual(result[1]['labels'], {'method': 'post'})
        self.assertEqual(result[1]['value_float'], 3.0)


if __name__ == '__main__':
    unittest.main()
