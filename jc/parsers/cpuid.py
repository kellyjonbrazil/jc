r"""jc - JSON Convert `cpuid` command output parser

Supports standard `cpuid` output, single-CPU mode (`cpuid -1`), leaf
filtering (`cpuid -l`), simple synth mode (`cpuid -S`), and raw hex mode
(`cpuid -r`).

Usage (cli):

    $ cpuid | jc --cpuid

or

    $ jc cpuid

Usage (module):

    import jc
    result = jc.parse('cpuid', cpuid_command_output)

Schema:

    [
      {
        "cpu":                              integer/null,
        "vendor_id":                        string,
        "brand":                            string,
        "brand_id":                         string,
        "processor_serial_number":          string,
        "extended_apic_id":                 integer,
        "synth":                            string,
        "uarch_synth":                      string,
        "override_brand_synth":             string,
        "codename":                         string/null,
        "uarch":                            string/null,
        "uarch_family":                     string/null,
        "process":                          string/null,
        "multi_processing_synth":           string,
        "multi_processing_method":          string,
        "apic_widths_synth": {
          "<key>":                          integer
        },
        "apic_synth": {
          "<key>":                          integer
        },
        "hypervisor_id":                    string/null,
        "hypervisor_ids": {
          "<leaf>":                         string
        },
        "sections": [
          {
            "name":                         string,
            "leaf":                         string/null,
            "values": {
              "<key>":                      string/integer/float/boolean
            },
            "items": [
              {
                "type":                     string,
                "id":                       integer,
                "<key>":                    string/integer/float/boolean
              }
            ],
            "descriptors": [
              {
                "code":                     string,
                "descriptions": [
                                            string
                ]
              }
            ]
          }
        ],
        "raw_leaves": [
          {
            "leaf":                         string,
            "subleaf":                      string/null,
            "eax":                          string,
            "ebx":                          string/null,
            "ecx":                          string/null,
            "edx":                          string/null
          }
        ]
      }
    ]

Examples:

    $ cpuid -1 | jc --cpuid -p
    [
      {
        "cpu": null,
        "vendor_id": "GenuineIntel",
        "brand_id": "0x00 (0): unknown",
        "processor_serial_number": "0009-0672-0000-0000-0000-0000",
        "brand": "12th Gen Intel(R) Core(TM) i7-12700K",
        "multi_processing_synth": "multi-core (c=20), hyper-threaded (t=2)",
        "multi_processing_method": "Intel leaf 0x1f",
        "apic_widths_synth": {
          "core_width": 7,
          "smt_width": 1
        },
        "apic_synth": {
          "pkg_id": 0,
          "core_id": 0,
          "smt_id": 0
        },
        "uarch_synth": "Intel Golden Cove, 10nm",
        "synth": "Intel Atom (Alder Lake-S) [Golden Cove], 10nm",
        "codename": "Alder Lake-S",
        "uarch": "Golden Cove",
        "uarch_family": null,
        "process": "10nm",
        "sections": [
          {
            "name": "version information",
            "leaf": "1/eax",
            "values": {
              "processor_type": "primary processor (0)",
              "family": 6,
              "model": 7,
              "stepping_id": 2,
              "extended_family": 0,
              "extended_model": 9,
              "family_synth": 6,
              "model_synth": 151,
              "simple_synth": "Intel Atom (Alder Lake-S) [Golden Cove], 10nm"
            }
          }
        ]
      }
    ]

    $ cpuid -1 | jc --cpuid -p -r
    [
      {
        "cpu": null,
        "vendor_id": "GenuineIntel",
        "brand_id": "0x00 (0): unknown",
        "processor_serial_number": "0009-0672-0000-0000-0000-0000",
        "brand": "12th Gen Intel(R) Core(TM) i7-12700K",
        "multi_processing_synth": "multi-core (c=20), hyper-threaded (t=2)",
        "multi_processing_method": "Intel leaf 0x1f",
        "apic_widths_synth": {
          "core_width": "7",
          "smt_width": "1"
        },
        "apic_synth": {
          "pkg_id": "0",
          "core_id": "0",
          "smt_id": "0"
        },
        "uarch_synth": "Intel Golden Cove, 10nm",
        "synth": "Intel Atom (Alder Lake-S) [Golden Cove], 10nm",
        "sections": [
          {
            "name": "version information",
            "leaf": "1/eax",
            "values": {
              "processor_type": "primary processor (0)",
              "family": "0x6 (6)",
              "model": "0x7 (7)",
              "stepping_id": "0x2 (2)",
              "extended_family": "0x0 (0)",
              "extended_model": "0x9 (9)",
              "family_synth": "0x6 (6)",
              "model_synth": "0x97 (151)",
              "simple_synth": "Intel Atom (Alder Lake-S) [Golden Cove], 10nm"
            }
          }
        ]
      }
    ]
"""
import re
from typing import Any, Dict, List, Optional, Tuple, Union
from jc.jc_types import JSONDictType
from jc.exceptions import ParseError
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`cpuid` command parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['linux', 'freebsd']
    magic_commands = ['cpuid']
    tags = ['command']


__version__ = info.version


_CPU_HEADER_RE = re.compile(r'CPU(?: ([0-9]+))?:')
_RAW_LEAF_FULL_RE = re.compile(
    r'(0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+): '
    r'eax=(0x[0-9a-fA-F]{8}) ebx=(0x[0-9a-fA-F]{8}) '
    r'ecx=(0x[0-9a-fA-F]{8}) edx=(0x[0-9a-fA-F]{8})'
)
_RAW_LEAF_EAX_ONLY_RE = re.compile(
    r'(0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+): eax=(0x[0-9a-fA-F]{8})'
)
_RAW_LEAF_LEGACY_RE = re.compile(
    r'(0x[0-9a-fA-F]+): '
    r'eax=(0x[0-9a-fA-F]{8}) ebx=(0x[0-9a-fA-F]{8}) '
    r'ecx=(0x[0-9a-fA-F]{8}) edx=(0x[0-9a-fA-F]{8})'
)
_SECTION_LEAF_RE = re.compile(
    r'^(.*?) \((0x[0-9a-fA-F]+(?:/[0-9a-zA-Z]+)?|[0-9]+(?:/[0-9a-zA-Z]+)?)\)$'
)
_SIX_SPACE_SECTION_RE = re.compile(
    r'[A-Za-z0-9].*\((?:0x[0-9a-fA-F]+|[0-9]+)(?:/[0-9a-zA-Z]+)?\):'
)
_SUBITEM_HEADER_RE = re.compile(r'--- ([a-z]+) ([0-9]+) ---')
_LEAF2_DESC_RE = re.compile(r'(0x[0-9a-fA-F]{2}): (.+)')
_APIC_TOKEN_RE = re.compile(r'([A-Za-z0-9_]+)=([0-9]+)')
_HYPERVISOR_ID_KEY_RE = re.compile(r'hypervisor_id \((0x[0-9a-fA-F]+)\)')

_HEX_DEC_RE = re.compile(r'0x[0-9a-fA-F]+ \((-?[0-9]+)\)')
_DEC_HEX_RE = re.compile(r'(-?[0-9]+) \(0x[0-9a-fA-F]+\)')
_SIZE_SYNTH_RE = re.compile(r'([0-9]+) \([0-9]+(?:\.[0-9]+)? [KMGT]?B\)')
_INT_RE = re.compile(r'-?(?:0|[1-9][0-9]*)')
_FLOAT_RE = re.compile(r'-?(?:0|[1-9][0-9]*)\.[0-9]+')

_UARCH_VENDORS = frozenset({
    'Intel', 'Montage', 'AMD', 'Cyrix', 'Zhaoxin', 'VIA', 'Transmeta',
    'UMC', 'NexGen', 'Rise', 'SiS', 'NSC', 'Vortex', 'RDC', 'Hygon'
})
_NON_CODENAME_PARENS = frozenset({
    'unknown type', 'unknown model', 'pre-production',
    'LV', 'ULV', 'Mobile M', 'Mobile U/Y', 'Mobile H', 'Desktop R'
})
_NON_CODENAME_RE = re.compile(
    r'(?:[0-9]+(?:st|nd|rd|th) Gen|Core Ultra [0-9]+xx[A-Z]*|[cmse]?[A-Z][0-9](?:/[cmse]?[A-Z][0-9])*)'
)
_BRACE_RE = re.compile(r' \{([^{}]+)\}')
_BRACKET_RE = re.compile(r' \[([^\[\]]+)\]')
_PAREN_RE = re.compile(r'\(([^()]+)\)')

_STRING_ONLY_KEYS = frozenset({
    'vendor_id', 'brand', 'brand_id', 'processor_serial_number',
    'synth', 'uarch_synth', 'override_brand_synth', 'simple_synth',
    'multi_processing_synth', 'multi_processing_method',
    'transmeta_information', 'tdx_guest_id',
    'hypervisor_synthetic_debugger_id',
    'hypervisor_synthetic_debugger_interface',
    'soc_brand', 'version'
})


def _normalize_key(raw_key: str) -> str:
    key = jc.utils.normalize_key(raw_key).lstrip('_')
    if not key:
        raise ParseError(f'Invalid field name in cpuid output: {raw_key!r}')
    return key


def _check_balanced(val: str, line: str) -> None:
    if (
        val.count('(') != val.count(')')
        or val.count('[') != val.count(']')
        or val.count('{') != val.count('}')
    ):
        raise ParseError(f'Truncated or unbalanced value in cpuid output: {line}')


def _parse_raw_value(raw_val: str, line: str) -> str:
    trimmed = raw_val.rstrip(' ')
    if not trimmed:
        raise ParseError(f'Missing value in cpuid output: {line}')

    if trimmed.startswith('"'):
        if len(trimmed) < 2 or not trimmed.endswith('"'):
            raise ParseError(f'Unterminated quoted value in cpuid output: {line}')
        return trimmed[1:-1]

    if trimmed.endswith('):'):
        trimmed = trimmed[:-1]

    _check_balanced(trimmed, line)
    return trimmed


def _parse_apic_kv(rhs: str, line: str) -> Dict[str, str]:
    cleaned = rhs.strip(' ')
    if not cleaned:
        raise ParseError(f'Missing APIC synth fields in cpuid output: {line}')

    result: Dict[str, str] = {}
    for token in cleaned.split(' '):
        if not token:
            continue
        match = _APIC_TOKEN_RE.fullmatch(token)
        if not match:
            raise ParseError(f'Invalid APIC synth field in cpuid output: {line}')
        result[_normalize_key(match.group(1))] = match.group(2)

    if not result:
        raise ParseError(f'Missing APIC synth fields in cpuid output: {line}')
    return result


def _parse_section_header(header_line: str, line: str) -> Dict[str, Any]:
    header = header_line[:-1].strip(' ')
    if not header:
        raise ParseError(f'Empty section header in cpuid output: {line}')
    _check_balanced(header, line)

    if header.startswith('(') and header.endswith(')') and ' (' not in header:
        return {'name': header[1:-1], 'leaf': None}

    match = _SECTION_LEAF_RE.match(header)
    if match:
        return {'name': match.group(1), 'leaf': match.group(2)}

    return {'name': header, 'leaf': None}


def _convert_value(key: str, val: str) -> Union[str, int, float, bool]:
    if key in _STRING_ONLY_KEYS:
        return val

    if val == 'true':
        return True
    if val == 'false':
        return False

    match = _HEX_DEC_RE.fullmatch(val)
    if match:
        return int(match.group(1))

    match = _DEC_HEX_RE.fullmatch(val)
    if match:
        return int(match.group(1))

    if key in ('size_synth', 'synth_size'):
        match = _SIZE_SYNTH_RE.fullmatch(val)
        if match:
            return int(match.group(1))

    if _INT_RE.fullmatch(val):
        return int(val)

    if _FLOAT_RE.fullmatch(val):
        return float(val)

    return val


def _extract_arch_fields(
    entry: Dict[str, Any]
) -> Tuple[Optional[str], Optional[str], Optional[str], Optional[str]]:
    uarch: Optional[str] = None
    uarch_family: Optional[str] = None
    process: Optional[str] = None
    codename: Optional[str] = None

    uarch_synth = entry.get('uarch_synth')
    if isinstance(uarch_synth, str) and uarch_synth:
        rest = uarch_synth
        fam_match = _BRACE_RE.search(rest)
        if fam_match:
            uarch_family = fam_match.group(1)
            rest = rest[:fam_match.start()] + rest[fam_match.end():]

        if ', ' in rest:
            head, proc_str = rest.split(', ', 1)
            process = proc_str or None
        else:
            head = rest

        head = head.strip(' ')
        for vendor in _UARCH_VENDORS:
            if head == vendor:
                head = ''
                break
            if head.startswith(vendor + ' '):
                head = head[len(vendor) + 1:].strip(' ')
                break
        if head:
            uarch = head

    synth_source = entry.get('synth')
    if not isinstance(synth_source, str) or not synth_source:
        for sec in entry.get('sections', []):
            if sec.get('leaf') in ('1/eax', '0x80000001/eax') and isinstance(sec.get('values'), dict):
                candidate = sec['values'].get('simple_synth')
                if isinstance(candidate, str) and candidate:
                    synth_source = candidate
                    break

    if isinstance(synth_source, str) and synth_source:
        rest = synth_source
        fam_match = _BRACE_RE.search(rest)
        if fam_match:
            if uarch_family is None:
                uarch_family = fam_match.group(1)
            rest = rest[:fam_match.start()] + rest[fam_match.end():]

        uarch_match = _BRACKET_RE.search(rest)
        if uarch_match:
            if uarch is None:
                uarch = uarch_match.group(1)
            rest = rest[:uarch_match.start()] + rest[uarch_match.end():]

        found_codenames: List[str] = []
        for paren in _PAREN_RE.findall(rest):
            if paren in _NON_CODENAME_PARENS or _NON_CODENAME_RE.fullmatch(paren):
                continue
            if paren not in found_codenames:
                found_codenames.append(paren)
        if found_codenames:
            codename = ' / '.join(found_codenames)

        if process is None and ', ' in rest:
            _, proc_tail = rest.split(', ', 1)
            if proc_tail:
                process = proc_tail.strip(' ')

    if uarch is None and uarch_family is not None:
        if not uarch_family.startswith(('shrink of ', 'optim of ', 'backport of ')):
            uarch = uarch_family

    return codename, uarch, uarch_family, process


def _process(proc_data: List[JSONDictType]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for entry in proc_data:
        if entry['cpu'] is not None:
            entry['cpu'] = int(entry['cpu'])

        if 'brand' in entry and isinstance(entry['brand'], str):
            entry['brand'] = entry['brand'].rstrip(' ')

        for key in list(entry.keys()):
            if key in ('cpu', 'sections', 'raw_leaves', 'apic_widths_synth', 'apic_synth', 'hypervisor_ids'):
                continue
            if isinstance(entry[key], str):
                entry[key] = _convert_value(key, entry[key])

        for apic_key in ('apic_widths_synth', 'apic_synth'):
            if apic_key in entry:
                entry[apic_key] = {
                    k: int(v) for k, v in entry[apic_key].items()
                }

        if 'hypervisor_ids' in entry:
            cleaned_ids: Dict[str, str] = {}
            primary_hv: Optional[str] = None
            for leaf, hv_val in entry['hypervisor_ids'].items():
                cleaned = re.sub(r'(?:\\0)+$', '', hv_val)
                cleaned_ids[leaf] = cleaned
                if cleaned and primary_hv is None:
                    primary_hv = cleaned
            entry['hypervisor_ids'] = cleaned_ids
            entry['hypervisor_id'] = primary_hv

        if 'sections' in entry:
            for sec in entry['sections']:
                if isinstance(sec.get('values'), dict):
                    sec['values'] = {
                        k: _convert_value(k, v) for k, v in sec['values'].items()
                    }
                if 'items' in sec:
                    for item in sec['items']:
                        for k, v in list(item.items()):
                            if k == 'id':
                                item[k] = int(v)
                            elif k != 'type' and isinstance(v, str):
                                item[k] = _convert_value(k, v)

        codename, uarch, uarch_family, process = _extract_arch_fields(entry)
        entry['codename'] = codename
        entry['uarch'] = uarch
        entry['uarch_family'] = uarch_family
        entry['process'] = process

    return proc_data


def _section_has_content(sec: Dict[str, Any]) -> bool:
    return bool(sec.get('values') or sec.get('items') or sec.get('descriptors'))


def _subitem_has_content(subitem: Optional[Dict[str, Any]]) -> bool:
    if subitem is None:
        return True
    return len(subitem) > 2


def _finalize_cpu(
    cpu_entry: Dict[str, Any],
    active_section: Optional[Dict[str, Any]],
    active_subitem: Optional[Dict[str, Any]]
) -> None:
    if not _subitem_has_content(active_subitem):
        raise ParseError('Incomplete cpuid sub-section.')

    if active_section is not None and not _section_has_content(active_section):
        raise ParseError('Incomplete cpuid section at end of CPU block.')

    if 'sections' in cpu_entry:
        for sec in cpu_entry['sections']:
            if not _section_has_content(sec):
                sec['values'] = None

    has_fields = any(k != 'cpu' for k in cpu_entry)
    if not has_fields:
        raise ParseError('Incomplete cpuid output: empty CPU block.')


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[JSONDictType]:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: List[Dict[str, Any]] = []

    if not jc.utils.has_data(data):
        return raw_output

    current_cpu: Optional[Dict[str, Any]] = None
    current_section: Optional[Dict[str, Any]] = None
    current_subitem: Optional[Dict[str, Any]] = None

    for line in jc.utils.splitlines(data):
        if not line.strip(' '):
            continue

        indent = len(line) - len(line.lstrip(' '))
        content = line[indent:]

        if indent == 0:
            header_match = _CPU_HEADER_RE.fullmatch(content.rstrip(' '))
            if not header_match:
                raise ParseError(f'Unexpected cpuid line: {line}')

            if current_cpu is not None:
                _finalize_cpu(current_cpu, current_section, current_subitem)
                raw_output.append(current_cpu)

            current_cpu = {'cpu': header_match.group(1)}
            current_section = None
            current_subitem = None
            continue

        if current_cpu is None:
            raise ParseError(f'Missing CPU header before line: {line}')

        if indent == 3:
            if not _subitem_has_content(current_subitem):
                raise ParseError('Incomplete cpuid sub-section.')

            # 2021 cpuid printed leaf 9 PLATFORM_DCA_CAP MSR bits at 3 spaces
            if (
                current_section is not None
                and current_section.get('leaf') == '9'
                and content.startswith('PLATFORM_DCA_CAP MSR bits = ')
            ):
                raw_key, raw_val = content.split(' = ', 1)
                val = _parse_raw_value(raw_val, line)
                current_section.setdefault('values', {})[_normalize_key(raw_key)] = val
                continue

            current_subitem = None

            if content.startswith('0x'):
                trimmed = content.rstrip(' ')
                m_full = _RAW_LEAF_FULL_RE.fullmatch(trimmed)
                if m_full:
                    current_section = None
                    current_cpu.setdefault('raw_leaves', []).append({
                        'leaf': m_full.group(1),
                        'subleaf': m_full.group(2),
                        'eax': m_full.group(3),
                        'ebx': m_full.group(4),
                        'ecx': m_full.group(5),
                        'edx': m_full.group(6),
                    })
                    continue

                m_eax = _RAW_LEAF_EAX_ONLY_RE.fullmatch(trimmed)
                if m_eax:
                    current_section = None
                    current_cpu.setdefault('raw_leaves', []).append({
                        'leaf': m_eax.group(1),
                        'subleaf': m_eax.group(2),
                        'eax': m_eax.group(3),
                        'ebx': None,
                        'ecx': None,
                        'edx': None,
                    })
                    continue

                m_leg = _RAW_LEAF_LEGACY_RE.fullmatch(trimmed)
                if m_leg:
                    current_section = None
                    current_cpu.setdefault('raw_leaves', []).append({
                        'leaf': m_leg.group(1),
                        'subleaf': None,
                        'eax': m_leg.group(2),
                        'ebx': m_leg.group(3),
                        'ecx': m_leg.group(4),
                        'edx': m_leg.group(5),
                    })
                    continue

                raise ParseError(f'Malformed or truncated raw CPUID leaf line: {line}')

            if content.startswith('(APIC widths synth):'):
                current_section = None
                rhs = content[len('(APIC widths synth):'):]
                current_cpu['apic_widths_synth'] = _parse_apic_kv(rhs, line)
                continue

            if content.startswith('(APIC synth):'):
                current_section = None
                rhs = content[len('(APIC synth):'):]
                current_cpu['apic_synth'] = _parse_apic_kv(rhs, line)
                continue

            if content.startswith(('(multi-processing synth):', '(multi-processing method):')):
                current_section = None
                raw_key, raw_val = content.split(':', 1)
                val = _parse_raw_value(raw_val.lstrip(' '), line)
                current_cpu[_normalize_key(raw_key)] = val
                continue

            if ' = ' not in content and content.rstrip(' ').endswith(':'):
                sec = _parse_section_header(content.rstrip(' '), line)
                current_cpu.setdefault('sections', []).append(sec)
                current_section = sec
                continue

            if ' = ' in content:
                current_section = None
                raw_key, raw_val = content.split(' = ', 1)
                raw_key_clean = raw_key.strip(' ')
                val = _parse_raw_value(raw_val, line)

                hv_match = _HYPERVISOR_ID_KEY_RE.fullmatch(raw_key_clean)
                if hv_match:
                    current_cpu.setdefault('hypervisor_ids', {})[hv_match.group(1)] = val
                    continue

                current_cpu[_normalize_key(raw_key_clean)] = val
                continue

            raise ParseError(f'Malformed or truncated cpuid line: {line}')

        if indent >= 6:
            # 2021 cpuid printed 0x15 and 0x80000006/edx headers at 6 spaces
            if (
                indent == 6
                and ' = ' not in content
                and _SIX_SPACE_SECTION_RE.fullmatch(content.rstrip(' '))
            ):
                if not _subitem_has_content(current_subitem):
                    raise ParseError('Incomplete cpuid sub-section.')
                current_subitem = None
                sec = _parse_section_header(content.rstrip(' '), line)
                current_cpu.setdefault('sections', []).append(sec)
                current_section = sec
                continue

            if current_section is None:
                raise ParseError(f'Unexpected indented cpuid line outside section: {line}')

            if content.startswith('---'):
                sub_match = _SUBITEM_HEADER_RE.fullmatch(content.rstrip(' '))
                if not sub_match:
                    raise ParseError(f'Malformed sub-section header in cpuid output: {line}')
                if not _subitem_has_content(current_subitem):
                    raise ParseError('Incomplete cpuid sub-section.')

                current_subitem = {
                    'type': sub_match.group(1),
                    'id': sub_match.group(2),
                }
                current_section.setdefault('items', []).append(current_subitem)
                continue

            if current_section.get('leaf') == '2' and ' = ' not in content:
                if indent == 6:
                    desc_match = _LEAF2_DESC_RE.fullmatch(content.rstrip(' '))
                    if not desc_match:
                        raise ParseError(f'Malformed cache/TLB descriptor in cpuid output: {line}')
                    current_section.setdefault('descriptors', []).append({
                        'code': desc_match.group(1),
                        'descriptions': [desc_match.group(2).strip(' ')],
                    })
                    continue

                if indent >= 10 and current_section.get('descriptors'):
                    current_section['descriptors'][-1]['descriptions'].append(content.strip(' '))
                    continue

                raise ParseError(f'Malformed cache/TLB continuation line in cpuid output: {line}')

            if ' = ' in content:
                raw_key, raw_val = content.split(' = ', 1)
                val = _parse_raw_value(raw_val, line)
                key = _normalize_key(raw_key)
                target = current_subitem if current_subitem is not None else current_section.setdefault('values', {})
                target[key] = val
                continue

            raise ParseError(f'Malformed or truncated cpuid field line: {line}')

        raise ParseError(f'Unexpected indentation in cpuid output: {line}')

    if current_cpu is not None:
        _finalize_cpu(current_cpu, current_section, current_subitem)
        raw_output.append(current_cpu)

    return raw_output if raw else _process(raw_output)
