r"""jc - JSON Convert `smartctl` command output parser

Usage (cli):

    $ smartctl -a /dev/sda | jc --smartctl

or

    $ jc smartctl -a /dev/sda

Usage (module):

    import jc
    result = jc.parse('smartctl', smartctl_command_output)

Schema:

    {
      "smartctl_version":                     string,
      "smartctl_release_date":                string,
      "smartctl_revision":                    string,
      "smartctl_platform":                    string,
      "smartctl_build_info":                  string,
      "model_family":                         string,
      "device_model":                         string,
      "model_number":                         string,
      "vendor":                               string,
      "product":                              string,
      "revision":                             string,
      "serial_number":                        string,
      "lu_wwn_device_id":                     string,
      "firmware_version":                     string,
      "user_capacity":                        string,
      "user_capacity_bytes":                  integer,
      "total_nvm_capacity":                   string,
      "total_nvm_capacity_bytes":             integer,
      "sector_size":                          string,
      "sector_sizes":                         string,
      "logical_block_size":                   string,
      "logical_block_size_bytes":             integer,
      "physical_block_size":                  string,
      "physical_block_size_bytes":            integer,
      "rotation_rate":                        string,
      "rotation_rate_rpm":                    integer,
      "form_factor":                          string,
      "trim_command":                         string,
      "device_is":                            string,
      "in_smartctl_database":                 boolean,
      "smartctl_database_version":            string,
      "ata_version":                          string,
      "sata_version":                         string,
      "nvme_version":                         string,
      "transport_protocol":                   string,
      "local_time":                           string,
      "local_time_epoch":                     integer/null,
      "local_time_epoch_utc":                 integer/null,
      "smart_support_available":              boolean,
      "smart_support_enabled":                boolean,
      "smart_overall_health":                 string,
      "smart_status_passed":                  boolean,
      "current_drive_temperature":            string,
      "current_drive_temperature_celsius":    integer,
      "drive_trip_temperature":               string,
      "drive_trip_temperature_celsius":       integer,
      "elements_in_grown_defect_list":        integer,
      "non_medium_error_count":               integer,
      "general_smart_values": {
        "offline_data_collection_status_code":                      integer,
        "offline_data_collection_status":                           string,
        "self_test_execution_status_code":                          integer,
        "self_test_execution_status":                               string,
        "total_time_to_complete_offline_data_collection_seconds":   integer,
        "offline_data_collection_capabilities_code":                integer,
        "offline_data_collection_capabilities": [
          string
        ],
        "smart_capabilities_code":                                  integer,
        "smart_capabilities": [
          string
        ],
        "error_logging_capability_code":                            integer,
        "error_logging_capability": [
          string
        ],
        "short_self_test_routine_recommended_polling_time_minutes": integer,
        "extended_self_test_routine_recommended_polling_time_minutes": integer,
        "conveyance_self_test_routine_recommended_polling_time_minutes": integer,
        "sct_capabilities_code":                                    integer,
        "sct_capabilities": [
          string
        ]
      },
      "ata_smart_attributes_revision":        integer,
      "attributes": [
        {
          "id":                               integer,
          "name":                             string,
          "flag":                             string,
          "flag_value":                       integer,
          "flags":                            string,
          "value":                            integer/null,
          "worst":                            integer/null,
          "thresh":                           integer/null,
          "type":                             string,
          "updated":                          string,
          "when_failed":                      string,
          "raw_value":                        string,
          "raw_value_int":                    integer/null,
          "flag_prefailure":                  boolean,
          "flag_updated_online":              boolean,
          "flag_performance":                 boolean,
          "flag_error_rate":                  boolean,
          "flag_event_count":                 boolean,
          "flag_auto_keep":                   boolean
        }
      ],
      "nvme_smart_health": {
        "critical_warning":                   string,
        "critical_warning_int":               integer,
        "temperature":                        string,
        "temperature_celsius":                integer,
        "available_spare":                    integer,
        "available_spare_threshold":          integer,
        "percentage_used":                    integer,
        "data_units_read":                    integer,
        "data_units_written":                 integer,
        "host_read_commands":                 integer,
        "host_write_commands":                integer,
        "controller_busy_time":               integer,
        "power_cycles":                       integer,
        "power_on_hours":                     integer,
        "unsafe_shutdowns":                   integer,
        "media_and_data_integrity_errors":    integer,
        "error_information_log_entries":      integer,
        "warning_comp_temperature_time":      integer,
        "critical_comp_temperature_time":     integer
      },
      "scsi_error_counter_log": [
        {
          "operation":                        string,
          "errors_corrected_by_ecc_fast":     integer,
          "errors_corrected_by_ecc_delayed":  integer,
          "errors_corrected_by_rereads_rewrites": integer,
          "total_errors_corrected":           integer,
          "correction_algorithm_invocations": integer,
          "gigabytes_processed":              float,
          "total_uncorrected_errors":         integer
        }
      ],
      "ata_error_log_version":                integer,
      "ata_error_count":                      integer,
      "ata_error_log": [
        {
          "error_number":                     integer,
          "lifetime_hours":                   integer,
          "state":                            string
        }
      ],
      "nvme_error_log": [
        {
          "num":                              integer,
          "error_count":                      integer,
          "sqid":                             integer,
          "cmdid":                            string,
          "status":                           string,
          "peloc":                            string,
          "lba":                              integer,
          "nsid":                             integer,
          "vs":                               string
        }
      ],
      "self_test_log_revision":               integer,
      "self_test_log": [
        {
          "num":                              integer,
          "test_description":                 string,
          "status":                           string,
          "remaining_percent":                integer,
          "segment_number":                   integer/null,
          "lifetime_hours":                   integer,
          "lba_of_first_error":               string,
          "sense_key":                        string,
          "asc":                              string,
          "asq":                              string
        }
      ]
    }

Examples:

    $ smartctl -a /dev/sda | jc --smartctl -p
    {
      "smartctl_version": "7.3",
      "smartctl_release_date": "2022-02-28",
      "smartctl_revision": "r5338",
      "smartctl_platform": "x86_64-linux-6.1.0-4-amd64",
      "smartctl_build_info": "(local build)",
      "model_family": "Crucial/Micron Client SSDs",
      "device_model": "CT480BX500SSD1",
      "serial_number": "xxxxxxxxxxxx",
      "lu_wwn_device_id": "0 000000 000000000",
      "firmware_version": "M6CR022",
      "user_capacity": "480\u202f103\u202f981\u202f056 bytes [480 GB]",
      "user_capacity_bytes": 480103981056,
      "sector_size": "512 bytes logical/physical",
      "logical_block_size_bytes": 512,
      "physical_block_size_bytes": 512,
      "rotation_rate": "Solid State Device",
      "rotation_rate_rpm": 0,
      "form_factor": "2.5 inches",
      "trim_command": "Available",
      "device_is": "In smartctl database 7.3/5319",
      "in_smartctl_database": true,
      "smartctl_database_version": "7.3/5319",
      "ata_version": "ACS-3 T13/2161-D revision 4",
      "sata_version": "SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)",
      "local_time": "Fri Jun  2 14:57:28 2023 MSK",
      "local_time_epoch": 1685743048,
      "local_time_epoch_utc": null,
      "smart_support_available": true,
      "smart_support_enabled": true,
      "smart_overall_health": "PASSED",
      "smart_status_passed": true,
      "ata_smart_attributes_revision": 1,
      "attributes": [
        {
          "id": 1,
          "name": "Raw_Read_Error_Rate",
          "flag": "0x002f",
          "flag_value": 47,
          "value": 0,
          "worst": 100,
          "thresh": 0,
          "type": "Pre-fail",
          "updated": "Always",
          "when_failed": "-",
          "raw_value": "0",
          "raw_value_int": 0,
          "flag_prefailure": true,
          "flag_updated_online": true,
          "flag_performance": true,
          "flag_error_rate": true,
          "flag_event_count": false,
          "flag_auto_keep": true
        }
      ],
      "ata_error_log_version": 1,
      "ata_error_count": 0,
      "ata_error_log": [],
      "self_test_log_revision": 1,
      "self_test_log": []
    }

    $ smartctl -a /dev/sda | jc --smartctl -p -r
    {
      "smartctl_version": "7.3",
      "smartctl_release_date": "2022-02-28",
      "smartctl_revision": "r5338",
      "smartctl_platform": "x86_64-linux-6.1.0-4-amd64",
      "smartctl_build_info": "(local build)",
      "model_family": "Crucial/Micron Client SSDs",
      "device_model": "CT480BX500SSD1",
      "serial_number": "xxxxxxxxxxxx",
      "lu_wwn_device_id": "0 000000 000000000",
      "firmware_version": "M6CR022",
      "user_capacity": "480\u202f103\u202f981\u202f056 bytes [480 GB]",
      "sector_size": "512 bytes logical/physical",
      "rotation_rate": "Solid State Device",
      "form_factor": "2.5 inches",
      "trim_command": "Available",
      "device_is": "In smartctl database 7.3/5319",
      "ata_version": "ACS-3 T13/2161-D revision 4",
      "sata_version": "SATA 3.2, 6.0 Gb/s (current: 6.0 Gb/s)",
      "local_time": "Fri Jun  2 14:57:28 2023 MSK",
      "smart_support_available": "Available - device has SMART capability.",
      "smart_support_enabled": "Enabled",
      "smart_overall_health": "PASSED",
      "ata_smart_attributes_revision": "1",
      "attributes": [
        {
          "id": "1",
          "name": "Raw_Read_Error_Rate",
          "flag": "0x002f",
          "value": "000",
          "worst": "100",
          "thresh": "000",
          "type": "Pre-fail",
          "updated": "Always",
          "when_failed": "-",
          "raw_value": "0"
        }
      ],
      "ata_error_log_version": "1",
      "ata_error_count": "0",
      "ata_error_log": [],
      "self_test_log_revision": "1",
      "self_test_log": []
    }
"""
import re
from typing import Any, Dict, List, Optional, Tuple
from jc.jc_types import JSONDictType
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.0'
    description = '`smartctl` command parser'
    author = 'mayoka0'
    author_email = '207376648+mayoka0@users.noreply.github.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    magic_commands = ['smartctl']
    tags = ['command']


__version__ = info.version

_BANNER_RE = re.compile(
    r'^smartctl +(\S+) +(\d{4}-\d{2}-\d{2}) +(r\S+) +\[([^\]]+)\](?: +(.*))?$',
    re.ASCII
)
_HEX_SUFFIX_RE = re.compile(r' +\(0x[0-9a-fA-F]+\)$', re.ASCII)
_KEY_CLEAN_RE = re.compile(r'[^a-z0-9]+', re.ASCII)
_ASCII_WS_RE = re.compile(r'[ \t]+', re.ASCII)
_PAREN_CODE_RE = re.compile(r'^\( *(0x[0-9a-fA-F]+|\d+) *\)(.*)$', re.ASCII)
_INT_STR_RE = re.compile(r'^-?\d+$', re.ASCII)
_LEADING_INT_GROUPS_RE = re.compile(
    r'^([0-9][0-9, \u00a0\u202f]*)',
    re.ASCII
)
_TEMP_RE = re.compile(r'^(-?\d+) +(?:Celsius|C)\b', re.ASCII)
_PERCENT_RE = re.compile(r'^(\d+)%$', re.ASCII)
_RPM_RE = re.compile(r'^(\d+) +rpm$', re.ASCII | re.IGNORECASE)
_SECTOR_BOTH_RE = re.compile(r'^(\d+) +bytes +logical/physical$', re.ASCII | re.IGNORECASE)
_SECTOR_LOGICAL_RE = re.compile(r'(\d+) +bytes +logical\b', re.ASCII | re.IGNORECASE)
_SECTOR_PHYSICAL_RE = re.compile(r'(\d+) +bytes +physical\b', re.ASCII | re.IGNORECASE)
_BLOCK_BYTES_RE = re.compile(r'^(\d+) +bytes$', re.ASCII | re.IGNORECASE)
_DB_VERSION_RE = re.compile(r'^In smartctl database +([0-9][0-9./-]*)(?: |$)', re.ASCII)
_UTC_TRAIL_RE = re.compile(r'(\d{4}) +(UTC|GMT)$', re.ASCII)
_ATA_ERROR_HEADER_RE = re.compile(
    r'^Error +(\d+) +occurred +at +disk +power-on +lifetime: +(\d+) +hours\b',
    re.ASCII
)
_ATA_ERROR_STATE_RE = re.compile(
    r'^When the command that caused the error occurred, the device was (.+?)\.?$',
    re.ASCII
)
_ATA_ERROR_COUNT_RE = re.compile(r'^ATA Error Count: +(\d+)\b', re.ASCII)

_TOP_INT_KEYS = {
    'controller_id',
    'number_of_namespaces',
    'ata_smart_attributes_revision',
    'ata_error_log_version',
    'ata_error_count',
    'self_test_log_revision',
    'elements_in_grown_defect_list',
    'non_medium_error_count',
    'specified_cycle_count_over_device_lifetime',
    'accumulated_start_stop_cycles',
    'specified_load_unload_count_over_device_lifetime',
    'accumulated_load_unload_cycles',
}

_NVME_INT_KEYS = {
    'available_spare',
    'available_spare_threshold',
    'percentage_used',
    'data_units_read',
    'data_units_written',
    'host_read_commands',
    'host_write_commands',
    'controller_busy_time',
    'power_cycles',
    'power_on_hours',
    'unsafe_shutdowns',
    'media_and_data_integrity_errors',
    'error_information_log_entries',
    'warning_comp_temperature_time',
    'critical_comp_temperature_time',
}

_CAPABILITY_LIST_KEYS = {
    'offline_data_collection_capabilities',
    'smart_capabilities',
    'error_logging_capability',
    'sct_capabilities',
}


def _normalize_key(raw_key: str, strip_is: bool = True) -> str:
    key = raw_key.strip(' \t')
    key = _HEX_SUFFIX_RE.sub('', key)
    if strip_is and key.endswith(' is') and key.lower() != 'device is':
        key = key[:-3].rstrip(' \t')
    key = _KEY_CLEAN_RE.sub('_', key.lower()).strip('_')
    return key


def _parse_grouped_int(val: str) -> Optional[int]:
    m = _LEADING_INT_GROUPS_RE.match(val.strip(' \t'))
    if not m:
        return None
    digits = (
        m.group(1)
        .replace(',', '')
        .replace(' ', '')
        .replace('\u00a0', '')
        .replace('\u202f', '')
    )
    if not digits or not digits.isdigit():
        return None
    return int(digits)


def _parse_code_int(val: str) -> Optional[int]:
    s = val.strip(' \t')
    if s.startswith(('0x', '0X')):
        try:
            return int(s, 16)
        except ValueError:
            return None
    return jc.utils.convert_to_int(s)


def _join_sentences(lines: List[str]) -> List[str]:
    sentences: List[str] = []
    current = ''
    for item in lines:
        part = item.strip(' \t')
        if not part:
            continue
        if current:
            current = f'{current} {part}'
        else:
            current = part
        if current.endswith('.'):
            sentences.append(current)
            current = ''
    if current:
        sentences.append(current)
    return sentences


def _flush_general_entry(
    general: Dict[str, Any],
    key_raw: Optional[str],
    val_lines: List[str]
) -> None:
    if not key_raw:
        return

    key = _normalize_key(key_raw, strip_is=False)
    if not key:
        return

    first = val_lines[0].strip(' \t') if val_lines else ''
    rest_lines = [ln.strip(' \t') for ln in val_lines[1:] if ln.strip(' \t')]

    m = _PAREN_CODE_RE.match(first)
    if m:
        code_str = m.group(1)
        tail = m.group(2).strip(' \t')
        tail_lower = tail.lower().rstrip('.')

        if tail_lower == 'seconds' and not rest_lines:
            general[f'{key}_seconds'] = code_str
            return
        if tail_lower == 'minutes' and not rest_lines:
            general[f'{key}_minutes'] = code_str
            return

        general[f'{key}_code'] = code_str
        text_lines: List[str] = []
        if tail:
            text_lines.append(tail)
        text_lines.extend(rest_lines)

        if key in _CAPABILITY_LIST_KEYS:
            general[key] = _join_sentences(text_lines)
        else:
            general[key] = ' '.join(text_lines)
    else:
        all_lines = [ln.strip(' \t') for ln in val_lines if ln.strip(' \t')]
        general[key] = ' '.join(all_lines)


def _split_right_tokens(text: str, count: int) -> Optional[Tuple[str, List[str]]]:
    s = text.rstrip(' \t')
    tokens: List[str] = []
    for _ in range(count):
        if not s:
            return None
        idx_space = s.rfind(' ')
        idx_tab = s.rfind('\t')
        idx = idx_space if idx_space > idx_tab else idx_tab
        if idx < 0:
            return None
        tokens.append(s[idx + 1:])
        s = s[:idx].rstrip(' \t')
    tokens.reverse()
    return s, tokens


def _parse_ata_selftest_row(line: str) -> Optional[Dict[str, str]]:
    stripped = line.strip(' \t')
    if not stripped.startswith('#'):
        return None
    body = stripped[1:].lstrip(' \t')
    parts = _ASCII_WS_RE.split(body, maxsplit=1)
    if len(parts) < 2 or not parts[0].isdigit():
        return None
    num, rest = parts[0], parts[1]

    split_res = _split_right_tokens(rest, 3)
    if not split_res:
        return None
    left, right_tokens = split_res
    remaining, lifetime, lba = right_tokens
    if not remaining.endswith('%') or not lifetime.isdigit():
        return None

    left_parts = re.split(r' {2,}', left, maxsplit=1)
    if len(left_parts) == 2:
        desc, status = left_parts[0].strip(' \t'), left_parts[1].strip(' \t')
    else:
        desc = left[:19].strip(' \t')
        status = left[19:].strip(' \t')

    return {
        'num': num,
        'test_description': desc,
        'status': status,
        'remaining_percent': remaining,
        'lifetime_hours': lifetime,
        'lba_of_first_error': lba,
    }


def _parse_scsi_selftest_row(line: str) -> Optional[Dict[str, str]]:
    stripped = line.strip(' \t')
    if not stripped.startswith('#'):
        return None
    body = stripped[1:].lstrip(' \t')
    parts = _ASCII_WS_RE.split(body, maxsplit=1)
    if len(parts) < 2 or not parts[0].isdigit():
        return None
    num, rest = parts[0], parts[1]

    bracket_idx = rest.rfind('[')
    if bracket_idx < 0 or not rest.endswith(']'):
        return None
    sense_str = rest[bracket_idx + 1:-1].strip(' \t')
    sense_parts = _ASCII_WS_RE.split(sense_str)
    if len(sense_parts) != 3:
        return None

    before_bracket = rest[:bracket_idx].rstrip(' \t')
    split_res = _split_right_tokens(before_bracket, 3)
    if not split_res:
        return None
    left, right_tokens = split_res
    segment, lifetime, lba = right_tokens
    if not lifetime.isdigit():
        return None

    left_parts = re.split(r' {2,}', left, maxsplit=1)
    if len(left_parts) == 2:
        desc, status = left_parts[0].strip(' \t'), left_parts[1].strip(' \t')
    else:
        desc = left[:18].strip(' \t')
        status = left[18:].strip(' \t')

    return {
        'num': num,
        'test_description': desc,
        'status': status,
        'segment_number': segment,
        'lifetime_hours': lifetime,
        'lba_of_first_error': lba,
        'sense_key': sense_parts[0],
        'asc': sense_parts[1],
        'asq': sense_parts[2],
    }


def _process(proc_data: JSONDictType) -> JSONDictType:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    if not proc_data:
        return proc_data

    # Top-level integer fields
    for key in _TOP_INT_KEYS:
        if key in proc_data and isinstance(proc_data[key], str):
            val = _parse_grouped_int(proc_data[key])
            if val is not None:
                proc_data[key] = val

    # Capacity bytes fields
    for cap_key in ('user_capacity', 'total_nvm_capacity', 'unallocated_nvm_capacity'):
        if cap_key in proc_data and isinstance(proc_data[cap_key], str):
            num = _parse_grouped_int(proc_data[cap_key])
            if num is not None:
                proc_data[f'{cap_key}_bytes'] = num

    # Namespace capacity / utilization / LBA size fields
    for key in list(proc_data.keys()):
        if not key.startswith('namespace_'):
            continue
        val = proc_data[key]
        if not isinstance(val, str):
            continue
        if key.endswith('_size_capacity') or key.endswith('_utilization'):
            num = _parse_grouped_int(val)
            if num is not None:
                proc_data[f'{key}_bytes'] = num
        elif key.endswith('_formatted_lba_size'):
            num = _parse_grouped_int(val)
            if num is not None:
                proc_data[key] = num

    # Sector / block sizes
    for sec_key in ('sector_size', 'sector_sizes'):
        if sec_key in proc_data and isinstance(proc_data[sec_key], str):
            sval = proc_data[sec_key]
            m_both = _SECTOR_BOTH_RE.match(sval)
            if m_both:
                size = int(m_both.group(1))
                proc_data['logical_block_size_bytes'] = size
                proc_data['physical_block_size_bytes'] = size
            else:
                m_log = _SECTOR_LOGICAL_RE.search(sval)
                m_phy = _SECTOR_PHYSICAL_RE.search(sval)
                if m_log:
                    proc_data['logical_block_size_bytes'] = int(m_log.group(1))
                if m_phy:
                    proc_data['physical_block_size_bytes'] = int(m_phy.group(1))

    for blk_key in ('logical_block_size', 'physical_block_size'):
        if blk_key in proc_data and isinstance(proc_data[blk_key], str):
            m_blk = _BLOCK_BYTES_RE.match(proc_data[blk_key])
            if m_blk:
                proc_data[f'{blk_key}_bytes'] = int(m_blk.group(1))

    # Rotation rate
    if 'rotation_rate' in proc_data and isinstance(proc_data['rotation_rate'], str):
        rr = proc_data['rotation_rate']
        if rr.lower() == 'solid state device':
            proc_data['rotation_rate_rpm'] = 0
        else:
            m_rpm = _RPM_RE.match(rr)
            if m_rpm:
                proc_data['rotation_rate_rpm'] = int(m_rpm.group(1))

    # smartctl database status
    if 'device_is' in proc_data and isinstance(proc_data['device_is'], str):
        dev_is = proc_data['device_is']
        if dev_is.startswith('Not in smartctl database'):
            proc_data['in_smartctl_database'] = False
        elif dev_is.startswith('In smartctl database'):
            proc_data['in_smartctl_database'] = True
            m_db = _DB_VERSION_RE.match(dev_is)
            if m_db and m_db.group(1):
                proc_data['smartctl_database_version'] = m_db.group(1)

    # SMART support booleans
    if 'smart_support_available' in proc_data and isinstance(proc_data['smart_support_available'], str):
        proc_data['smart_support_available'] = proc_data['smart_support_available'].startswith('Available')

    if 'smart_support_enabled' in proc_data and isinstance(proc_data['smart_support_enabled'], str):
        proc_data['smart_support_enabled'] = proc_data['smart_support_enabled'].startswith('Enabled')

    # Overall health boolean
    if 'smart_overall_health' in proc_data and isinstance(proc_data['smart_overall_health'], str):
        health = proc_data['smart_overall_health'].upper()
        proc_data['smart_status_passed'] = health in ('PASSED', 'OK')

    # Local time epoch conversion
    if 'local_time' in proc_data and isinstance(proc_data['local_time'], str):
        lt = proc_data['local_time']
        ts = jc.utils.timestamp(lt)
        if ts.naive is None:
            lt_reordered = _UTC_TRAIL_RE.sub(r'\2 \1', lt)
            if lt_reordered != lt:
                ts = jc.utils.timestamp(lt_reordered)
        proc_data['local_time_epoch'] = ts.naive
        proc_data['local_time_epoch_utc'] = ts.utc

    # Top-level temperature fields (SCSI / NVMe thresholds)
    for temp_key in (
        'current_drive_temperature',
        'drive_trip_temperature',
        'warning_comp_temp_threshold',
        'critical_comp_temp_threshold',
    ):
        if temp_key in proc_data and isinstance(proc_data[temp_key], str):
            m_temp = _TEMP_RE.match(proc_data[temp_key])
            if m_temp:
                proc_data[f'{temp_key}_celsius'] = int(m_temp.group(1))

    # General SMART Values
    if 'general_smart_values' in proc_data and isinstance(proc_data['general_smart_values'], dict):
        gsv = proc_data['general_smart_values']
        for k in list(gsv.keys()):
            v = gsv[k]
            if not isinstance(v, str):
                continue
            if k.endswith('_code'):
                parsed = _parse_code_int(v)
                if parsed is not None:
                    gsv[k] = parsed
            elif k.endswith('_seconds') or k.endswith('_minutes'):
                parsed = jc.utils.convert_to_int(v)
                if parsed is not None:
                    gsv[k] = parsed

    # ATA SMART Attributes
    if 'attributes' in proc_data and isinstance(proc_data['attributes'], list):
        for attr in proc_data['attributes']:
            for int_field in ('id', 'value', 'worst', 'thresh'):
                if int_field in attr:
                    attr[int_field] = jc.utils.convert_to_int(attr[int_field])

            if 'flag' in attr and isinstance(attr['flag'], str):
                fval = _parse_code_int(attr['flag'])
                if fval is not None:
                    attr['flag_value'] = fval
                    attr['flag_prefailure'] = bool(fval & 0x01)
                    attr['flag_updated_online'] = bool(fval & 0x02)
                    attr['flag_performance'] = bool(fval & 0x04)
                    attr['flag_error_rate'] = bool(fval & 0x08)
                    attr['flag_event_count'] = bool(fval & 0x10)
                    attr['flag_auto_keep'] = bool(fval & 0x20)
            elif 'flags' in attr and isinstance(attr['flags'], str):
                fstr = attr['flags']
                attr['flag_prefailure'] = 'P' in fstr
                attr['flag_updated_online'] = 'O' in fstr
                attr['flag_performance'] = 'S' in fstr
                attr['flag_error_rate'] = 'R' in fstr
                attr['flag_event_count'] = 'C' in fstr
                attr['flag_auto_keep'] = 'K' in fstr

            if 'raw_value' in attr and isinstance(attr['raw_value'], str):
                first_tok = _ASCII_WS_RE.split(attr['raw_value'].strip(' \t'), maxsplit=1)[0]
                if _INT_STR_RE.match(first_tok):
                    attr['raw_value_int'] = int(first_tok)
                else:
                    attr['raw_value_int'] = None

    # NVMe SMART / Health Information
    if 'nvme_smart_health' in proc_data and isinstance(proc_data['nvme_smart_health'], dict):
        nsh = proc_data['nvme_smart_health']
        if 'critical_warning' in nsh and isinstance(nsh['critical_warning'], str):
            cw = _parse_code_int(nsh['critical_warning'])
            if cw is not None:
                nsh['critical_warning_int'] = cw

        for k in list(nsh.keys()):
            v = nsh[k]
            if not isinstance(v, str):
                continue
            if k == 'temperature' or k.startswith('temperature_sensor_'):
                m_temp = _TEMP_RE.match(v)
                if m_temp:
                    nsh[f'{k}_celsius'] = int(m_temp.group(1))
            elif k in _NVME_INT_KEYS or k.endswith('_count') or k.endswith('_time'):
                m_pct = _PERCENT_RE.match(v)
                if m_pct:
                    nsh[k] = int(m_pct.group(1))
                else:
                    num = _parse_grouped_int(v)
                    if num is not None:
                        nsh[k] = num

    # SCSI Error Counter Log
    if 'scsi_error_counter_log' in proc_data and isinstance(proc_data['scsi_error_counter_log'], list):
        for row in proc_data['scsi_error_counter_log']:
            for int_field in (
                'errors_corrected_by_ecc_fast',
                'errors_corrected_by_ecc_delayed',
                'errors_corrected_by_rereads_rewrites',
                'total_errors_corrected',
                'correction_algorithm_invocations',
                'total_uncorrected_errors',
            ):
                if int_field in row:
                    row[int_field] = jc.utils.convert_to_int(row[int_field])
            if 'gigabytes_processed' in row:
                row['gigabytes_processed'] = jc.utils.convert_to_float(row['gigabytes_processed'])

    # ATA Error Log
    if 'ata_error_log' in proc_data and isinstance(proc_data['ata_error_log'], list):
        for entry in proc_data['ata_error_log']:
            for int_field in ('error_number', 'lifetime_hours'):
                if int_field in entry:
                    entry[int_field] = jc.utils.convert_to_int(entry[int_field])

    # NVMe Error Log
    if 'nvme_error_log' in proc_data and isinstance(proc_data['nvme_error_log'], list):
        for entry in proc_data['nvme_error_log']:
            for int_field in ('num', 'error_count', 'sqid', 'lba', 'nsid'):
                if int_field in entry:
                    entry[int_field] = jc.utils.convert_to_int(entry[int_field])

    # Self-test Log
    if 'self_test_log' in proc_data and isinstance(proc_data['self_test_log'], list):
        for entry in proc_data['self_test_log']:
            if 'num' in entry:
                entry['num'] = jc.utils.convert_to_int(entry['num'])
            if 'lifetime_hours' in entry:
                entry['lifetime_hours'] = jc.utils.convert_to_int(entry['lifetime_hours'])
            if 'remaining_percent' in entry and isinstance(entry['remaining_percent'], str):
                entry['remaining_percent'] = jc.utils.convert_to_int(
                    entry['remaining_percent'].rstrip('%')
                )
            if 'segment_number' in entry and isinstance(entry['segment_number'], str):
                entry['segment_number'] = (
                    None if entry['segment_number'] == '-'
                    else jc.utils.convert_to_int(entry['segment_number'])
                )

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> JSONDictType:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        Dictionary. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: Dict[str, Any] = {}

    if not jc.utils.has_data(data):
        return raw_output

    section = 'banner'
    sub = ''
    attr_format = 'standard'
    in_info_subtable = False

    general_data: Dict[str, Any] = {}
    gen_pending_key: List[str] = []
    gen_current_key: Optional[str] = None
    gen_current_vals: List[str] = []

    def _finish_general(clear_pending: bool = True) -> None:
        nonlocal gen_current_key, gen_current_vals, gen_pending_key
        if gen_current_key is not None:
            _flush_general_entry(general_data, gen_current_key, gen_current_vals)
            gen_current_key = None
            gen_current_vals = []
        if clear_pending:
            gen_pending_key = []

    for line in jc.utils.splitlines(data):
        stripped = line.strip(' \t')

        # Section headers
        if stripped.startswith('=== START OF ') and stripped.endswith(' ==='):
            _finish_general()
            in_info_subtable = False
            sub = ''
            if stripped == '=== START OF INFORMATION SECTION ===':
                section = 'info'
            elif stripped in (
                '=== START OF READ SMART DATA SECTION ===',
                '=== START OF SMART DATA SECTION ===',
            ):
                section = 'smart'
                sub = 'smart_top'
            else:
                section = 'other'
            continue

        # Banner line
        if stripped.startswith('smartctl ') and 'smartctl_version' not in raw_output:
            m_ban = _BANNER_RE.match(stripped)
            if m_ban:
                raw_output['smartctl_version'] = m_ban.group(1)
                raw_output['smartctl_release_date'] = m_ban.group(2)
                raw_output['smartctl_revision'] = m_ban.group(3)
                raw_output['smartctl_platform'] = m_ban.group(4)
                if m_ban.group(5):
                    raw_output['smartctl_build_info'] = m_ban.group(5).strip(' \t')
                continue

        if stripped.startswith('Copyright (C) '):
            continue

        # Detect SMART subsections even without an explicit === header
        if stripped.startswith('SMART overall-health self-assessment test result:'):
            _finish_general()
            section = 'smart'
            sub = 'smart_top'
            raw_output['smart_overall_health'] = stripped.split(':', 1)[1].strip(' \t')
            continue

        if stripped.startswith('SMART Health Status:'):
            _finish_general()
            section = 'smart'
            sub = 'smart_top'
            raw_output['smart_overall_health'] = stripped.split(':', 1)[1].strip(' \t')
            continue

        if stripped == 'General SMART Values:':
            _finish_general()
            section = 'smart'
            sub = 'general'
            continue

        if stripped.startswith('SMART Attributes Data Structure revision number:'):
            _finish_general()
            section = 'smart'
            sub = 'attrs'
            raw_output['ata_smart_attributes_revision'] = stripped.split(':', 1)[1].strip(' \t')
            continue

        if stripped.startswith('Vendor Specific SMART Attributes with Thresholds:'):
            _finish_general()
            section = 'smart'
            sub = 'attrs'
            raw_output['attributes'] = []
            continue

        if stripped.startswith('ID#') and 'ATTRIBUTE_NAME' in stripped:
            _finish_general()
            section = 'smart'
            sub = 'attrs_rows'
            attr_format = 'brief' if 'FLAGS' in stripped and 'WHEN_FAILED' not in stripped else 'standard'
            raw_output.setdefault('attributes', [])
            continue

        if stripped.startswith('SMART/Health Information (NVMe Log 0x02)'):
            _finish_general()
            section = 'smart'
            sub = 'nvme_health'
            raw_output.setdefault('nvme_smart_health', {})
            continue

        if stripped.startswith('Error counter log:'):
            _finish_general()
            section = 'smart'
            sub = 'scsi_error_counter'
            raw_output.setdefault('scsi_error_counter_log', [])
            continue

        if stripped.startswith('SMART Error Log Version:'):
            _finish_general()
            section = 'smart'
            sub = 'ata_error_log'
            raw_output['ata_error_log_version'] = stripped.split(':', 1)[1].strip(' \t')
            raw_output.setdefault('ata_error_log', [])
            continue

        if stripped.startswith('Error Information (NVMe Log 0x01'):
            _finish_general()
            section = 'smart'
            sub = 'nvme_error_log'
            raw_output.setdefault('nvme_error_log', [])
            continue

        if stripped.startswith('SMART Self-test log structure revision number'):
            _finish_general()
            section = 'smart'
            sub = 'ata_selftest'
            rev = stripped[len('SMART Self-test log structure revision number'):].strip(' \t:')
            if rev:
                raw_output['self_test_log_revision'] = rev
            raw_output.setdefault('self_test_log', [])
            continue

        if stripped == 'SMART Self-test log':
            _finish_general()
            section = 'smart'
            sub = 'scsi_selftest'
            raw_output.setdefault('self_test_log', [])
            continue

        if line.startswith('Selective Self-test'):
            _finish_general()
            section = 'smart'
            sub = 'selective_selftest'
            continue

        # Blank line handling
        if not stripped:
            if sub == 'general':
                _finish_general()
            elif sub == 'attrs_rows':
                sub = 'smart_top'
            elif sub == 'scsi_error_counter':
                sub = 'smart_top'
            elif sub == 'nvme_health':
                sub = 'smart_top'
            in_info_subtable = False
            continue

        # INFORMATION SECTION
        if section == 'info':
            if stripped.startswith('Supported Power States') or stripped.startswith('Supported LBA Sizes'):
                in_info_subtable = True
                continue
            if in_info_subtable:
                continue
            if ':' not in stripped:
                continue
            raw_k, raw_v = stripped.split(':', 1)
            val = raw_v.strip(' \t')
            if not val:
                continue
            if raw_k.strip(' \t') == 'SMART support is':
                if val.startswith(('Available', 'Unavailable')):
                    raw_output['smart_support_available'] = val
                elif val.startswith(('Enabled', 'Disabled')):
                    raw_output['smart_support_enabled'] = val
                else:
                    raw_output['smart_support'] = val
                continue
            key = _normalize_key(raw_k, strip_is=True)
            if key:
                raw_output[key] = val
            continue

        # SMART SECTION SUB-STATES
        if section == 'smart':
            if sub == 'general':
                if line.startswith('\t') or line.startswith('  '):
                    if gen_current_key is not None:
                        gen_current_vals.append(stripped)
                elif ':' in line:
                    _finish_general(clear_pending=False)
                    raw_k, raw_v = line.split(':', 1)
                    key_parts = gen_pending_key + [raw_k.strip(' \t')]
                    gen_pending_key = []
                    gen_current_key = ' '.join(key_parts)
                    gen_current_vals = [raw_v.strip(' \t')]
                else:
                    if gen_current_key is not None:
                        _finish_general(clear_pending=False)
                    gen_pending_key.append(stripped)
                continue

            if sub == 'attrs_rows':
                if attr_format == 'standard':
                    parts = _ASCII_WS_RE.split(stripped, maxsplit=9)
                    if len(parts) >= 9 and parts[0].isdigit():
                        raw_output['attributes'].append({
                            'id': parts[0],
                            'name': parts[1],
                            'flag': parts[2],
                            'value': parts[3],
                            'worst': parts[4],
                            'thresh': parts[5],
                            'type': parts[6],
                            'updated': parts[7],
                            'when_failed': parts[8],
                            'raw_value': parts[9] if len(parts) > 9 else '',
                        })
                else:
                    parts = _ASCII_WS_RE.split(stripped, maxsplit=7)
                    if len(parts) >= 7 and parts[0].isdigit():
                        raw_output['attributes'].append({
                            'id': parts[0],
                            'name': parts[1],
                            'flags': parts[2],
                            'value': parts[3],
                            'worst': parts[4],
                            'thresh': parts[5],
                            'when_failed': parts[6],
                            'raw_value': parts[7] if len(parts) > 7 else '',
                        })
                continue

            if sub == 'nvme_health':
                if ':' in stripped:
                    raw_k, raw_v = stripped.split(':', 1)
                    key = _normalize_key(raw_k, strip_is=False)
                    if key:
                        raw_output['nvme_smart_health'][key] = raw_v.strip(' \t')
                continue

            if sub == 'scsi_error_counter':
                parts = _ASCII_WS_RE.split(stripped)
                if len(parts) == 8 and parts[0].rstrip(':') in ('read', 'write', 'verify'):
                    raw_output['scsi_error_counter_log'].append({
                        'operation': parts[0].rstrip(':'),
                        'errors_corrected_by_ecc_fast': parts[1],
                        'errors_corrected_by_ecc_delayed': parts[2],
                        'errors_corrected_by_rereads_rewrites': parts[3],
                        'total_errors_corrected': parts[4],
                        'correction_algorithm_invocations': parts[5],
                        'gigabytes_processed': parts[6],
                        'total_uncorrected_errors': parts[7],
                    })
                continue

            if sub == 'ata_error_log':
                if stripped == 'No Errors Logged':
                    raw_output['ata_error_count'] = '0'
                    continue
                m_cnt = _ATA_ERROR_COUNT_RE.match(stripped)
                if m_cnt:
                    raw_output['ata_error_count'] = m_cnt.group(1)
                    continue
                m_err = _ATA_ERROR_HEADER_RE.match(stripped)
                if m_err:
                    raw_output['ata_error_log'].append({
                        'error_number': m_err.group(1),
                        'lifetime_hours': m_err.group(2),
                    })
                    continue
                m_st = _ATA_ERROR_STATE_RE.match(stripped)
                if m_st and raw_output.get('ata_error_log'):
                    raw_output['ata_error_log'][-1]['state'] = m_st.group(1)
                continue

            if sub == 'nvme_error_log':
                if stripped == 'No Errors Logged':
                    continue
                parts = _ASCII_WS_RE.split(stripped)
                if len(parts) >= 9 and parts[0].isdigit():
                    raw_output['nvme_error_log'].append({
                        'num': parts[0],
                        'error_count': parts[1],
                        'sqid': parts[2],
                        'cmdid': parts[3],
                        'status': parts[4],
                        'peloc': parts[5],
                        'lba': parts[6],
                        'nsid': parts[7],
                        'vs': parts[8],
                    })
                elif len(parts) == 8 and parts[0].isdigit():
                    raw_output['nvme_error_log'].append({
                        'error_count': parts[0],
                        'sqid': parts[1],
                        'cmdid': parts[2],
                        'status': parts[3],
                        'peloc': parts[4],
                        'lba': parts[5],
                        'nsid': parts[6],
                        'vs': parts[7],
                    })
                continue

            if sub == 'ata_selftest':
                if stripped.startswith('#'):
                    row = _parse_ata_selftest_row(line)
                    if row:
                        raw_output['self_test_log'].append(row)
                continue

            if sub == 'scsi_selftest':
                if stripped.startswith('#'):
                    row = _parse_scsi_selftest_row(line)
                    if row:
                        raw_output['self_test_log'].append(row)
                continue

            if sub == 'smart_top':
                if ':' in stripped:
                    raw_k, raw_v = stripped.split(':', 1)
                    val = raw_v.strip(' \t')
                    key = _normalize_key(raw_k, strip_is=False)
                    if key and val:
                        raw_output[key] = val
                continue

    _finish_general()
    if general_data:
        raw_output['general_smart_values'] = general_data

    return raw_output if raw else _process(raw_output)
