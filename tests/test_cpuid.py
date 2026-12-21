import os
import sys
import unittest
sys.path.append(os.getcwd())
from tests import utils_for_test as test_utils
sys.path.pop()
import jc
from jc.cli import JcCli
from jc.exceptions import ParseError
import jc.parsers.cpuid


THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    def test_cpuid_nodata(self):
        """
        Test 'cpuid' with no data and whitespace-only data
        """
        test_utils.run_no_data(self, __file__, [])
        self.assertEqual(jc.parse('cpuid', '   \n\n', quiet=True), [])
        self.assertEqual(jc.parse('cpuid', '   \n\n', raw=True, quiet=True), [])

    def test_cpuid_all_fixtures(self):
        """
        Test 'cpuid' with real hardware fixtures
        """
        test_utils.run_all_fixtures(self, __file__)

    def test_cpuid_fixture_highlights(self):
        """
        Verify key parsed fields across Intel, multi-CPU Hyper-V, and AMD fixtures
        """
        with open(os.path.join(THIS_DIR, 'fixtures/generic/cpuid--intel-skylake.out'), 'r', encoding='utf-8') as f:
            skylake, = jc.parse('cpuid', f.read(), quiet=True)
        self.assertEqual(skylake['cpu'], 0)
        self.assertEqual(skylake['vendor_id'], 'GenuineIntel')
        self.assertEqual(skylake['codename'], 'Skylake-H R0')
        self.assertEqual(skylake['uarch'], 'Skylake')
        self.assertEqual(skylake['uarch_family'], 'Skylake')
        self.assertEqual(skylake['process'], '14nm')
        leaf2 = next(s for s in skylake['sections'] if s['leaf'] == '2')
        self.assertEqual(leaf2['descriptors'][0]['code'], '0x63')
        leaf4 = next(s for s in skylake['sections'] if s['leaf'] == '4')
        self.assertEqual(leaf4['items'][0]['type'], 'cache')
        self.assertEqual(leaf4['items'][0]['id'], 0)
        self.assertEqual(leaf4['items'][0]['size_synth'], 32768)
        self.assertEqual(len(skylake['raw_leaves']), 2)

        with open(os.path.join(THIS_DIR, 'fixtures/generic/cpuid--intel-alder-lake.out'), 'r', encoding='utf-8') as f:
            alder, = jc.parse('cpuid', f.read(), quiet=True)
        self.assertIsNone(alder['cpu'])
        self.assertEqual(alder['codename'], 'Alder Lake-S')
        self.assertEqual(alder['uarch'], 'Golden Cove')
        self.assertIsNone(alder['uarch_family'])
        self.assertEqual(alder['process'], '10nm')
        self.assertEqual(alder['apic_widths_synth'], {'core_width': 7, 'smt_width': 1})
        self.assertEqual(alder['apic_synth'], {'pkg_id': 0, 'core_id': 0, 'smt_id': 0})
        leaf9 = next(s for s in alder['sections'] if s['leaf'] == '9')
        self.assertEqual(leaf9['values']['platform_dca_cap_msr_bits'], 0)
        leaf15 = next(s for s in alder['sections'] if s['leaf'] == '0x15')
        self.assertEqual(leaf15['values']['tsc_clock_ratio'], '188/2')
        self.assertEqual(leaf15['values']['nominal_core_crystal_clock'], '38400000 Hz')

        with open(os.path.join(THIS_DIR, 'fixtures/generic/cpuid--intel-broadwell-hyperv.out'), 'r', encoding='utf-8') as f:
            broadwell = jc.parse('cpuid', f.read(), quiet=True)
        self.assertEqual([c['cpu'] for c in broadwell], [0, 1])
        self.assertEqual(broadwell[0]['codename'], 'Broadwell-E / Broadwell-EX B0')
        self.assertEqual(broadwell[0]['uarch'], 'Broadwell')
        self.assertEqual(broadwell[0]['uarch_family'], 'Haswell')
        self.assertEqual(broadwell[0]['process'], '14nm')
        self.assertEqual(broadwell[0]['hypervisor_id'], 'Microsoft Hv')
        self.assertEqual(
            broadwell[0]['hypervisor_ids'],
            {'0x40000000': 'Microsoft Hv', '0x40000100': ''}
        )
        hv_neutral = next(s for s in broadwell[0]['sections'] if s['leaf'] == '0x40000002')
        self.assertEqual(hv_neutral['values']['version'], '10.0')
        self.assertEqual(hv_neutral['values']['build'], 20348)

        with open(os.path.join(THIS_DIR, 'fixtures/generic/cpuid--amd-ryzen.out'), 'r', encoding='utf-8') as f:
            ryzen, = jc.parse('cpuid', f.read(), quiet=True)
        self.assertEqual(ryzen['cpu'], 0)
        self.assertEqual(ryzen['vendor_id'], 'AuthenticAMD')
        self.assertEqual(ryzen['multi_processing_synth'], 'multi-core (c=16)')
        self.assertEqual(ryzen['codename'], 'Summit Ridge B1')
        self.assertEqual(ryzen['uarch'], 'Zen')
        self.assertIsNone(ryzen['uarch_family'])
        self.assertEqual(ryzen['process'], '14nm')

    def test_cpuid_raw(self):
        """
        Test raw mode preserves unparsed string values and omits derived fields
        """
        with open(os.path.join(THIS_DIR, 'fixtures/generic/cpuid--intel-alder-lake.out'), 'r', encoding='utf-8') as f:
            alder_raw, = jc.parsers.cpuid.parse(f.read(), raw=True, quiet=True)

        self.assertIsNone(alder_raw['cpu'])
        self.assertEqual(alder_raw['apic_widths_synth'], {'core_width': '7', 'smt_width': '1'})
        self.assertEqual(alder_raw['apic_synth'], {'pkg_id': '0', 'core_id': '0', 'smt_id': '0'})
        ver_sec = alder_raw['sections'][0]
        self.assertEqual(ver_sec['values']['family'], '0x6 (6)')
        self.assertEqual(ver_sec['values']['model_synth'], '0x97 (151)')
        feat_sec = next(s for s in alder_raw['sections'] if s['leaf'] == '1/edx')
        self.assertEqual(feat_sec['values']['x87_fpu_on_chip'], 'true')
        leaf4_sec = next(s for s in alder_raw['sections'] if s['leaf'] == '4')
        self.assertEqual(leaf4_sec['items'][0]['id'], '0')
        self.assertEqual(leaf4_sec['items'][0]['size_synth'], '49152 (48 KB)')
        for derived_key in ('codename', 'uarch', 'uarch_family', 'process', 'hypervisor_id'):
            self.assertNotIn(derived_key, alder_raw)

        with open(os.path.join(THIS_DIR, 'fixtures/generic/cpuid--intel-broadwell-hyperv.out'), 'r', encoding='utf-8') as f:
            broadwell_raw = jc.parsers.cpuid.parse(f.read(), raw=True, quiet=True)
        self.assertEqual(broadwell_raw[0]['cpu'], '0')
        self.assertEqual(
            broadwell_raw[0]['hypervisor_ids']['0x40000100'],
            '\\0\\0\\0\\0\\0\\0\\0\\0\\0\\0\\0\\0'
        )
        self.assertNotIn('hypervisor_id', broadwell_raw[0])

        padded_brand = (
            'CPU 0:\n'
            '   brand = "AMD Ryzen 5 1600 Six-Core Processor             "\n'
        )
        ryzen_raw, = jc.parsers.cpuid.parse(padded_brand, raw=True, quiet=True)
        self.assertEqual(ryzen_raw['brand'], 'AMD Ryzen 5 1600 Six-Core Processor             ')
        ryzen_proc, = jc.parsers.cpuid.parse(padded_brand, quiet=True)
        self.assertEqual(ryzen_proc['brand'], 'AMD Ryzen 5 1600 Six-Core Processor')

    def test_cpuid_codename_and_uarch_variants(self):
        """
        Test codename/uarch extraction across Intel/AMD generations, -S mode, KVM, and empty middle sections
        """
        cases = [
            (
                'CPU 0:\n'
                '   (uarch synth) = Intel Sandy Bridge, 32nm\n'
                '   (synth) = Intel Core i5-2400/i7-2600 (Sandy Bridge D2), 32nm\n',
                'Sandy Bridge D2', 'Sandy Bridge', None, '32nm'
            ),
            (
                'CPU 0:\n'
                '   (uarch synth) = Intel Ivy Bridge {shrink of Sandy Bridge}, 22nm\n'
                '   (synth) = Intel Core (Ivy Bridge E1/L1/N0/P0) {shrink of Sandy Bridge}, 22nm\n',
                'Ivy Bridge E1/L1/N0/P0', 'Ivy Bridge', 'shrink of Sandy Bridge', '22nm'
            ),
            (
                'CPU 0:\n'
                '   (synth) = Intel Core (Ivy Bridge) {shrink of Sandy Bridge}, 22nm\n',
                'Ivy Bridge', None, 'shrink of Sandy Bridge', '22nm'
            ),
            (
                'CPU 0:\n'
                '   (uarch synth) = Intel Haswell, 22nm\n'
                '   (synth) = Intel Core (Haswell C0), 22nm\n',
                'Haswell C0', 'Haswell', None, '22nm'
            ),
            (
                'CPU 0:\n'
                '   (uarch synth) = Intel Golden Cove, 10nm\n'
                '   (synth) = Intel Core (12th Gen) (Alder Lake-P) (pre-production) [Golden Cove], 10nm\n',
                'Alder Lake-P', 'Golden Cove', None, '10nm'
            ),
            (
                'CPU 0:\n'
                '   (uarch synth) = Intel Lion Cove/Skymont, 3nm\n'
                '   (synth) = Intel Core (Core Ultra 2xxV) (Lunar Lake-MX) (B0/B1) [Lion Cove/Skymont], 3nm\n',
                'Lunar Lake-MX', 'Lion Cove/Skymont', None, '3nm'
            ),
        ]

        for sample, exp_code, exp_uarch, exp_fam, exp_proc in cases:
            with self.subTest(codename=exp_code, uarch=exp_uarch):
                cpu, = jc.parse('cpuid', sample, quiet=True)
                self.assertEqual(cpu['codename'], exp_code)
                self.assertEqual(cpu['uarch'], exp_uarch)
                self.assertEqual(cpu['uarch_family'], exp_fam)
                self.assertEqual(cpu['process'], exp_proc)

        simple_only = (
            'CPU 0:\n'
            '   version information (1/eax):\n'
            '      family         = 0xf (15)\n'
            '      (simple synth) = AMD Ryzen (Matisse B0) [Zen 2], 7nm\n'
            '   cache and TLB information (2):\n'
            '   processor serial number = 0087-0F10-0000-0000-0000-0000\n'
            '   hypervisor_id (0x40000000) = "KVMKVMKVM\\0\\0\\0"\n'
            '   SVM Secure Virtual Machine (0x8000000a):\n'
            '      NASID: number of address space identifiers = 0x8000 (32768):\n'
            '   Cache Properties (0x8000001d):\n'
            '      --- cache 0 ---\n'
            '      (synth size) = 32768 (32 KB)\n'
            '      ratio        = 2.5\n'
            '   extended APIC ID = 10\n'
        )
        zen2, = jc.parse('cpuid', simple_only, quiet=True)
        self.assertEqual(zen2['codename'], 'Matisse B0')
        self.assertEqual(zen2['uarch'], 'Zen 2')
        self.assertIsNone(zen2['uarch_family'])
        self.assertEqual(zen2['process'], '7nm')
        self.assertEqual(zen2['hypervisor_id'], 'KVMKVMKVM')
        self.assertEqual(zen2['extended_apic_id'], 10)
        leaf2 = next(s for s in zen2['sections'] if s['leaf'] == '2')
        self.assertIsNone(leaf2['values'])
        svm = next(s for s in zen2['sections'] if s['leaf'] == '0x8000000a')
        self.assertEqual(svm['values']['nasid_number_of_address_space_identifiers'], 32768)
        cache_props = next(s for s in zen2['sections'] if s['leaf'] == '0x8000001d')
        self.assertEqual(cache_props['items'][0]['synth_size'], 32768)
        self.assertEqual(cache_props['items'][0]['ratio'], 2.5)

    def test_cpuid_raw_hex_modes(self):
        """
        Test 'cpuid -r' modern, VIA eax-only, and legacy raw register dumps
        """
        raw_dump = (
            'CPU 0:\n'
            '   0x00000000 0x00: eax=0x00000020 ebx=0x756e6547 ecx=0x6c65746e edx=0x49656e69\n'
            '   0xc0000001 0x00: eax=0x00000000\n'
            '   0x80000000: eax=0x80000008 ebx=0x00000000 ecx=0x00000000 edx=0x00000000\n'
        )
        cpu, = jc.parse('cpuid', raw_dump, quiet=True)
        self.assertEqual(cpu['cpu'], 0)
        self.assertIsNone(cpu['codename'])
        self.assertIsNone(cpu['uarch'])
        self.assertEqual(
            cpu['raw_leaves'],
            [
                {
                    'leaf': '0x00000000',
                    'subleaf': '0x00',
                    'eax': '0x00000020',
                    'ebx': '0x756e6547',
                    'ecx': '0x6c65746e',
                    'edx': '0x49656e69',
                },
                {
                    'leaf': '0xc0000001',
                    'subleaf': '0x00',
                    'eax': '0x00000000',
                    'ebx': None,
                    'ecx': None,
                    'edx': None,
                },
                {
                    'leaf': '0x80000000',
                    'subleaf': None,
                    'eax': '0x80000008',
                    'ebx': '0x00000000',
                    'ecx': '0x00000000',
                    'edx': '0x00000000',
                },
            ]
        )

    def test_cpuid_line_splitting_and_crlf(self):
        """
        Test CRLF line endings and preservation of non-ASCII spaces and lone CR in values
        """
        data = (
            'CPU 0:\r\n'
            '   vendor_id = "GenuineIntel"\r\n'
            '   brand = "Custom\u00a0CPU\rModel\u2028X"\r\n'
        )
        cpu, = jc.parse('cpuid', data, quiet=True)
        self.assertEqual(cpu['vendor_id'], 'GenuineIntel')
        self.assertEqual(cpu['brand'], 'Custom\u00a0CPU\rModel\u2028X')

    def test_cpuid_truncated_and_malformed_raises_parse_error(self):
        """
        Test cut-short, truncated, and non-cpuid inputs raise ParseError cleanly
        """
        bad_inputs = [
            'Linux host 6.1.0 x86_64\n',
            'cpuid version 20260503\n',
            'CPU 0\n',
            'CPU -1:\n',
            '   vendor_id = "GenuineIntel"\n',
            'CPU 0:\n',
            'CPU:\n',
            'CPU 0:\n   vendor_id = "GenuineIntel"\nCPU 1:\n',
            'CPU 0:\n   vendor_id = "GenuineIntel"\n   version information (1/eax):\n',
            'CPU 0:\n   version information (1/eax:\n',
            'CPU 0:\n   vendor_id\n',
            'CPU 0:\n   version information (1/eax):\n      processor type\n',
            'CPU 0:\n   version information (1/eax):\n      family = \n',
            'CPU 0:\n   vendor_id = "GenuineIn\n',
            'CPU 0:\n   brand = "\n',
            'CPU 0:\n   version information (1/eax):\n      family = 0x6 (6\n',
            'CPU 0:\n   (synth) = Intel Atom (Alder Lake-S) [Golden\n',
            'CPU 0:\n   (uarch synth) = Intel Skylake {Skylake\n',
            'CPU 0:\n   deterministic cache parameters (4):\n      --- cache 0\n',
            'CPU 0:\n   deterministic cache parameters (4):\n      --- cache 0 ---\n',
            'CPU 0:\n   0x00000000 0x00: eax=0x00000020 ebx=0x756e\n',
            'CPU 0:\n   (APIC synth):\n',
            'CPU 0:\n   (APIC synth): PKG_ID=\n',
            'CPU 0:\n   cache and TLB information (2):\n      0x63:\n',
            'CPU 0:\n  vendor_id = "GenuineIntel"\n',
        ]

        for sample in bad_inputs:
            with self.subTest(sample=sample):
                with self.assertRaises(ParseError):
                    jc.parse('cpuid', sample, quiet=True)
                with self.assertRaises(ParseError):
                    jc.parse('cpuid', sample, raw=True, quiet=True)

    def test_cpuid_cli_magic_command(self):
        """
        Test magic syntax maps 'cpuid' invocations to --cpuid
        """
        commands = {
            'jc cpuid': ('--cpuid', [], ['cpuid']),
            'jc -p cpuid -1': ('--cpuid', ['p'], ['cpuid', '-1']),
            'jc -pr cpuid -l 1 -S': ('--cpuid', ['p', 'r'], ['cpuid', '-l', '1', '-S']),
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
