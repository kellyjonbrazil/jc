r"""jc - JSON Convert `rsync` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

Supports the `-i` or `--itemize-changes` options with all levels of
verbosity. This parser will process the `STDOUT` output or a log file
generated with the `--log-file` option.

The `--stats` or `--info=stats[1-3]` options are also supported.

Usage (cli):

    $ rsync -i -a source/ dest | jc --rsync-s

or

    $ cat rsync-backup.log | jc --rsync-s

Usage (module):

    import jc

    result = jc.parse('rsync_s', rsync_command_output.split('\n'))
    for item in result:
        # do something

Schema:

    {
      "type":                           string,       # 'file' or 'summary'
      "date":                           string,
      "time":                           string,
      "process":                        integer,
      "sent":                           integer,
      "received":                       integer,
      "total_size":                     integer,
      "matches":                        integer,
      "hash_hits":                      integer,
      "false_alarms":                   integer,
      "data":                           integer,
      "bytes_sec":                      float,
      "speedup":                        float,
      "total_files":                    integer,
      "regular_files":                  integer,
      "dir_files":                      integer,
      "total_created_files":            integer,
      "created_regular_files":          integer,
      "created_dir_files":              integer,
      "deleted_files":                  integer,
      "transferred_files":              integer,
      "transferred_file_size":          integer,
      "literal_data":                   integer,
      "matched_data":                   integer,
      "file_list_size":                 integer,
      "file_list_generation_time":      float,
      "file_list_transfer_time":        float,
      "filename":                       string,
      "date":                           string,
      "time":                           string,
      "process":                        integer,
      "metadata":                       string,
      "update_type":                    string/null,  # [0]
      "file_type":                      string/null,  # [1]
      "checksum_or_value_different":    bool/null,
      "size_different":                 bool/null,
      "modification_time_different":    bool/null,
      "permissions_different":          bool/null,
      "owner_different":                bool/null,
      "group_different":                bool/null,
      "acl_different":                  bool/null,
      "extended_attribute_different":   bool/null,
      "epoch":                          integer,      # [2]

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":      boolean,     # false if error parsing
        "error":        string,      # exists if "success" is false
        "line":         string       # exists if "success" is false
      }
    }

    Size values are in bytes.

    [0] 'file sent', 'file received', 'local change or creation',
        'hard link', 'not updated', 'message'
    [1] 'file', 'directory', 'symlink', 'device', 'special file'
    [2] naive timestamp if time and date fields exist and can be converted.

Examples:

    $ rsync -i -a source/ dest | jc --rsync-s
    {"type":"file","filename":"./","metadata":".d..t......","update_...}
    ...

    $ cat rsync_backup.log | jc --rsync-s
    {"type":"file","filename":"./","date":"2022/01/28","time":"03:53...}
    ...
"""
import re
from typing import Dict, Iterable, Iterator, Optional, Union
import jc.utils
from jc.streaming import (
    add_jc_meta, streaming_input_type_check, streaming_line_input_type_check, raise_or_yield
)

class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.7'
    description = '`rsync` command streaming parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    tags = ['command']
    streaming = True


__version__ = info.version


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    int_list = {
        'process', 'sent', 'received', 'total_size', 'matches', 'hash_hits',
        'false_alarms', 'data', 'total_files', 'regular_files', 'dir_files',
        'total_created_files', 'created_regular_files', 'created_dir_files',
        'deleted_files', 'transferred_files', 'transferred_file_size',
        'literal_data', 'matched_data', 'file_list_size'
    }

    float_list = {
        'bytes_sec', 'speedup', 'file_list_generation_time',
        'file_list_transfer_time'
    }

    for key in proc_data.copy():
        if key in int_list:
            proc_data[key] = jc.utils.convert_size_to_int(proc_data[key])

        if key in float_list:
            converted_val: Union[float, None] = None
            val = proc_data[key]
            if any([
                'K' in val,
                'k' in val,
                'M' in val,
                'G' in val,
                'T' in val
            ]):
                converted_int_val = jc.utils.convert_size_to_int(val)

                if not converted_int_val is None:
                    converted_val = float(converted_int_val)

            else:
                converted_val = jc.utils.convert_to_float(val)

            proc_data[key] = converted_val

        # add timestamp
        if 'date' in proc_data and 'time' in proc_data:
            date = proc_data['date'].replace('/', '-')
            date_time = f'{date} {proc_data["time"]}'
            ts = jc.utils.timestamp(date_time, format_hint=(7250,))
            proc_data['epoch'] = ts.naive

    return proc_data


def _flush_summary(
    summary: Dict,
    raw: bool,
    ignore_exceptions: bool
) -> Iterator[Union[Dict, tuple]]:
    """
    Yield the summary of a finished run. The summary is gathered from
    several lines and the caller has already started the next run, so a
    summary that can not be processed is reported without a line and does
    not affect the line that is being parsed or the lines after it.
    """
    if not summary:
        return

    try:
        output_line = summary if raw else _process(summary)

    except Exception as e:
        # without ignore_exceptions the exception handler of the caller raises
        if not ignore_exceptions:
            raise

        output_line = raise_or_yield(ignore_exceptions, e, '')

    yield output_line


@add_jc_meta
def parse(
    data: Iterable[str],
    raw: bool = False,
    quiet: bool = False,
    ignore_exceptions: bool = False
) -> Union[Iterable[Dict], tuple]:
    """
    Main text parsing generator function. Returns an iterable object.

    Parameters:

        data:              (iterable)  line-based text data to parse
                                       (e.g. sys.stdin or str.split('\\n'))

        raw:               (boolean)   unprocessed output if True
        quiet:             (boolean)   suppress warning messages if True
        ignore_exceptions: (boolean)   ignore parsing exceptions if True

    Returns:

        Iterable of Dictionaries
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    streaming_input_type_check(data)

    summary: Dict = {}
    process: str = ''
    last_process: str = ''

    update_type = {
        '<': 'file sent',
        '>': 'file received',
        'c': 'local change or creation',
        'h': 'hard link',
        '.': 'not updated',
        '*': 'message',
        '+': None
    }

    file_type = {
        'f': 'file',
        'd': 'directory',
        'L': 'symlink',
        'D': 'device',
        'S': 'special file',
        '+': None
    }

    checksum_or_value_different = {
        'c': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    size_different = {
        's': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    modification_time_different = {
        't': True,
        'T': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    permissions_different = {
        'p': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    owner_different = {
        'o': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    group_different = {
        'g': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    acl_different = {
        'a': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    extended_attribute_different = {
        'x': True,
        '.': False,
        '+': None,
        ' ': None,
        '?': None
    }

    # rsync only blanks the attribute flags when all of them are unchanged,
    # so spaces are accepted for the whole flag area or not at all. Otherwise
    # a 9 column (macOS) line with a filename like "x file" also matches the
    # 11 column pattern with the first part of the name taken as flags.
    file_line_re = re.compile(r'(?P<meta>[<>ch.*][fdLDS](?:[c.+?][s.+?][tT.+?][p.+?][o.+?][g.+?][uUnb.+?][a.+?][x.+?]|[ ]{9})) (?P<name>.+)')
    file_line_mac_re = re.compile(r'(?P<meta>[<>ch.*][fdLDS](?:[c.+?][s.+?][tT.+?][p.+?][o.+?][g.+?][x.+?]|[ ]{7})) (?P<name>.+)')
    stat1_line_re = re.compile(r'(sent)\s+(?P<sent>[0-9,]+)\s+(bytes)\s+(received)\s+(?P<received>[0-9,]+)\s+(bytes)\s+(?P<bytes_sec>[0-9,.]+)\s+(bytes/sec)$')
    stat2_line_re = re.compile(r'(total size is)\s+(?P<total_size>[0-9,]+)\s+(speedup is)\s+(?P<speedup>[0-9,.]+)(?:\s\((?:DRY RUN|BATCH ONLY)\))?$')

    stat1_line_simple_re = re.compile(r'(sent)\s+(?P<sent>[0-9,.TGMKki]+)\s+(bytes)\s+(received)\s+(?P<received>[0-9,.TGMKki]+)\s+(bytes)\s+(?P<bytes_sec>[0-9,.TGMKki]+)\s+(bytes/sec)$')
    stat2_line_simple_re = re.compile(r'(total\s+size\s+is)\s+(?P<total_size>[0-9,.TGMKki]+)\s+(speedup\s+is)\s+(?P<speedup>[0-9,.TGMKki]+)(?:\s\((?:DRY RUN|BATCH ONLY)\))?$')

    file_line_log_re = re.compile(r'(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)\]\s+(?P<meta>[<>ch.*][fdLDS](?:[c.+?][s.+?][tT.+?][p.+?][o.+?][g.+?][uUnb.+?][a.+?][x.+?]|[ ]{9})) (?P<name>.+)')
    file_line_log_mac_re = re.compile(r'(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)\]\s+(?P<meta>[<>ch.*][fdLDS](?:[c.+?][s.+?][tT.+?][p.+?][o.+?][g.+?][x.+?]|[ ]{7})) (?P<name>.+)')
    # a "*" in the first position means the itemized area is a message instead
    # of attribute flags. "*deleting" is padded to the 11 character area
    # ("*deleting  ") and is not padded when the area is 9 characters (macOS),
    # so the padding is optional and is never taken from the start of the name.
    message_line_re = re.compile(r'(?:(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)\]\s+)?(?P<meta>\*deleting(?:  )?) (?P<name>.+)')
    stat_line_log_re = re.compile(r'(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)\]\s+sent\s+(?P<sent>[\d,.TGMKki]+)\s+bytes\s+received\s+(?P<received>[\d,.TGMKki]+)\s+bytes\s+total\s+size\s+(?P<total_size>[\d,.TGMKki]+)$')

    stat1_line_log_v_re = re.compile(r'(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)]\s+total:\s+matches=(?P<matches>[\d,.TGMKki]+)\s+hash_hits=(?P<hash_hits>[\d,.TGMKki]+)\s+false_alarms=(?P<false_alarms>[\d,.TGMKki]+)\s+data=(?P<data>[\d,.TGMKki]+)$')
    stat2_line_log_v_re = re.compile(r'(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)\]\s+sent\s+(?P<sent>[\d,.TGMKki]+)\s+bytes\s+received\s+(?P<received>[\d,.TGMKki]+)\s+bytes\s+(?P<bytes_sec>[\d,.TGMKki]+)\s+bytes/sec$')
    stat3_line_log_v_re = re.compile(r'(?P<date>\d\d\d\d/\d\d/\d\d)\s+(?P<time>\d\d:\d\d:\d\d)\s+\[(?P<process>\d+)]\s+total\s+size\s+is\s+(?P<total_size>[\d,.TGMKki]+)\s+speedup\s+is\s+(?P<speedup>[\d,.TGMKki]+)(?:\s\((?:DRY RUN|BATCH ONLY)\))?$')

    # the first recognized line decides if the input is STDOUT output or a
    # --log-file log (where every line starts with a date, time and process
    # id) and only the line forms of that kind are tried after it. Otherwise
    # a file name in an rsync message (e.g. "<name> is newer") that looks like
    # a line of the other kind is taken as one. Log mode is tentative: the
    # first STDOUT line (never found in a log) switches to STDOUT for good.
    stdout_line_res = (file_line_re, file_line_mac_re, stat1_line_re,
                       stat2_line_re, stat1_line_simple_re, stat2_line_simple_re)
    log_line_res = (file_line_log_re, file_line_log_mac_re, stat_line_log_re,
                    stat1_line_log_v_re, stat2_line_log_v_re, stat3_line_log_v_re)
    log_mode: Optional[bool] = None

    # a non-zero count is followed by the counts by file type. Only the types
    # that occur are listed: (reg: 5, dir: 3, link: 2, dev: 1, special: 1)
    # rsync versions before 3.1.0 only print the count.
    stat_ex_files_type = r'([a-z]+):\s([0123456789]+(?:,[0123456789]+)*)'
    stat_ex_files_types = r'(?:\s\((?P<files_types>' + stat_ex_files_type + r'(?:,\s' + stat_ex_files_type + r')*)\))?$'
    stat_ex_files_type_re = re.compile(stat_ex_files_type)
    stat_ex_files_number_re = re.compile(r'Number\sof\sfiles:\s(?P<files_total>[,0123456789]+)' + stat_ex_files_types)
    stat_ex_files_created_re = re.compile(r'Number\sof\screated\sfiles:\s(?P<files_created_total>[,0123456789]+)' + stat_ex_files_types)
    stat_ex_files_deleted_re = re.compile(r'Number\sof\sdeleted\sfiles:\s(?P<files_deleted>[,0123456789]+)' + stat_ex_files_types)
    stat_ex_files_transferred_re = re.compile(r'Number\sof\s(?:regular\s)?files\stransferred:\s(?P<files_transferred>[,0123456789]+)$')
    # sizes are followed by " bytes" (6.88T bytes, or 6.26Ti bytes with -hh) or on
    # macOS by a unit (3500 kB, or 3418 KiB with -hh)
    stat_ex_size = r'[,.0123456789]+(?:(?:\S|[KMGTPE]i)?(?=\sbytes$)|\s(?:[kMGTPE]|[KMGTPE]i)?B$)'
    stat_ex_files_transferred_size_re = re.compile(r'Total\stransferred\sfile\ssize:\s(?P<files_transferred_size>' + stat_ex_size + r')')
    stat_ex_literal_data_re = re.compile(r'(?:Literal|Unmatched)\sdata:\s(?P<literal_data>' + stat_ex_size + r')')
    stat_ex_matched_data_re = re.compile(r'Matched\sdata:\s(?P<matched_data>' + stat_ex_size + r')')
    stat_ex_file_list_size_re = re.compile(r'File\slist\ssize:\s(?P<file_list_size>[,.0123456789]+(?:\S?|\s(?:[kMGTPE]|[KMGTPE]i)?B))$')
    stat_ex_file_list_generation_time_re = re.compile(r'File\slist\sgeneration\stime:\s(?P<file_list_generation_time>[,.0123456789]+\S?)\sseconds$')
    stat_ex_file_list_transfer_time_re = re.compile(r'File\slist\stransfer\stime:\s(?P<file_list_transfer_time>[,.0123456789]+\S?)\sseconds$')

    for line in data:
        try:
            streaming_line_input_type_check(line)
            if line.endswith('\r\n'):
                line = line[:-2] + '\n'
            elif line.endswith('\r'):
                line = line[:-1]
            output_line: Dict = {}

            # ignore blank lines
            if not line.strip():
                continue

            if log_mode is not False:
                message_line = message_line_re.match(line)
                if any(r.match(line) for r in log_line_res) or (message_line and message_line.group('process')):
                    log_mode = True
                elif any(r.match(line) for r in stdout_line_res) or message_line:
                    log_mode = False

            file_line = None if log_mode else file_line_re.match(line)
            if file_line:
                filename = file_line.group('name')
                meta = file_line.group('meta')

                output_line = {
                    'type': 'file',
                    'filename': filename,
                    'metadata': meta,
                    'update_type': update_type[meta[0]],
                    'file_type': file_type[meta[1]],
                    'checksum_or_value_different': checksum_or_value_different[meta[2]],
                    'size_different': size_different[meta[3]],
                    'modification_time_different': modification_time_different[meta[4]],
                    'permissions_different': permissions_different[meta[5]],
                    'owner_different': owner_different[meta[6]],
                    'group_different': group_different[meta[7]],
                    'acl_different': acl_different[meta[9]],
                    'extended_attribute_different': extended_attribute_different[meta[10]]
                }

                yield output_line if raw else _process(output_line)
                continue

            file_line_mac = None if log_mode else file_line_mac_re.match(line)
            if file_line_mac:
                filename = file_line_mac.group('name')
                meta = file_line_mac.group('meta')

                output_line = {
                    'type': 'file',
                    'filename': filename,
                    'metadata': meta,
                    'update_type': update_type[meta[0]],
                    'file_type': file_type[meta[1]],
                    'checksum_or_value_different': checksum_or_value_different[meta[2]],
                    'size_different': size_different[meta[3]],
                    'modification_time_different': modification_time_different[meta[4]],
                    'permissions_different': permissions_different[meta[5]],
                    'owner_different': owner_different[meta[6]],
                    'group_different': group_different[meta[7]]
                }

                yield output_line if raw else _process(output_line)
                continue

            file_line_log = file_line_log_re.match(line) if log_mode else None
            if file_line_log:
                filename = file_line_log.group('name')
                date = file_line_log.group('date')
                time = file_line_log.group('time')
                process = file_line_log.group('process')
                meta = file_line_log.group('meta')

                # a new process id starts a new run: emit the summary of
                # the previous run
                if process != last_process:
                    last_process = process
                    finished_summary = summary
                    summary = {}
                    yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                output_line = {
                    'type': 'file',
                    'filename': filename,
                    'date': date,
                    'time': time,
                    'process': process,
                    'metadata': meta,
                    'update_type': update_type[meta[0]],
                    'file_type': file_type[meta[1]],
                    'checksum_or_value_different': checksum_or_value_different[meta[2]],
                    'size_different': size_different[meta[3]],
                    'modification_time_different': modification_time_different[meta[4]],
                    'permissions_different': permissions_different[meta[5]],
                    'owner_different': owner_different[meta[6]],
                    'group_different': group_different[meta[7]],
                    'acl_different': acl_different[meta[9]],
                    'extended_attribute_different': extended_attribute_different[meta[10]]
                }

                yield output_line if raw else _process(output_line)
                continue

            file_line_log_mac = file_line_log_mac_re.match(line) if log_mode else None
            if file_line_log_mac:
                filename = file_line_log_mac.group('name')
                date = file_line_log_mac.group('date')
                time = file_line_log_mac.group('time')
                process = file_line_log_mac.group('process')
                meta = file_line_log_mac.group('meta')

                # a new process id starts a new run: emit the summary of
                # the previous run
                if process != last_process:
                    last_process = process
                    finished_summary = summary
                    summary = {}
                    yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                output_line = {
                    'type': 'file',
                    'filename': filename,
                    'date': date,
                    'time': time,
                    'process': process,
                    'metadata': meta,
                    'update_type': update_type[meta[0]],
                    'file_type': file_type[meta[1]],
                    'checksum_or_value_different': checksum_or_value_different[meta[2]],
                    'size_different': size_different[meta[3]],
                    'modification_time_different': modification_time_different[meta[4]],
                    'permissions_different': permissions_different[meta[5]],
                    'owner_different': owner_different[meta[6]],
                    'group_different': group_different[meta[7]]
                }

                yield output_line if raw else _process(output_line)
                continue

            message_line = message_line_re.match(line)
            if message_line and bool(message_line.group('process')) == log_mode:
                output_line = {
                    'type': 'file',
                    'filename': message_line.group('name')
                }

                # log file lines have a date, time, and process prefix
                if message_line.group('process'):
                    process = message_line.group('process')

                    # a new process id starts a new run: emit the summary of
                    # the previous run
                    if process != last_process:
                        last_process = process
                        finished_summary = summary
                        summary = {}
                        yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                    output_line.update({
                        'date': message_line.group('date'),
                        'time': message_line.group('time'),
                        'process': process
                    })

                output_line.update({
                    'metadata': message_line.group('meta').rstrip(),
                    'update_type': update_type['*'],
                    'file_type': None,
                    'checksum_or_value_different': None,
                    'size_different': None,
                    'modification_time_different': None,
                    'permissions_different': None,
                    'owner_different': None,
                    'group_different': None,
                    'acl_different': None,
                    'extended_attribute_different': None
                })

                yield output_line if raw else _process(output_line)
                continue

            stat1_line = None if log_mode else stat1_line_re.match(line)
            if stat1_line:
                summary.update({
                    'type': 'summary',
                    'sent': stat1_line.group('sent'),
                    'received': stat1_line.group('received'),
                    'bytes_sec': stat1_line.group('bytes_sec')
                })
                continue

            stat2_line = None if log_mode else stat2_line_re.match(line)
            if stat2_line:
                summary['total_size'] = stat2_line.group('total_size')
                summary['speedup'] = stat2_line.group('speedup')

                # this is the last line of a run on STDOUT: emit the summary
                # so it is not held until the end of the next run
                output_line = summary
                summary = {}
                yield output_line if raw else _process(output_line)
                continue

            stat1_line_simple = None if log_mode else stat1_line_simple_re.match(line)
            if stat1_line_simple:
                summary.update({
                    'type': 'summary',
                    'sent': stat1_line_simple.group('sent'),
                    'received': stat1_line_simple.group('received'),
                    'bytes_sec': stat1_line_simple.group('bytes_sec')
                })
                continue

            stat2_line_simple = None if log_mode else stat2_line_simple_re.match(line)
            if stat2_line_simple:
                summary['total_size'] = stat2_line_simple.group('total_size')
                summary['speedup'] = stat2_line_simple.group('speedup')

                # this is the last line of a run on STDOUT: emit the summary
                # so it is not held until the end of the next run
                output_line = summary
                summary = {}
                yield output_line if raw else _process(output_line)
                continue

            stat_line_log = stat_line_log_re.match(line) if log_mode else None
            if stat_line_log:
                # a new process id without file lines is a new run
                if stat_line_log.group('process') != last_process:
                    last_process = stat_line_log.group('process')
                    finished_summary = summary
                    summary = {}
                    yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                summary.update({
                    'type': 'summary',
                    'date': stat_line_log.group('date'),
                    'time': stat_line_log.group('time'),
                    'process': stat_line_log.group('process'),
                    'sent': stat_line_log.group('sent'),
                    'received': stat_line_log.group('received'),
                    'total_size': stat_line_log.group('total_size')
                })
                continue

            stat1_line_log_v = stat1_line_log_v_re.match(line) if log_mode else None
            if stat1_line_log_v:
                if stat1_line_log_v.group('process') != last_process:
                    last_process = stat1_line_log_v.group('process')
                    finished_summary = summary
                    summary = {}
                    yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                summary.update({
                    'type': 'summary',
                    'date': stat1_line_log_v.group('date'),
                    'time': stat1_line_log_v.group('time'),
                    'process': stat1_line_log_v.group('process'),
                    'matches': stat1_line_log_v.group('matches'),
                    'hash_hits': stat1_line_log_v.group('hash_hits'),
                    'false_alarms': stat1_line_log_v.group('false_alarms'),
                    'data': stat1_line_log_v.group('data')
                })
                continue

            stat2_line_log_v = stat2_line_log_v_re.match(line) if log_mode else None
            if stat2_line_log_v:
                if stat2_line_log_v.group('process') != last_process:
                    last_process = stat2_line_log_v.group('process')
                    finished_summary = summary
                    summary = {}
                    yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                summary['type'] = 'summary'
                summary['sent'] = stat2_line_log_v.group('sent')
                summary['received'] = stat2_line_log_v.group('received')
                summary['bytes_sec'] = stat2_line_log_v.group('bytes_sec')
                continue

            stat3_line_log_v = stat3_line_log_v_re.match(line) if log_mode else None
            if stat3_line_log_v:
                if stat3_line_log_v.group('process') != last_process:
                    last_process = stat3_line_log_v.group('process')
                    finished_summary = summary
                    summary = {}
                    yield from _flush_summary(finished_summary, raw, ignore_exceptions)

                summary['type'] = 'summary'
                summary['total_size'] = stat3_line_log_v.group('total_size')
                summary['speedup'] = stat3_line_log_v.group('speedup')
                continue

            # extra stats lines when using rsync --stats or --info=stats[1-3]
            stat_ex_files_number_v = stat_ex_files_number_re.match(line)
            if stat_ex_files_number_v:
                files_total = stat_ex_files_number_v.group('files_total')
                files_types = stat_ex_files_number_v.group('files_types')
                summary['total_files'] = files_total
                if files_types is not None or files_total == '0':
                    files_counts = dict(stat_ex_files_type_re.findall(files_types or ''))
                    summary['regular_files'] = files_counts.get('reg', '0')
                    summary['dir_files'] = files_counts.get('dir', '0')
                continue

            stat_ex_files_created_v = stat_ex_files_created_re.match(line)
            if stat_ex_files_created_v:
                files_total = stat_ex_files_created_v.group('files_created_total')
                files_types = stat_ex_files_created_v.group('files_types')
                summary['total_created_files'] = files_total
                if files_types is not None or files_total == '0':
                    files_counts = dict(stat_ex_files_type_re.findall(files_types or ''))
                    summary['created_regular_files'] = files_counts.get('reg', '0')
                    summary['created_dir_files'] = files_counts.get('dir', '0')
                continue

            stat_ex_files_deleted_v = stat_ex_files_deleted_re.match(line)
            if stat_ex_files_deleted_v:
                summary['deleted_files'] = stat_ex_files_deleted_v.group('files_deleted')
                continue

            stat_ex_files_transferred_v = stat_ex_files_transferred_re.match(line)
            if stat_ex_files_transferred_v:
                summary['transferred_files'] = stat_ex_files_transferred_v.group('files_transferred')
                continue

            stat_ex_files_transferred_size_v = stat_ex_files_transferred_size_re.match(line)
            if stat_ex_files_transferred_size_v:
                summary['transferred_file_size'] = stat_ex_files_transferred_size_v.group('files_transferred_size')
                continue

            stat_ex_literal_data_v = stat_ex_literal_data_re.match(line)
            if stat_ex_literal_data_v:
                summary['literal_data'] = stat_ex_literal_data_v.group('literal_data')
                continue

            stat_ex_matched_data_v = stat_ex_matched_data_re.match(line)
            if stat_ex_matched_data_v:
                summary['matched_data'] = stat_ex_matched_data_v.group('matched_data')
                continue

            stat_ex_file_list_size_v = stat_ex_file_list_size_re.match(line)
            if stat_ex_file_list_size_v:
                summary['file_list_size'] = stat_ex_file_list_size_v.group('file_list_size')
                continue

            stat_ex_file_list_generation_time_v = stat_ex_file_list_generation_time_re.match(line)
            if stat_ex_file_list_generation_time_v:
                summary['file_list_generation_time'] = stat_ex_file_list_generation_time_v.group('file_list_generation_time')
                continue

            stat_ex_file_list_transfer_time_v = stat_ex_file_list_transfer_time_re.match(line)
            if stat_ex_file_list_transfer_time_v:
                summary['file_list_transfer_time'] = stat_ex_file_list_transfer_time_v.group('file_list_transfer_time')
                continue

        except Exception as e:
            yield raise_or_yield(ignore_exceptions, e, line)

    # gather final item
    try:
        if summary:
            yield summary if raw else _process(summary)

    except Exception as e:
        yield raise_or_yield(ignore_exceptions, e, '')

    # unused return for Mypy
    return []
