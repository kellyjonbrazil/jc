import unittest
import os
import sys
import jc.parsers.apachectl
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()


class MyTests(unittest.TestCase):

    def test_apachectl_nodata(self):
        """
        Test 'apachectl' with no data
        """
        test_utils.run_no_data(self, __file__, {})

    def test_apachectl_all_fixtures(self):
        """
        Test 'apachectl' with various fixtures
        """
        test_utils.run_all_fixtures(self, __file__)


    def test_apachectl_whitespace_in_alias_names(self):
        """
        Test 'apachectl' with blanks inside and after alias names and a long
        run of blanks (linear time)
        """
        data = (
            'VirtualHost configuration:\n'
            '*:80                   is a NameVirtualHost\n'
            '         port 80 namevhost a.example.com (/etc/apache2/a.conf:1)\n'
            '                 alias www  a.example.com  \n'
            '                 alias b.example.com\t \n'
            '                 alias c' + ' ' * 100000 + 'd' + ' ' * 100000 + '\n'
            '                 wild alias *.a \t example.com \t\n'
        )
        result = jc.parsers.apachectl.parse(data, quiet=True)
        self.assertEqual(result['virtual_hosts'][0]['aliases'], [
            'www  a.example.com',
            'b.example.com',
            'c' + ' ' * 100000 + 'd'
        ])
        self.assertEqual(result['virtual_hosts'][0]['wild_aliases'], ['*.a \t example.com'])

    def test_apachectl_nbsp_in_names(self):
        """
        Test 'apachectl' with NBSP and U+3000 in server and alias names
        """
        data = (
            'VirtualHost configuration:\n'
            '*:80                   is a NameVirtualHost\n'
            '         default server staff\u00a0portal (/etc/apache2/a.conf:1)\n'
            '         port 80 namevhost staff\u00a0portal (/etc/apache2/a.conf:1)\n'
            '                 alias a\u3000b\u00a0\n'
            '                 wild alias *.a\u00a0b\n'
            '*:443                  staff\u3000portal (/etc/apache2/b.conf:2)\n'
        )
        result = jc.parsers.apachectl.parse(data, quiet=True)
        hosts = result['virtual_hosts']
        self.assertEqual([h['name'] for h in hosts], ['staff\u00a0portal', 'staff\u3000portal'])
        self.assertEqual(hosts[0]['aliases'], ['a\u3000b\u00a0'])
        self.assertEqual(hosts[0]['wild_aliases'], ['*.a\u00a0b'])
        self.assertTrue(hosts[0]['default'])


if __name__ == '__main__':
    unittest.main()
