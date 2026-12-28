r"""jc - JSON Convert `iostat` command output parser

> Note: `iostat` version 11 and higher include a JSON output option

Usage (cli):

    $ iostat | jc --iostat

or

    $ jc iostat

Usage (module):

    import jc
    result = jc.parse('iostat', iostat_command_output)

Schema:

    [
      {
        "type":             string,
        "timestamp":        string,     # exists if -t is used
        "percent_user":     float,
        "percent_nice":     float,
        "percent_system":   float,
        "percent_iowait":   float,
        "percent_steal":    float,
        "percent_idle":     float,
        "device":           string,
        "tps":              float,
        "kb_read_s":        float,
        "mb_read_s":        float,
        "kb_wrtn_s":        float,
        "mb_wrtn_s":        float,
        "kb_read":          integer,
        "mb_read":          integer,
        "kb_wrtn":          integer,
        "mb_wrtn":          integer,
        "kb_dscd":          integer,
        "mb_dscd":          integer,
        "kb_w+d_s":         string,     # -s option
        "mb_w+d_s":         string,     # -s option
        "kb_w+d":           string,     # -s option
        "mb_w+d":           string,     # -s option
        "kb_s":             string,     # -xs options
        "mb_s":             string,     # -xs options
        "rqm_s":            string,     # -xs options
        "areq_sz":          string,     # -xs options
        "rrqm_s":           float,
        "wrqm_s":           float,
        "r_s":              float,
        "w_s":              float,
        "rmb_s":            float,
        "rkb_s":            float,
        "wmb_s":            float,
        "wkb_s":            float,
        "avgrq_sz":         float,
        "avgqu_sz":         float,
        "await":            float,
        "r_await":          float,
        "w_await":          float,
        "svctm":            float,
        "aqu_sz":           float,
        "rareq_sz":         float,
        "wareq_sz":         float,
        "d_s":              float,
        "dkb_s":            float,
        "dmb_s":            float,
        "drqm_s":           float,
        "percent_drqm":     float,
        "d_await":          float,
        "dareq_sz":         float,
        "f_s":              float,
        "f_await":          float,
        "kb_dscd_s":        float,
        "mb_dscd_s":        float,
        "percent_util":     float,
        "percent_rrqm":     float,
        "percent_wrqm":     float,
        "<size field>_bytes": integer  # [0]
      }
    ]

    [0] only if the size is printed with a unit (e.g. `iostat -h`). The
        field itself is then converted to the unit in its name (KiB for
        rareq_sz, wareq_sz, and dareq_sz), except for string fields

Examples:

    $ iostat | jc --iostat -p
    [
      {
          "percent_user": 0.15,
          "percent_nice": 0.0,
          "percent_system": 0.18,
          "percent_iowait": 0.0,
          "percent_steal": 0.0,
          "percent_idle": 99.67,
          "type": "cpu"
      },
      {
          "device": "sda",
          "tps": 0.29,
          "kb_read_s": 7.22,
          "kb_wrtn_s": 1.25,
          "kb_read": 194341,
          "kb_wrtn": 33590,
          "type": "device"
      },
      {
          "device": "dm-0",
          "tps": 0.29,
          "kb_read_s": 5.99,
          "kb_wrtn_s": 1.17,
          "kb_read": 161361,
          "kb_wrtn": 31522,
          "type": "device"
      },
      {
          "device": "dm-1",
          "tps": 0.0,
          "kb_read_s": 0.08,
          "kb_wrtn_s": 0.0,
          "kb_read": 2204,
          "kb_wrtn": 0,
          "type": "device"
      }
    ]

    $ iostat | jc --iostat -p -r
    [
      {
        "percent_user": "0.15",
        "percent_nice": "0.00",
        "percent_system": "0.18",
        "percent_iowait": "0.00",
        "percent_steal": "0.00",
        "percent_idle": "99.67",
        "type": "cpu"
      },
      {
        "device": "sda",
        "tps": "0.29",
        "kb_read_s": "7.22",
        "kb_wrtn_s": "1.25",
        "kb_read": "194341",
        "kb_wrtn": "33590",
        "type": "device"
      },
      {
        "device": "dm-0",
        "tps": "0.29",
        "kb_read_s": "5.99",
        "kb_wrtn_s": "1.17",
        "kb_read": "161361",
        "kb_wrtn": "31522",
        "type": "device"
      },
      {
        "device": "dm-1",
        "tps": "0.00",
        "kb_read_s": "0.08",
        "kb_wrtn_s": "0.00",
        "kb_read": "2204",
        "kb_wrtn": "0",
        "type": "device"
      }
    ]
"""
import re
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = '`iostat` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    magic_commands = ['iostat']
    tags = ['command']


__version__ = info.version


# a size with a unit: `iostat -h` and `iostat --human`
_HUMAN_SIZE = re.compile(r'(\d+(?:\.\d+)?)([kMGTP])$')


def _human_to_field_unit(key, number, unit):
    """Convert a size with a unit to MiB for the mb fields, else to KiB"""
    size = float(number) * 1024 ** 'kMGTP'.index(unit)

    if key.startswith(('mb_', 'rmb_', 'wmb_', 'dmb_')):
        size = size / 1024

    return size


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    float_list = {
        'percent_user', 'percent_nice', 'percent_system', 'percent_iowait',
        'percent_steal', 'percent_idle', 'tps', 'kb_read_s', 'mb_read_s', 'kb_wrtn_s',
        'mb_wrtn_s', 'rrqm_s', 'wrqm_s', 'r_s', 'w_s', 'rmb_s', 'rkb_s', 'wmb_s',
        'wkb_s', 'avgrq_sz', 'avgqu_sz', 'await', 'r_await', 'w_await', 'svctm',
        'percent_util', 'percent_rrqm', 'percent_wrqm', 'aqu_sz', 'rareq_sz', 'wareq_sz',
        'd_s', 'dkb_s', 'dmb_s', 'drqm_s', 'percent_drqm', 'd_await', 'dareq_sz',
        'f_s', 'f_await', 'kb_dscd_s', 'mb_dscd_s'
    }

    int_list = {'kb_read', 'mb_read', 'kb_wrtn', 'mb_wrtn', 'kb_dscd', 'mb_dscd'}

    for entry in proc_data:
        size_bytes = {}

        for key, value in entry.items():
            human = None
            if key not in ('device', 'type', 'timestamp'):
                human = _HUMAN_SIZE.match(value)

            if human:
                size_bytes[key + '_bytes'] = jc.utils.convert_size_to_int(value, binary=True)

            if key in int_list:
                if human:
                    entry[key] = int(_human_to_field_unit(key, *human.groups()))
                else:
                    entry[key] = jc.utils.convert_to_int(value)

            if key in float_list:
                if human:
                    entry[key] = round(_human_to_field_unit(key, *human.groups()), 2)
                else:
                    entry[key] = jc.utils.convert_to_float(value)

        entry.update(size_bytes)

    return proc_data


# `iostat -t` prints the date and time on a line of its own above each report
_TIMESTAMP = re.compile(r'\d+[/.-]\d+[/.-]\d+(?:T| +)\d+:\d\d:\d\d')


def _normalize_headers(line):
    return line.replace('%', 'percent_').replace('/', '_').replace('-', '_').lower()


class _Reader():
    """
    Reads iostat output line by line. Also used by the streaming parser.

    `iostat -h` prints the device name in the last column or, before sysstat
    12, on a line of its own above the values. With `-x` it can also split the
    columns of a device over several tables, the last one with %util.
    """
    def __init__(self):
        self.section = ''    # either 'cpu' or 'device'
        self.headers = []
        self.timestamp = None
        self.device = None   # device name printed on a line of its own
        self.partial = {}    # devices with columns in the tables to come

    def _flush(self):
        """Return the devices that are still waiting for more columns"""
        rows = [self._finish_row(row, 'device') for row in self.partial.values()]
        self.partial = {}
        return rows

    def _finish_row(self, row, row_type):
        row['type'] = row_type
        if self.timestamp:
            row['timestamp'] = self.timestamp
        return row

    def _read_header(self, line):
        """Return True if the line is a header line"""
        words = line.split()

        if words[0] == 'avg-cpu:':
            self.section = 'cpu'
            self.headers = _normalize_headers(line).split()[1:]
            return True

        if words[0] in ('Device', 'Device:') or (len(words) > 1 and words[-1] == 'Device'):
            self.section = 'device'
            self.headers = _normalize_headers(line).replace(':', ' ').split()
            return True

        return False

    def _read_row(self, line):
        # iostat values never contain spaces: one value per header column
        values = line.split()

        if self.section == 'device' and self.headers[0] == 'device' and len(self.headers) > 2:
            if self.device is None and len(values) == 1:
                self.device = values[0]
                return []

            if self.device is not None:
                values.insert(0, self.device)
                self.device = None

        if len(values) != len(self.headers):
            raise ParseError('Not iostat data')

        row = dict(zip(self.headers, values))

        if self.section == 'cpu':
            return [self._finish_row(row, 'cpu')]

        # same field order for every layout
        device = row.pop('device')
        entry = self.partial.pop(device, {'device': device})
        entry.update(row)

        if 'tps' in row or 'percent_util' in row or self.headers[0] == 'device':
            return [self._finish_row(entry, 'device')]

        self.partial[device] = entry
        return []

    def read(self, line):
        """
        Return a list of the rows that are complete after this line, or None
        if the line is not part of a table
        """
        if _TIMESTAMP.match(line):
            rows = self._flush()
            self.timestamp = line.strip()
            return rows

        if self._read_header(line):
            if self.device is not None:
                self.device = None
                raise ParseError('Not iostat data')

            # a column that a waiting device already has starts a new report
            waiting = next(iter(self.partial.values()), {})
            if self.section == 'cpu' or self.headers[0] in waiting:
                return self._flush()

            return []

        if self.section:
            return self._read_row(line)

        return None

    def end(self):
        """Return the rows that are left at the end of the output"""
        if self.device is not None:
            raise ParseError('Not iostat data')

        return self._flush()


def parse(data, raw=False, quiet=False):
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

    raw_output = []

    if jc.utils.has_data(data):
        reader = _Reader()

        for line in jc.utils.splitlines(data):
            # skip blank lines
            if line.strip():
                raw_output.extend(reader.read(line) or [])

        raw_output.extend(reader.end())

    return raw_output if raw else _process(raw_output)
