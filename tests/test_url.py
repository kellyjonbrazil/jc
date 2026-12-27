import os
import unittest
import json
import jc.parsers.url

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/url-empty-netloc.out'), 'r', encoding='utf-8') as f:
        generic_url_empty_netloc = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/url-empty-netloc.json'), 'r', encoding='utf-8') as f:
        generic_url_empty_netloc_json = json.loads(f.read())


    def test_url_nodata(self):
        """
        Test 'url' with no data
        """
        self.assertEqual(jc.parsers.url.parse('', quiet=True), {})


    def test_url_mailto(self):
        """
        Test mailto URL
        """
        data = r'<mailto:fred@example.com>'
        expected = json.loads(r'''{"url":"mailto:fred@example.com","scheme":"mailto","netloc":null,"path":"fred@example.com","parent":".","filename":"fred@example.com","stem":"fred@example","extension":"com","path_list":["fred@example.com"],"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":null,"port":null,"encoded":{"url":"mailto:fred@example.com","scheme":"mailto","netloc":null,"path":"fred@example.com","parent":".","filename":"fred@example.com","stem":"fred@example","extension":"com","path_list":["fred@example.com"],"query":null,"fragment":null,"username":null,"password":null,"hostname":null,"port":null},"decoded":{"url":"mailto:fred@example.com","scheme":"mailto","netloc":null,"path":"fred@example.com","parent":".","filename":"fred@example.com","stem":"fred@example","extension":"com","path_list":["fred@example.com"],"query":null,"fragment":null,"username":null,"password":null,"hostname":null,"port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_ftp(self):
        """
        Test ftp URL
        """
        data = r'ftp://localhost/filepath/filename.txt'
        expected = json.loads(r'''{"url":"ftp://localhost/filepath/filename.txt","scheme":"ftp","netloc":"localhost","path":"/filepath/filename.txt","parent":"/filepath","filename":"filename.txt","stem":"filename","extension":"txt","path_list":["filepath","filename.txt"],"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":"localhost","port":null,"encoded":{"url":"ftp://localhost/filepath/filename.txt","scheme":"ftp","netloc":"localhost","path":"/filepath/filename.txt","parent":"/filepath","filename":"filename.txt","stem":"filename","extension":"txt","path_list":["filepath","filename.txt"],"query":null,"fragment":null,"username":null,"password":null,"hostname":"localhost","port":null},"decoded":{"url":"ftp://localhost/filepath/filename.txt","scheme":"ftp","netloc":"localhost","path":"/filepath/filename.txt","parent":"/filepath","filename":"filename.txt","stem":"filename","extension":"txt","path_list":["filepath","filename.txt"],"query":null,"fragment":null,"username":null,"password":null,"hostname":"localhost","port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_ipv4(self):
        """
        Test HTTP URL with encodable characters (ipv4 host)
        """
        data = r'<URL:http://user{one:pass{two@127.0.0.1:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag>'
        expected = json.loads(r'''{"url":"http://user{one:pass{two@127.0.0.1:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@127.0.0.1:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","query_obj":{"q1":["foo with {space}"],"q2":["bar","baz"]},"fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"127.0.0.1","port":8000,"encoded":{"url":"http://user%7Bone:pass%7Btwo@127.0.0.1:8000/a%20space/b/c/d?q1=foo+with+%7Bspace%7D&q2=bar&q2=baz#frag%7Bfrag","scheme":"http","netloc":"user%7Bone:pass%7Btwo@127.0.0.1:8000","path":"/a%20space/b/c/d","parent":"/a%20space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a%20space","b","c","d"],"query":"q1=foo+with+%7Bspace%7D&q2=bar&q2=baz","fragment":"frag%7Bfrag","username":"user%7Bone","password":"pass%7Btwo","hostname":"127.0.0.1","port":8000},"decoded":{"url":"http://user{one:pass{two@127.0.0.1:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@127.0.0.1:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"127.0.0.1","port":8000}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_ipv6(self):
        """
        Test HTTP URL with encodable characters (ipv6 host)
        """
        data = r'<URL:http://user{one:pass{two@[1:2::127]:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag>'
        expected = json.loads(r'''{"url":"http://user{one:pass{two@[1:2::127]:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@[1:2::127]:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","query_obj":{"q1":["foo with {space}"],"q2":["bar","baz"]},"fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"1:2::127","port":8000,"encoded":{"url":"http://user%7Bone:pass%7Btwo@[1:2::127]:8000/a%20space/b/c/d?q1=foo+with+%7Bspace%7D&q2=bar&q2=baz#frag%7Bfrag","scheme":"http","netloc":"user%7Bone:pass%7Btwo@[1:2::127]:8000","path":"/a%20space/b/c/d","parent":"/a%20space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a%20space","b","c","d"],"query":"q1=foo+with+%7Bspace%7D&q2=bar&q2=baz","fragment":"frag%7Bfrag","username":"user%7Bone","password":"pass%7Btwo","hostname":"1:2::127","port":8000},"decoded":{"url":"http://user{one:pass{two@[1:2::127]:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@[1:2::127]:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"1:2::127","port":8000}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_domain(self):
        """
        Test HTTP URL with encodable characters (domain name host)
        """
        data = r'<URL:http://user{one:pass{two@www.example.com:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag>'
        expected = json.loads(r'''{"url":"http://user{one:pass{two@www.example.com:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@www.example.com:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","query_obj":{"q1":["foo with {space}"],"q2":["bar","baz"]},"fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"www.example.com","port":8000,"encoded":{"url":"http://user%7Bone:pass%7Btwo@www.example.com:8000/a%20space/b/c/d?q1=foo+with+%7Bspace%7D&q2=bar&q2=baz#frag%7Bfrag","scheme":"http","netloc":"user%7Bone:pass%7Btwo@www.example.com:8000","path":"/a%20space/b/c/d","parent":"/a%20space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a%20space","b","c","d"],"query":"q1=foo+with+%7Bspace%7D&q2=bar&q2=baz","fragment":"frag%7Bfrag","username":"user%7Bone","password":"pass%7Btwo","hostname":"www.example.com","port":8000},"decoded":{"url":"http://user{one:pass{two@www.example.com:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@www.example.com:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"www.example.com","port":8000}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_encoded(self):
        """
        Test HTTP URL with encoded characters
        """
        data = r'http://user%7Bone:pass%7Btwo@www.example.com:8000/a%20space/b/c/d?q1=foo+with+%7Bspace%7D&q2=bar&q2=baz#frag%7Bfrag'
        expected = json.loads(r'''{"url":"http://user%7Bone:pass%7Btwo@www.example.com:8000/a%20space/b/c/d?q1=foo+with+%7Bspace%7D&q2=bar&q2=baz#frag%7Bfrag","scheme":"http","netloc":"user%7Bone:pass%7Btwo@www.example.com:8000","path":"/a%20space/b/c/d","parent":"/a%20space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a%20space","b","c","d"],"query":"q1=foo+with+%7Bspace%7D&q2=bar&q2=baz","query_obj":{"q1":["foo with {space}"],"q2":["bar","baz"]},"fragment":"frag%7Bfrag","username":"user%7Bone","password":"pass%7Btwo","hostname":"www.example.com","port":8000,"encoded":{"url":"http://user%7Bone:pass%7Btwo@www.example.com:8000/a%20space/b/c/d?q1=foo+with+%7Bspace%7D&q2=bar&q2=baz#frag%7Bfrag","scheme":"http","netloc":"user%7Bone:pass%7Btwo@www.example.com:8000","path":"/a%20space/b/c/d","parent":"/a%20space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a%20space","b","c","d"],"query":"q1=foo+with+%7Bspace%7D&q2=bar&q2=baz","fragment":"frag%7Bfrag","username":"user%7Bone","password":"pass%7Btwo","hostname":"www.example.com","port":8000},"decoded":{"url":"http://user{one:pass{two@www.example.com:8000/a space/b/c/d?q1=foo with {space}&q2=bar&q2=baz#frag{frag","scheme":"http","netloc":"user{one:pass{two@www.example.com:8000","path":"/a space/b/c/d","parent":"/a space/b/c","filename":"d","stem":"d","extension":null,"path_list":["a space","b","c","d"],"query":"q1=foo with {space}&q2=bar&q2=baz","fragment":"frag{frag","username":"user{one","password":"pass{two","hostname":"www.example.com","port":8000}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_encodable_host_and_port(self):
        """
        Test HTTP URL with encodable characters in the hostname and port
        """
        data = r'http://хост.домен:8080'
        expected = json.loads(r'''{"url":"http://хост.домен:8080","scheme":"http","netloc":"хост.домен:8080","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":"хост.домен","port":8080,"encoded":{"url":"http://%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:8080","scheme":"http","netloc":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:8080","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD","port":8080},"decoded":{"url":"http://хост.домен:8080","scheme":"http","netloc":"хост.домен:8080","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"хост.домен","port":8080}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_encoded_host_and_port(self):
        """
        Test HTTP URL with encoded characters in the hostname and port
        """
        data = r'http://%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%38'
        expected = json.loads(r'''{"url":"http://%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%38","scheme":"http","netloc":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%38","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD","port":88,"encoded":{"url":"http://%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%38","scheme":"http","netloc":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%38","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD","port":88},"decoded":{"url":"http://хост.домен:88","scheme":"http","netloc":"хост.домен:88","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"хост.домен","port":88}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_encoded_host_and_invalid_port(self):
        """
        Test HTTP URL with encoded characters in the hostname and an invalid encoded port
        """
        data = r'http://хост.домен:%38{%38#frag'
        expected = json.loads(r'''{"url":"http://хост.домен:%38{%38#frag","scheme":"http","netloc":"хост.домен:%38{%38","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"query_obj":null,"fragment":"frag","username":null,"password":null,"hostname":"хост.домен","port":null,"encoded":{"url":"http://%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%7B%38#frag","scheme":"http","netloc":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD:%38%7B%38","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":"frag","username":null,"password":null,"hostname":"%D1%85%D0%BE%D1%81%D1%82.%D0%B4%D0%BE%D0%BC%D0%B5%D0%BD","port":null},"decoded":{"url":"http://хост.домен:8{8#frag","scheme":"http","netloc":"хост.домен:8{8","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":"frag","username":null,"password":null,"hostname":"хост.домен","port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_path_ends_in_slash(self):
        """
        Test HTTP URL with a forward slash as the last part of the path
        """
        data = r'https://pypi.org/project/jc/1.20.3/'
        expected = json.loads(r'''{"url":"https://pypi.org/project/jc/1.20.3/","scheme":"https","netloc":"pypi.org","path":"/project/jc/1.20.3/","parent":"/project/jc","filename":"1.20.3","stem":"1.20","extension":"3","path_list":["project","jc","1.20.3"],"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null,"encoded":{"url":"https://pypi.org/project/jc/1.20.3/","scheme":"https","netloc":"pypi.org","path":"/project/jc/1.20.3/","parent":"/project/jc","filename":"1.20.3","stem":"1.20","extension":"3","path_list":["project","jc","1.20.3"],"query":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null},"decoded":{"url":"https://pypi.org/project/jc/1.20.3/","scheme":"https","netloc":"pypi.org","path":"/project/jc/1.20.3/","parent":"/project/jc","filename":"1.20.3","stem":"1.20","extension":"3","path_list":["project","jc","1.20.3"],"query":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_path_only_slash(self):
        """
        Test HTTP URL with a forward slash as the last only part of the path
        """
        data = r'https://pypi.org/'
        expected = json.loads(r'''{"url":"https://pypi.org/","scheme":"https","netloc":"pypi.org","path":"/","parent":"/","filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null,"encoded":{"url":"https://pypi.org/","scheme":"https","netloc":"pypi.org","path":"/","parent":"/","filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null},"decoded":{"url":"https://pypi.org/","scheme":"https","netloc":"pypi.org","path":"/","parent":"/","filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_http_path_no_end_slash(self):
        """
        Test HTTP URL with no forward slash at the end
        """
        data = r'https://pypi.org'
        expected = json.loads(r'''{"url":"https://pypi.org","scheme":"https","netloc":"pypi.org","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null,"encoded":{"url":"https://pypi.org","scheme":"https","netloc":"pypi.org","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null},"decoded":{"url":"https://pypi.org","scheme":"https","netloc":"pypi.org","path":null,"parent":null,"filename":null,"stem":null,"extension":null,"path_list":null,"query":null,"fragment":null,"username":null,"password":null,"hostname":"pypi.org","port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_file_path(self):
        """
        Test a normal file path URL
        """
        data = r'/this/is my/path/to the file/myfile.tar.gz'
        expected = json.loads(r'''{"url":"/this/is my/path/to the file/myfile.tar.gz","scheme":null,"netloc":null,"path":"/this/is my/path/to the file/myfile.tar.gz","parent":"/this/is my/path/to the file","filename":"myfile.tar.gz","stem":"myfile.tar","extension":"gz","path_list":["this","is my","path","to the file","myfile.tar.gz"],"query":null,"query_obj":null,"fragment":null,"username":null,"password":null,"hostname":null,"port":null,"encoded":{"url":"/this/is%20my/path/to%20the%20file/myfile.tar.gz","scheme":null,"netloc":null,"path":"/this/is%20my/path/to%20the%20file/myfile.tar.gz","parent":"/this/is%20my/path/to%20the%20file","filename":"myfile.tar.gz","stem":"myfile.tar","extension":"gz","path_list":["this","is%20my","path","to%20the%20file","myfile.tar.gz"],"query":null,"fragment":null,"username":null,"password":null,"hostname":null,"port":null},"decoded":{"url":"/this/is my/path/to the file/myfile.tar.gz","scheme":null,"netloc":null,"path":"/this/is my/path/to the file/myfile.tar.gz","parent":"/this/is my/path/to the file","filename":"myfile.tar.gz","stem":"myfile.tar","extension":"gz","path_list":["this","is my","path","to the file","myfile.tar.gz"],"query":null,"fragment":null,"username":null,"password":null,"hostname":null,"port":null}}''')
        self.assertEqual(jc.parsers.url.parse(data, quiet=True), expected)


    def test_url_encoded_delimiters_in_netloc(self):
        """
        Test URL with an encoded '/' in the user info keeps the decoded netloc and host separate
        """
        result = jc.parsers.url.parse(r'http://good.com%2F@other.com/', quiet=True)
        self.assertEqual(result['netloc'], 'good.com%2F@other.com')
        self.assertEqual(result['hostname'], 'other.com')
        self.assertEqual(result['decoded']['netloc'], 'good.com/@other.com')
        self.assertEqual(result['decoded']['path'], '/')
        self.assertEqual(result['decoded']['hostname'], 'other.com')

    def test_url_encoded_delimiters_in_path(self):
        """
        Test URL with an encoded '#' in the path stays in the decoded path
        """
        result = jc.parsers.url.parse(r'http://example.com/a%23b?x=1', quiet=True)
        self.assertEqual(result['path'], '/a%23b')
        self.assertEqual(result['decoded']['path'], '/a#b')
        self.assertEqual(result['decoded']['filename'], 'a#b')
        self.assertEqual(result['decoded']['query'], 'x=1')
        self.assertEqual(result['decoded']['fragment'], None)

    def test_url_encoded_bracket_in_netloc(self):
        """
        Test URL with an encoded '[' in the host name does not raise an error
        """
        result = jc.parsers.url.parse(r'http://a%5Bb/', quiet=True)
        self.assertEqual(result['netloc'], 'a%5Bb')
        self.assertEqual(result['decoded']['netloc'], 'a[b')
        self.assertEqual(result['decoded']['url'], 'http://a[b/')

    def test_url_relative_path(self):
        """
        Test that the segments of a path with no leading '/' stay separate in path_list
        """
        result = jc.parsers.url.parse(r'../admin/delete', quiet=True)
        self.assertEqual(result['path'], '../admin/delete')
        self.assertEqual(result['path_list'], ['..', 'admin', 'delete'])
        self.assertEqual(result['encoded']['path_list'], ['..', 'admin', 'delete'])
        self.assertEqual(result['decoded']['path_list'], ['..', 'admin', 'delete'])

        result = jc.parsers.url.parse(r'a b/c/', quiet=True)
        self.assertEqual(result['path_list'], ['a b', 'c'])
        self.assertEqual(result['encoded']['path_list'], ['a%20b', 'c'])
        self.assertEqual(result['decoded']['path_list'], ['a b', 'c'])

    def test_url_scheme_path_no_netloc(self):
        """
        Test that the path segments of a URL with a scheme and no netloc stay separate in path_list
        """
        result = jc.parsers.url.parse(r'data:text/html,x', quiet=True)
        self.assertEqual(result['path'], 'text/html,x')
        self.assertEqual(result['path_list'], ['text', 'html,x'])
        self.assertEqual(result['encoded']['path_list'], ['text', 'html,x'])
        self.assertEqual(result['decoded']['path_list'], ['text', 'html,x'])

    def test_url_encoded_slash_in_path_segment(self):
        """
        Test that an encoded '/' (%2F) stays inside its segment in decoded path_list
        """
        result = jc.parsers.url.parse(r'/api/queues/%2F/orders/2026%2Fq1', quiet=True)
        self.assertEqual(result['path_list'], ['api', 'queues', '%2F', 'orders', '2026%2Fq1'])
        self.assertEqual(result['encoded']['path_list'], ['api', 'queues', '%2F', 'orders', '2026%2Fq1'])
        self.assertEqual(result['decoded']['path_list'], ['api', 'queues', '/', 'orders', '2026/q1'])
        self.assertEqual(result['decoded']['parent'], '/api/queues///orders')
        self.assertEqual(result['decoded']['filename'], '2026/q1')
        self.assertEqual(result['decoded']['stem'], '2026/q1')
        self.assertIsNone(result['decoded']['extension'])

    def test_url_encoded_slash_in_filename(self):
        """
        Test that the decoded parent, filename, stem and extension come from
        the path as written, so an encoded '/' (%2F) is not a separator
        """
        result = jc.parsers.url.parse('https://example.com/docs/Q3%2Freport.pdf', quiet=True)
        self.assertEqual(result['decoded']['path_list'], ['docs', 'Q3/report.pdf'])
        self.assertEqual(result['decoded']['parent'], '/docs')
        self.assertEqual(result['decoded']['filename'], 'Q3/report.pdf')
        self.assertEqual(result['decoded']['stem'], 'Q3/report')
        self.assertEqual(result['decoded']['extension'], 'pdf')

        result = jc.parsers.url.parse('https://example.com/api/vhosts/%2F', quiet=True)
        self.assertEqual(result['decoded']['parent'], '/api/vhosts')
        self.assertEqual(result['decoded']['filename'], '/')

        result = jc.parsers.url.parse('https://example.com/files/..%2F..%2Fetc%2Fpasswd', quiet=True)
        self.assertEqual(result['decoded']['parent'], '/files')
        self.assertEqual(result['decoded']['filename'], '../../etc/passwd')
        self.assertIsNone(result['decoded']['extension'])

        # an encoded '.' (%2E) is the same as '.'
        result = jc.parsers.url.parse('https://example.com/file%2Etxt', quiet=True)
        self.assertEqual(result['decoded']['stem'], 'file')
        self.assertEqual(result['decoded']['extension'], 'txt')

    def test_url_encoded_at_sign_in_port(self):
        """
        Test that an encoded '@' in the port does not make the text after it the port
        """
        result = jc.parsers.url.parse(r'http://trusted.example:80%40other.example:22/', quiet=True)
        self.assertEqual(result['hostname'], 'trusted.example')
        self.assertEqual(result['port'], None)
        self.assertEqual(result['encoded']['port'], None)
        self.assertEqual(result['decoded']['port'], None)

        result = jc.parsers.url.parse(r'http://u@[::1]:%38%30/', quiet=True)
        self.assertEqual(result['port'], 80)
        self.assertEqual(result['encoded']['port'], 80)
        self.assertEqual(result['decoded']['port'], 80)

    def test_url_port_zero(self):
        """
        Test that port 0 is reported as 0, not null, including when it is
        percent-encoded
        """
        for url in (r'http://example.com:0/', r'http://[::1]:0/',
                    r'http://example.com:%30/'):
            result = jc.parsers.url.parse(url, quiet=True)
            self.assertEqual(result['port'], 0, url)
            self.assertEqual(result['encoded']['port'], 0, url)
            self.assertEqual(result['decoded']['port'], 0, url)

        result = jc.parsers.url.parse(r'http://example.com/', quiet=True)
        self.assertIsNone(result['port'])

    def test_url_empty_username_password(self):
        """
        Test that an explicit empty username or password is reported
        as an empty string, not null, while an absent one stays null
        """
        result = jc.parsers.url.parse(r'http://user:@example.com/', quiet=True)
        self.assertEqual(result['username'], 'user')
        self.assertEqual(result['password'], '')
        self.assertEqual(result['encoded']['password'], '')
        self.assertEqual(result['decoded']['password'], '')

        result = jc.parsers.url.parse(r'http://:pass@example.com/', quiet=True)
        self.assertEqual(result['username'], '')
        self.assertEqual(result['encoded']['username'], '')
        self.assertEqual(result['decoded']['username'], '')
        self.assertEqual(result['password'], 'pass')

        result = jc.parsers.url.parse(r'http://user@example.com/', quiet=True)
        self.assertIsNone(result['password'])
        self.assertIsNone(result['encoded']['password'])
        self.assertIsNone(result['decoded']['password'])

        result = jc.parsers.url.parse(r'http://example.com/', quiet=True)
        self.assertIsNone(result['username'])
        self.assertIsNone(result['password'])

    def test_url_empty_netloc_double_slash_path(self):
        """
        Test URL with an empty netloc and a path that starts with '//' does not
        turn the first path segment into the netloc
        """
        self.assertEqual(jc.parsers.url.parse(self.generic_url_empty_netloc, quiet=True), self.generic_url_empty_netloc_json)

        result = jc.parsers.url.parse(r'file:////root:x@h:22/a?b=c#d', quiet=True)
        self.assertEqual(result['url'], 'file:////root:x@h:22/a?b=c#d')
        self.assertEqual(result['netloc'], None)
        self.assertEqual(result['username'], None)
        self.assertEqual(result['password'], None)
        self.assertEqual(result['hostname'], None)
        self.assertEqual(result['port'], None)
        self.assertEqual(result['path'], '/root:x@h:22/a')
        self.assertEqual(result['query'], 'b=c')
        self.assertEqual(result['fragment'], 'd')

        result = jc.parsers.url.parse(r'////example.com/x', quiet=True)
        self.assertEqual(result['url'], '////example.com/x')
        self.assertEqual(result['netloc'], None)
        self.assertEqual(result['hostname'], None)
        self.assertEqual(result['path'], '/example.com/x')

        # the decoded path starts with '//' but the path does not
        result = jc.parsers.url.parse(r'file:///%2Fetc/passwd', quiet=True)
        self.assertEqual(result['url'], 'file:///%2Fetc/passwd')
        self.assertEqual(result['decoded']['url'], 'file:////etc/passwd')
        self.assertEqual(result['decoded']['netloc'], None)
        self.assertEqual(result['decoded']['path'], '/etc/passwd')

        # a netloc is still read as the netloc
        result = jc.parsers.url.parse(r'file://etc/passwd', quiet=True)
        self.assertEqual(result['url'], 'file://etc/passwd')
        self.assertEqual(result['hostname'], 'etc')
        self.assertEqual(result['path'], '/passwd')

    def test_url_query_blank_values(self):
        """
        Test URL query parameters with no value are kept in query_obj with '' values
        """
        result = jc.parsers.url.parse(r'http://example.com/?debug&role=user&role=', quiet=True)
        self.assertEqual(result['query'], 'debug&role=user&role=')
        self.assertEqual(result['query_obj'], {'debug': [''], 'role': ['user', '']})

        result = jc.parsers.url.parse(r'http://example.com/?debug', quiet=True)
        self.assertEqual(result['query_obj'], {'debug': ['']})

        result = jc.parsers.url.parse(r'http://example.com/?=x', quiet=True)
        self.assertEqual(result['query_obj'], {'': ['x']})

        result = jc.parsers.url.parse(r'http://example.com/?a=1&&b=2', quiet=True)
        self.assertEqual(result['query_obj'], {'a': ['1'], 'b': ['2']})

        result = jc.parsers.url.parse(r'http://example.com/?&&', quiet=True)
        self.assertEqual(result['query'], '&&')
        self.assertEqual(result['query_obj'], None)

        result = jc.parsers.url.parse(r'http://example.com/', quiet=True)
        self.assertEqual(result['query_obj'], None)


    def test_url_encoded_keeps_existing_escapes(self):
        """
        Test that the encoded fields keep characters that are already
        percent-encoded and encode the rest, including a stray '%'
        """
        result = jc.parsers.url.parse('https://example.com/a%20b/c d/\u00e9t\u00e9?q=1%2B1 x&r=%e9#f%20g h', quiet=True)
        self.assertEqual(result['encoded']['path'], '/a%20b/c%20d/%C3%A9t%C3%A9')
        self.assertEqual(result['encoded']['query'], 'q=1%2B1+x&r=%e9')
        self.assertEqual(result['encoded']['fragment'], 'f%20g%20h')
        self.assertEqual(result['decoded']['path'], '/a b/c d/\u00e9t\u00e9')

        result = jc.parsers.url.parse('https://example.com/100%/sale/50%off/%zz', quiet=True)
        self.assertEqual(result['encoded']['path'], '/100%25/sale/50%25off/%25zz')


if __name__ == '__main__':
    unittest.main()
