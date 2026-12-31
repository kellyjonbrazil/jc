import os
import json
import unittest
import jc.parsers.lsusb
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsusb.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsusb = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsusb-v.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsusb_v = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsusb-v-single.out'), 'r', encoding='utf-8') as f:
        centos_7_7_lsusb_v_single = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-test-attributes.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_test_attributes = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-test-attributes2.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_test_attributes2 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-t.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_t = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-device-qualifier.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_device_qualifier = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-binary-object-store.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_binary_object_store = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-extra-hub-port-status-info.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_extra_hub_port_status_info = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-cdc-mbim.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_cdc_mbim = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-superspeed-endpoint-companion.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_superspeed_endpoint_companion = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-audio-midi-class.out'), 'r', encoding='utf-8') as f:
        generic_lsusb_audio_midi_class = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsusb.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsusb_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsusb-v.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsusb_v_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/lsusb-v-single.json'), 'r', encoding='utf-8') as f:
        centos_7_7_lsusb_v_single_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-test-attributes.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_test_attributes_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-test-attributes2.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_test_attributes2_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-device-qualifier.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_devicez_qualifier_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-binary-object-store.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_binary_object_store_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-extra-hub-port-status-info.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_extra_hub_port_status_info_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-cdc-mbim.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_cdc_mbim_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-superspeed-endpoint-companion.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_superspeed_endpoint_companion_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/lsusb-audio-midi-class.json'), 'r', encoding='utf-8') as f:
        generic_lsusb_audio_midi_class_json = json.loads(f.read())


    def test_lsusb_nodata(self):
        """
        Test 'lsusb' with no data
        """
        self.assertEqual(jc.parsers.lsusb.parse('', quiet=True), [])

    def test_lsusb_parse_error_generic(self):
        """
        Test 'lsusb' with -t option (should raise ParseError)
        """
        self.assertRaises(ParseError, jc.parsers.lsusb.parse, self.generic_lsusb_t, quiet=True)

    def test_lsusb_centos_7_7(self):
        """
        Test 'lsusb' on Centos 7.7
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.centos_7_7_lsusb, quiet=True), self.centos_7_7_lsusb_json)

    def test_lsusb_v_centos_7_7(self):
        """
        Test 'lsusb -v' on Centos 7.7
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.centos_7_7_lsusb_v, quiet=True), self.centos_7_7_lsusb_v_json)

    def test_lsusb_v_single_centos_7_7(self):
        """
        Test 'lsusb -v' with different hardware
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.centos_7_7_lsusb_v_single, quiet=True), self.centos_7_7_lsusb_v_single_json)

    def test_lsusb_test_attributes_generic(self):
        """
        Test 'lsusb -v' with stress test attributes
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_test_attributes, quiet=True), self.generic_lsusb_test_attributes_json)

    def test_lsusb_test_attributes2_generic(self):
        """
        Test 'lsusb -v' with stress test attributes 2
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_test_attributes2, quiet=True), self.generic_lsusb_test_attributes2_json)

    def test_lsusb_device_qualifier(self):
        """
        Test 'lsusb -v' with device qualifier section
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_device_qualifier, quiet=True), self.generic_lsusb_devicez_qualifier_json)

    def test_lsusb_binary_object_store(self):
        """
        Test 'lsusb -v' with binary object store section
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_binary_object_store, quiet=True), self.generic_lsusb_binary_object_store_json)

    def test_lsusb_extra_hub_port_status_info(self):
        """
        Test 'lsusb -v' with extra information in the hub port status section
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_extra_hub_port_status_info, quiet=True), self.generic_lsusb_extra_hub_port_status_info_json)

    def test_lsusb_cdc_mbim(self):
        """
        Test 'lsusb -v' with CDC MBIM and CDC MBIM Extended fields
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_cdc_mbim, quiet=True), self.generic_lsusb_cdc_mbim_json)

    def test_lsusb_superspeed_endpoint_companion(self):
        """
        Test 'lsusb -v' with a USB 3.x SuperSpeed Endpoint Companion descriptor
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_superspeed_endpoint_companion, quiet=True), self.generic_lsusb_superspeed_endpoint_companion_json)

    def test_lsusb_audio_midi_class(self):
        """
        Test 'lsusb -v' with Audio/MIDI class interface and endpoint descriptors
        (AudioControl, AudioStreaming, MIDIStreaming)
        """
        self.assertEqual(jc.parsers.lsusb.parse(self.generic_lsusb_audio_midi_class, quiet=True), self.generic_lsusb_audio_midi_class_json)

    def test_lsusb_hub_port_no_attributes(self):
        """
        Test 'lsusb -v' with a hub port that has all status bits off (e.g. no power)
        """
        data = '''Bus 001 Device 002: ID 1d6b:0002 Linux Foundation 2.0 root hub
Hub Descriptor:
  bLength               9
  nNbrPorts             3
 Hub Port Status:
   Port 1: 0000.0100 power
   Port 2: 0000.0000
   Port 3: 0000.0103 power enable connect
Device Status:     0x0001
  Self Powered
'''
        expected = {
            'Port 1': {'value': '0000.0100', 'attributes': ['power']},
            'Port 2': {'value': '0000.0000', 'attributes': []},
            'Port 3': {'value': '0000.0103', 'attributes': ['power', 'enable', 'connect']}
        }
        result = jc.parsers.lsusb.parse(data, quiet=True)
        self.assertEqual(result[0]['hub_descriptor']['hub_port_status'], expected)
        self.assertEqual(result[0]['device_status'], {'value': '0x0001', 'description': 'Self Powered'})

    def test_lsusb_line_separator(self):
        """
        Test 'lsusb' with a line-break character other than LF inside a field
        """
        data = 'Bus 002 Device 002: ID 0e0f:0003 VMware, Inc. Virtual Mouse\nDevice Descriptor:\n  bLength                18\n  iProduct                2 Mouse\x0cBus 009 Device 099: ID 046d:c31c Logitech, Inc. Keyboard K120\x0cDevice Descriptor:\n  iSerial                 0 \n'
        result = jc.parsers.lsusb.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['device'], '002')
        self.assertIn('iSerial', result[0]['device_descriptor'])
        self.assertEqual(result[0]['device_descriptor']['iProduct']['value'], '2')
        self.assertEqual(result[0]['device_descriptor']['iProduct']['description'], 'Mouse\x0cBus 009 Device 099: ID 046d:c31c Logitech, Inc. Keyboard K120\x0cDevice Descriptor:')


if __name__ == '__main__':
    unittest.main()
