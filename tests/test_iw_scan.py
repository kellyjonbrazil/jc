import os
import unittest
import json
import jc.parsers.iw_scan

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):
    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iw-scan0.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iw_scan0 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iw-scan1.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iw_scan1 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iw-scan2.out'), 'r', encoding='utf-8') as f:
        centos_7_7_iw_scan2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iw-scan-repeated-ssid.out'), 'r', encoding='utf-8') as f:
        generic_iw_scan_repeated_ssid = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iw-scan-blank-country.out'), 'r', encoding='utf-8') as f:
        generic_iw_scan_blank_country = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iw-scan-ssid-text.out'), 'r', encoding='utf-8') as f:
        generic_iw_scan_ssid_text = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iw-scan0.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iw_scan0_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iw-scan1.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iw_scan1_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/iw-scan2.json'), 'r', encoding='utf-8') as f:
        centos_7_7_iw_scan2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iw-scan-repeated-ssid.json'), 'r', encoding='utf-8') as f:
        generic_iw_scan_repeated_ssid_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iw-scan-blank-country.json'), 'r', encoding='utf-8') as f:
        generic_iw_scan_blank_country_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/iw-scan-ssid-text.json'), 'r', encoding='utf-8') as f:
        generic_iw_scan_ssid_text_json = json.loads(f.read())


    def test_iw_scan_nodata(self):
        """
        Test 'iw_scan' parser with no data
        """
        self.assertEqual(jc.parsers.iw_scan.parse('', quiet=True), [])

    def test_iw_scan0_centos_7_7(self):
        """
        Test 'iw_scan' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iw_scan.parse(self.centos_7_7_iw_scan0, quiet=True), self.centos_7_7_iw_scan0_json)

    def test_iw_scan1_centos_7_7(self):
        """
        Test 'iw_scan' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iw_scan.parse(self.centos_7_7_iw_scan1, quiet=True), self.centos_7_7_iw_scan1_json)

    def test_iw_scan2_centos_7_7(self):
        """
        Test 'iw_scan' on Centos 7.7
        """
        self.assertEqual(jc.parsers.iw_scan.parse(self.centos_7_7_iw_scan2, quiet=True), self.centos_7_7_iw_scan2_json)

    def test_iw_scan_non_finite_values(self):
        """
        Test 'iw dev wlan0 scan' with an SSID of inf and a WPS model of nan:
        the text is kept
        """
        data = (
            'BSS 00:19:a9:cd:c6:80 (on wlan0)\n'
            '\tfreq: 2412\n'
            '\tsignal: -45.00 dBm\n'
            '\tSSID: inf\n'
            '\tSupported rates: 1.0* 5.5 Infinity \n'
            '\tWPS:\t * Version: 1.0\n'
            '\t\t * Model: nan\n'
        )
        result = jc.parsers.iw_scan.parse(data, quiet=True)
        self.assertEqual(result[0]['ssid'], 'inf')
        self.assertEqual(result[0]['model'], 'nan')
        self.assertEqual(result[0]['freq'], 2412)
        self.assertEqual(result[0]['signal_dbm'], -45.0)
        self.assertEqual(result[0]['supported_rates'], [1.0, 5.5, 'Infinity'])
        self.assertEqual(result[0]['selected_rates'], [1.0])

    def test_iw_scan_header_not_carried_to_next_bss(self):
        """
        Test 'iw dev wlan0 scan' where a BSS ends with a header line that has no value
        """
        data = (
            'BSS 02:00:00:00:00:01 (on wlan0)\n'
            '\tfreq: 2412\n'
            '\tsignal: -45.00 dBm\n'
            '\tSSID: neighbour\n'
            '\tWPS:\t * Version: 1.0\n'
            '\t\t * Config methods:\n'
            'BSS 02:00:00:00:00:02 (on wlan0)\n'
            '\tfreq: 2462\n'
            '\tcapability: ESS Privacy ShortSlotTime (0x0411)\n'
            '\tsignal: -70.00 dBm\n'
            '\tSSID: corp-wifi\n'
        )
        expected = [
            {
                'bssid': '02:00:00:00:00:01',
                'interface': 'wlan0',
                'freq': 2412,
                'ssid': 'neighbour',
                'wps': 'Version: 1.0',
                'signal_dbm': -45.0
            },
            {
                'bssid': '02:00:00:00:00:02',
                'interface': 'wlan0',
                'freq': 2462,
                'capability': 'ESS Privacy ShortSlotTime (0x0411)',
                'ssid': 'corp-wifi',
                'signal_dbm': -70.0
            }
        ]
        self.assertEqual(jc.parsers.iw_scan.parse(data, quiet=True), expected)

    def test_iw_scan_repeated_ssid(self):
        """
        Test 'iw dev wlan0 scan' where a BSS has more than one SSID element:
        the first one is the name of the network, also when it is empty
        (hidden network) or in the Probe Response section
        """
        result = jc.parsers.iw_scan.parse(self.generic_iw_scan_repeated_ssid, quiet=True)
        self.assertEqual(result, self.generic_iw_scan_repeated_ssid_json)
        self.assertEqual(result[0]['ssid'], 'corp-wifi')
        self.assertNotIn('ssid', result[1])
        self.assertEqual(result[2]['information_elements_from_probe_response_frame_ssid'], 'corp-wifi')

        raw = jc.parsers.iw_scan.parse(self.generic_iw_scan_repeated_ssid, raw=True, quiet=True)
        self.assertEqual(raw[0]['ssid'], 'corp-wifi')
        self.assertEqual(raw[1]['ssid'], '')

    def test_iw_scan_repeated_last_seen(self):
        """
        Test 'iw dev wlan0 scan' with both forms of the 'last seen' line:
        last_seen_ms is still taken from the second one
        """
        data = (
            'BSS 02:00:00:00:00:01(on wlan0)\n'
            '\tlast seen: 4206.107s [boottime]\n'
            '\tfreq: 2412\n'
            '\tlast seen: 1410 ms ago\n'
            '\tSSID: corp-wifi\n'
        )
        result = jc.parsers.iw_scan.parse(data, quiet=True)
        self.assertEqual(result[0]['last_seen_ms'], 1410)
        self.assertEqual(result[0]['ssid'], 'corp-wifi')

    def test_iw_scan_blank_country(self):
        """
        Test 'iw dev wlan0 scan' where access points send a blank country
        code: every BSS is listed and the environment stays in its own field
        """
        self.assertEqual(jc.parsers.iw_scan.parse(self.generic_iw_scan_blank_country, quiet=True), self.generic_iw_scan_blank_country_json)

    def test_iw_scan_ssid_text(self):
        """
        Test 'iw dev wlan0 scan' where an SSID, mesh ID or WPS device name
        starts with an asterisk or has the text of a skipped capability line
        """
        self.assertEqual(jc.parsers.iw_scan.parse(self.generic_iw_scan_ssid_text, quiet=True), self.generic_iw_scan_ssid_text_json)

    def test_iw_scan_ssid_text_kept(self):
        """
        Test 'iw dev wlan0 scan' keeps the SSID as broadcast and still removes
        the list bullet after a heading
        """
        result = jc.parsers.iw_scan.parse(self.generic_iw_scan_ssid_text, quiet=True)
        self.assertEqual(result[0]['ssid'], 'CorpWifi')
        self.assertEqual(result[0]['rsn'], 'Version: 1')
        self.assertEqual(result[0]['wps'], 'Version: 1.0')
        self.assertNotIn('ht_capabilities_maximum_rx_ampdu_length_65535_bytes_exponent', result[0])
        self.assertEqual(result[1]['ssid'], 'Maximum RX AMPDU length')
        self.assertEqual(result[2]['ssid'], '*CorpWifi')
        self.assertEqual(result[3]['information_elements_from_probe_response_frame_ssid'], '*CorpWifi')
        self.assertEqual(result[4]['ssid'], '* CorpWifi')
        self.assertEqual(result[4]['device_name'], '* CorpWifi AP')
        self.assertEqual(result[5]['mesh_id'], '*corp-mesh')

    def test_iw_scan_wpa_and_rsn(self):
        """
        Test 'iw dev wlan0 scan' with an access point in WPA/WPA2 mixed mode
        (RSN and WPA elements), a WPA-only and an RSN-only access point: the
        WPA sub-lines have a wpa_ prefix, the RSN and WPS ones keep their names
        """
        data = (
            'BSS 02:00:00:00:00:01(on wlan0)\n'
            '\tfreq: 2412\n'
            '\tsignal: -52.00 dBm\n'
            '\tSSID: mixed-wifi\n'
            '\tRSN:\t * Version: 1\n'
            '\t\t * Group cipher: TKIP\n'
            '\t\t * Pairwise ciphers: CCMP TKIP\n'
            '\t\t * Authentication suites: PSK\n'
            '\t\t * Capabilities: 16-PTKSA-RC 1-GTKSA-RC (0x000c)\n'
            '\tWPA:\t * Version: 1\n'
            '\t\t * Group cipher: TKIP\n'
            '\t\t * Pairwise ciphers: TKIP\n'
            '\t\t * Authentication suites: PSK\n'
            '\tWPS:\t * Version: 1.0\n'
            '\t\t * Manufacturer: Corporation\n'
            'BSS 02:00:00:00:00:02(on wlan0)\n'
            '\tfreq: 2437\n'
            '\tsignal: -60.00 dBm\n'
            '\tSSID: wpa-wifi\n'
            '\tWPA:\t * Version: 1\n'
            '\t\t * Group cipher: TKIP\n'
            '\t\t * Pairwise ciphers: TKIP CCMP\n'
            '\t\t * Authentication suites: PSK\n'
            '\tWMM:\t * Parameter version 1\n'
            '\t\t * BE: CW 15-1023, AIFSN 3\n'
            'BSS 02:00:00:00:00:03(on wlan0)\n'
            '\tfreq: 5180\n'
            '\tsignal: -70.00 dBm\n'
            '\tSSID: rsn-wifi\n'
            '\tRSN:\t * Version: 1\n'
            '\t\t * Group cipher: CCMP\n'
            '\t\t * Pairwise ciphers: CCMP\n'
            '\t\t * Authentication suites: SAE\n'
            '\t\t * Capabilities: 1-PTKSA-RC 1-GTKSA-RC MFP-required MFP-capable (0x00c0)\n'
        )
        expected = [
            {
                'bssid': '02:00:00:00:00:01',
                'interface': 'wlan0',
                'freq': 2412,
                'ssid': 'mixed-wifi',
                'rsn': 'Version: 1',
                'group_cipher': 'TKIP',
                'pairwise_ciphers': 'CCMP TKIP',
                'authentication_suites': 'PSK',
                'capabilities': '16-PTKSA-RC 1-GTKSA-RC (0x000c)',
                'wpa': 'Version: 1',
                'wpa_group_cipher': 'TKIP',
                'wpa_pairwise_ciphers': 'TKIP',
                'wpa_authentication_suites': 'PSK',
                'wps': 'Version: 1.0',
                'manufacturer': 'Corporation',
                'signal_dbm': -52.0
            },
            {
                'bssid': '02:00:00:00:00:02',
                'interface': 'wlan0',
                'freq': 2437,
                'ssid': 'wpa-wifi',
                'wpa': 'Version: 1',
                'wpa_group_cipher': 'TKIP',
                'wpa_pairwise_ciphers': 'TKIP CCMP',
                'wpa_authentication_suites': 'PSK',
                'wmm': 'Parameter version 1',
                'be': 'CW 15-1023, AIFSN 3',
                'signal_dbm': -60.0
            },
            {
                'bssid': '02:00:00:00:00:03',
                'interface': 'wlan0',
                'freq': 5180,
                'ssid': 'rsn-wifi',
                'rsn': 'Version: 1',
                'group_cipher': 'CCMP',
                'pairwise_ciphers': 'CCMP',
                'authentication_suites': 'SAE',
                'capabilities': '1-PTKSA-RC 1-GTKSA-RC MFP-required MFP-capable (0x00c0)',
                'signal_dbm': -70.0
            }
        ]
        self.assertEqual(jc.parsers.iw_scan.parse(data, quiet=True), expected)

        raw = jc.parsers.iw_scan.parse(data, raw=True, quiet=True)
        self.assertEqual(raw[0]['wpa_pairwise_ciphers'], 'TKIP')
        self.assertEqual(raw[0]['pairwise_ciphers'], 'CCMP TKIP')


if __name__ == '__main__':
    unittest.main()
