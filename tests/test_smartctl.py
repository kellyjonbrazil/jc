import json
import os
import time
import unittest
import jc

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-ssd.out'), 'r', encoding='utf-8') as f:
        ata_ssd = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-hdd-errors-selftest.out'), 'r', encoding='utf-8') as f:
        ata_hdd = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--nvme.out'), 'r', encoding='utf-8') as f:
        nvme = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--scsi-sas.out'), 'r', encoding='utf-8') as f:
        scsi_sas = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-brief.out'), 'r', encoding='utf-8') as f:
        ata_brief = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-ssd.json'), 'r', encoding='utf-8') as f:
        ata_ssd_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-ssd-raw.json'), 'r', encoding='utf-8') as f:
        ata_ssd_raw_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-hdd-errors-selftest.json'), 'r', encoding='utf-8') as f:
        ata_hdd_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--nvme.json'), 'r', encoding='utf-8') as f:
        nvme_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--scsi-sas.json'), 'r', encoding='utf-8') as f:
        scsi_sas_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/smartctl--ata-brief.json'), 'r', encoding='utf-8') as f:
        ata_brief_json = json.loads(f.read())

    def test_smartctl_nodata(self):
        """
        Test 'smartctl' with no data and whitespace-only input
        """
        self.assertEqual(jc.parse('smartctl', '', quiet=True), {})
        self.assertEqual(jc.parse('smartctl', '   \n\t\n', quiet=True), {})

    def test_smartctl_ata_ssd(self):
        """
        Test 'smartctl -a' output for a SATA SSD (processed and raw)
        """
        self.assertEqual(jc.parse('smartctl', self.ata_ssd, quiet=True), self.ata_ssd_json)
        self.assertEqual(jc.parse('smartctl', self.ata_ssd, raw=True, quiet=True), self.ata_ssd_raw_json)

    def test_smartctl_ata_hdd_errors_selftest(self):
        """
        Test 'smartctl -a' output for a failing ATA HDD with error log and self-test entries
        """
        self.assertEqual(jc.parse('smartctl', self.ata_hdd, quiet=True), self.ata_hdd_json)

    def test_smartctl_nvme(self):
        """
        Test 'smartctl -a' output for an NVMe SSD including UTC timestamp and health log
        """
        self.assertEqual(jc.parse('smartctl', self.nvme, quiet=True), self.nvme_json)

    def test_smartctl_scsi_sas(self):
        """
        Test 'smartctl -a' output for a SAS/SCSI disk with error counter and self-test logs
        """
        self.assertEqual(jc.parse('smartctl', self.scsi_sas, quiet=True), self.scsi_sas_json)

    def test_smartctl_ata_brief(self):
        """
        Test 'smartctl -A -f brief' output with symbolic flags and missing thresholds
        """
        self.assertEqual(jc.parse('smartctl', self.ata_brief, quiet=True), self.ata_brief_json)

    def test_smartctl_subcommands(self):
        """
        Test partial smartctl outputs (-i, -H, -l selftest, -l error)
        """
        info_only = (
            'smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.0] (local build)\n'
            '=== START OF INFORMATION SECTION ===\n'
            'Device Model:     WDC WD40EFRX-68WT0N0\n'
            'Device is:        Not in smartctl database\n'
            'SMART support is: Unavailable - device lacks SMART capability.\n'
            'SMART support is: Disabled\n'
        )
        res_info = jc.parse('smartctl', info_only, quiet=True)
        self.assertEqual(res_info['device_model'], 'WDC WD40EFRX-68WT0N0')
        self.assertFalse(res_info['in_smartctl_database'])
        self.assertFalse(res_info['smart_support_available'])
        self.assertFalse(res_info['smart_support_enabled'])

        health_only = (
            '=== START OF READ SMART DATA SECTION ===\n'
            'SMART overall-health self-assessment test result: PASSED\n'
        )
        res_health = jc.parse('smartctl', health_only, quiet=True)
        self.assertEqual(res_health['smart_overall_health'], 'PASSED')
        self.assertTrue(res_health['smart_status_passed'])

        nvme_err = (
            'Error Information (NVMe Log 0x01, 16 of 64 entries)\n'
            'Num   ErrCount  SQId   CmdId  Status  PELoc          LBA  NSID    VS\n'
            '  0          1     0  0x001c  0x4004  0x028            0     0     -\n'
        )
        res_nvme_err = jc.parse('smartctl', nvme_err, quiet=True)
        self.assertEqual(len(res_nvme_err['nvme_error_log']), 1)
        self.assertEqual(res_nvme_err['nvme_error_log'][0]['lba'], 0)

    def test_smartctl_marginal_attributes_no_duplicate(self):
        """
        Test that marginal attributes warning before full table does not duplicate rows
        """
        data = (
            '=== START OF READ SMART DATA SECTION ===\n'
            'SMART overall-health self-assessment test result: PASSED\n'
            'Please note the following marginal Attributes:\n'
            'ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE\n'
            '  5 Reallocated_Sector_Ct   0x0033   010   010   010    Pre-fail  Always   In_the_past 12\n'
            '\n'
            'Vendor Specific SMART Attributes with Thresholds:\n'
            'ID# ATTRIBUTE_NAME          FLAG     VALUE WORST THRESH TYPE      UPDATED  WHEN_FAILED RAW_VALUE\n'
            '  5 Reallocated_Sector_Ct   0x0033   010   010   010    Pre-fail  Always   In_the_past 12\n'
            '  9 Power_On_Hours          0x0032   099   099   000    Old_age   Always       -       500\n'
        )
        res = jc.parse('smartctl', data, quiet=True)
        self.assertEqual([a['id'] for a in res['attributes']], [5, 9])
        self.assertNotIn('please_note_the_following_marginal_attributes', res)

    def test_smartctl_crlf_and_malformed_lines(self):
        """
        Test CRLF line endings, permission denied message, and truncated rows
        """
        crlf_data = self.ata_brief.replace('\n', '\r\n')
        self.assertEqual(jc.parse('smartctl', crlf_data, quiet=True), self.ata_brief_json)

        denied = (
            'smartctl 7.4 2023-08-01 r5530 [x86_64-linux-6.8.0] (local build)\n'
            'Copyright (C) 2002-23, Bruce Allen, Christian Franke, www.smartmontools.org\n'
            '\n'
            'Smartctl open device: /dev/sda failed: Permission denied\n'
        )
        res = jc.parse('smartctl', denied, quiet=True)
        self.assertEqual(res['smartctl_version'], '7.4')
        self.assertNotIn('smartctl_open_device', res)

        truncated = (
            '=== START OF READ SMART DATA SECTION ===\n'
            'ID# ATTRIBUTE_NAME FLAG VALUE WORST THRESH TYPE UPDATED WHEN_FAILED RAW_VALUE\n'
            '  1 Short_Truncated\n'
            'SMART Self-test log structure revision number 1\n'
            '# 1 Truncated\n'
        )
        res_trunc = jc.parse('smartctl', truncated, quiet=True)
        self.assertEqual(res_trunc['attributes'], [])
        self.assertEqual(res_trunc['self_test_log'], [])

    def test_smartctl_no_redos_long_lines(self):
        """
        Test that long repetitive whitespace lines parse in linear time
        """
        spaces = ' ' * 50000
        data = (
            f'smartctl 7.4{spaces}bad\n'
            '=== START OF INFORMATION SECTION ===\n'
            f'Local Time is: {spaces}2023 UTC\n'
            '=== START OF READ SMART DATA SECTION ===\n'
            'SMART Self-test log structure revision number 1\n'
            f'# 1 Short offline{spaces}00% 10 -\n'
        )
        start = time.monotonic()
        jc.parse('smartctl', data, quiet=True)
        elapsed = time.monotonic() - start
        self.assertLess(elapsed, 0.5)


if __name__ == '__main__':
    unittest.main()
