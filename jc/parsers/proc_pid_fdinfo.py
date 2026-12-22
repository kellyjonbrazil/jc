r"""jc - JSON Convert `/proc/<pid>/fdinfo/<fd>` file parser

Usage (cli):

    $ cat /proc/1/fdinfo/5 | jc --proc

or

    $ jc /proc/1/fdinfo/5

or

    $ cat /proc/1/fdinfo/5 | jc --proc-pid-fdinfo

Usage (module):

    import jc
    result = jc.parse('proc', proc_pid_fdinfo_file)

or

    import jc
    result = jc.parse('proc_pid_fdinfo', proc_pid_fdinfo_file)

Schema:

Any unspecified fields are strings.

    {
      "pos":                        integer,
      "flags":                      integer,  # [0]
      "mnt_id":                     integer,
      "scm_fds":                    string,
      "ino":                        integer,
      "lock": [
                                    string
      ],
      "epoll": [
        {
          "tfd":                    integer,
          "events":                 string,
          "data":                   string,
          "pos":                    integer,
          "ino":                    string,
          "sdev":                   string
        }
      ],
      "inotify": [
        {
          "wd":                     integer,  # [1]
          "ino":                    string,
          "sdev":                   string,
          "mask":                   string,
          "ignored_mask":           string,
          "fhandle-bytes":          string,
          "fhandle-type":           string,
          "f_handle":               string
        }
      ],
      "fanotify": {
        "flags":                    string,
        "event-flags":              string,
        "marks": [
          {
            "mnt_id":               string,
            "mnt_ns":               string,
            "mflags":               string,
            "mask":                 string,
            "ignored_mask":         string,
            "ino":                  string,
            "sdev":                 string,
            "fhandle-bytes":        string,
            "fhandle-type":         string,
            "f_handle":             string
          }
        ]
      },
      "clockid":                    integer,
      "ticks":                      integer,
      "settime flags":              integer,  # [0]
      "it_value": [
                                    integer
      ],
      "it_interval": [
                                    integer
      ],
      "sqes": [
        {
          "index":                  integer,
          "opcode":                 string,
          "fd":                     integer,
          "flags":                  string,
          "off":                    integer,
          "addr":                   string,
          "rw_flags":               string,
          "buf_index":              integer,
          "user_data":              integer,
          "e0":                     string,   # [2]
          "error":                  string    # [3]
        }
      ],
      "cqes": [
        {
          "index":                  integer,
          "user_data":              integer,
          "res":                    integer,
          "flags":                  string,   # [4]
          "extra1":                 integer,  # [2]
          "extra2":                 integer   # [2]
        }
      ],
      "user_files": [
        {
          "index":                  integer,
          "name":                   string    # [5]
        }
      ],
      "user_bufs": [
        {
          "index":                  integer,
          "address":                string/null,
          "length":                 integer/null
        }
      ],
      "personalities": [                      # [6]
        {
          "id":                     integer,
          "Uid": [
                                    integer
          ],
          "Gid": [
                                    integer
          ],
          "Groups": [
                                    integer
          ],
          "CapEff":                 string
        }
      ],
      "poll_list": [
        {
          "op":                     integer,
          "task_works":             integer
        }
      ],
      "cq_overflow_list": [                   # [7]
        {
          "user_data":              integer,
          "res":                    integer,
          "flags":                  string
        }
      ]
    }

    [0] converted from octal
    [1] converted from hexadecimal
    [2] io_uring with 128-byte SQEs: e0 to e7. 32-byte CQEs: extra1 and
        extra2
    [3] only the index and error are present for an entry the kernel
        reports as invalid
    [4] `flag` before Linux 6.19
    [5] before Linux 6.14: the file name without its directory, or
        `<none>` for an empty slot. Since Linux 6.14: the full path, with
        space, tab, newline and backslash as `\ooo` octal escapes
    [6] Linux 6.15 and older
    [7] Linux 6.1 and newer

Examples:

    $ cat /proc/1/fdinfo/5 | jc --proc -p
    {
      "pos": 0,
      "flags": 526336,
      "mnt_id": 19,
      "ino": 84,
      "inotify": [
        {
          "wd": 11,
          "ino": "9360d8",
          "sdev": "fc00000",
          "mask": "2",
          "ignored_mask": "0",
          "fhandle-bytes": "c",
          "fhandle-type": "81",
          "f_handle": "d8609300000000000ab79f4e"
        },
        {
          "wd": 10,
          "ino": "9360d7",
          "sdev": "fc00000",
          "mask": "2",
          "ignored_mask": "0",
          "fhandle-bytes": "c",
          "fhandle-type": "81",
          "f_handle": "d7609300000000005bcd4b8d"
        }
      ]
    }

    $ cat /proc/1/fdinfo/5 | jc --proc -p -r
    {
      "pos": "0",
      "flags": "02004000",
      "mnt_id": "19",
      "ino": "84",
      "inotify": [
        {
          "wd": "b",
          "ino": "9360d8",
          "sdev": "fc00000",
          "mask": "2",
          "ignored_mask": "0",
          "fhandle-bytes": "c",
          "fhandle-type": "81",
          "f_handle": "d8609300000000000ab79f4e"
        },
        {
          "wd": "a",
          "ino": "9360d7",
          "sdev": "fc00000",
          "mask": "2",
          "ignored_mask": "0",
          "fhandle-bytes": "c",
          "fhandle-type": "81",
          "f_handle": "d7609300000000005bcd4b8d"
        }
      ]
    }
"""
import re
from typing import Dict, List, Optional
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '2.1'
    description = '`/proc/<pid>/fdinfo/<fd>` file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    tags = ['file']
    hidden = True


__version__ = info.version

# io_uring files: header line names and the list each one's entries go in
IO_URING_LISTS = {
    'SQEs': 'sqes',
    'CQEs': 'cqes',
    'UserFiles': 'user_files',
    'UserBufs': 'user_bufs',
    'Personalities': 'personalities',
    'PollList': 'poll_list',
    'CqOverflowList': 'cq_overflow_list'
}

IO_URING_INT_FIELDS = {
    'sqes': {'index', 'fd', 'off', 'buf_index', 'user_data'},
    'cqes': {'index', 'user_data', 'res', 'extra1', 'extra2'},
    'user_files': {'index'},
    'user_bufs': {'index', 'length'},
    'personalities': {'id'},
    'poll_list': {'op', 'task_works'},
    'cq_overflow_list': {'user_data', 'res'}
}

# the kernel prints each entry as '%5u: ...'
IO_URING_ENTRY_RE = re.compile(r'( *)([0-9]+): ')

# personality ids are printed as '%5d'
IO_URING_ID_RE = re.compile(r'( *)([0-9]+)$')


def _io_uring_entry(list_key: str, line: str) -> Optional[Dict]:
    """Return an io_uring list entry from a '%5u: ...' line, or None."""
    entry_match = IO_URING_ENTRY_RE.match(line)
    if not entry_match:
        return None

    spaces, index = entry_match.groups()
    if len(spaces) + len(index) != max(5, len(index)):
        return None

    entry: Dict = {'index': index}
    rest = line[entry_match.end():]

    if list_key == 'user_files':
        entry['name'] = rest

    elif list_key == 'user_bufs':
        address, sep, length = rest.partition('/')
        entry['address'] = address if sep else None
        entry['length'] = length if sep else None

    else:
        # 'opcode:NOP, fd:-1, ... buf_index:0 user_data:8'
        tokens = [x.rstrip(',') for x in rest.split()]
        if tokens and all(':' in x for x in tokens):
            for token in tokens:
                key, val = token.split(':', maxsplit=1)
                entry.setdefault(key, val)
        else:
            entry['error'] = rest

    return entry


def _to_int(value: str) -> Optional[int]:
    """Return a decimal string as an integer, or None."""
    try:
        return int(value)
    except ValueError:
        return None


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    root_int_list = {'pos', 'mnt_id', 'ino', 'clockid', 'ticks', 'size', 'count'}
    root_octal_list = {'flags', 'settime flags'}
    epoll_int_list = {'tfd', 'pos'}
    inotify_hex_list = {'wd'}

    for key, val in proc_data.items():
        if key in root_int_list:
            proc_data[key] = int(val)

        if key in root_octal_list:
            proc_data[key] = int(val, 8)

    for item in proc_data.get('epoll', []):
        for key, val in item.items():
            if key in epoll_int_list:
                item[key] = int(val)

    for item in proc_data.get('inotify', []):
        for key, val in item.items():
            if key in inotify_hex_list:
                item[key] = int(val, 16)

    for list_key, int_list in IO_URING_INT_FIELDS.items():
        items = proc_data.get(list_key)
        if not isinstance(items, list):
            continue

        for item in items:
            for key, val in item.items():
                if key in int_list and val is not None:
                    item[key] = _to_int(val)

    personalities = proc_data.get('personalities')
    for item in personalities if isinstance(personalities, list) else []:
        for key in ('Uid', 'Gid', 'Groups'):
            if isinstance(item.get(key), list):
                item[key] = [_to_int(x) for x in item[key]]

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> Dict:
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

    raw_output: Dict = {}
    split_me = {'it_value:', 'it_interval:'}
    io_uring_list = ''
    file_entries: List[Dict] = []

    if jc.utils.has_data(data):

        for line in filter(None, jc.utils.splitlines(data)):

            # io_uring files: '  key=value, ...' entries below the PollList
            # and CqOverflowList lines
            if io_uring_list in ('poll_list', 'cq_overflow_list'):
                if line.startswith('  '):
                    entry = {}
                    for token in line.split(', '):
                        key, sep, val = token.strip().partition('=')
                        if sep:
                            entry.setdefault(key, val)
                    if entry:
                        raw_output[io_uring_list].append(entry)
                    continue

                io_uring_list = ''

            # io_uring files: a '%5d' id line, then tab-indented fields, for
            # each personality below the Personalities line
            elif io_uring_list == 'personalities':
                entries = raw_output[io_uring_list]
                id_match = IO_URING_ID_RE.match(line)

                if id_match and len(line) == max(5, len(id_match.group(2))):
                    entries.append({'id': id_match.group(2)})
                    continue

                if line.startswith('\t') and ':' in line and entries:
                    key, val = line.split(':', maxsplit=1)
                    key = key.strip()
                    if key in ('Uid', 'Gid', 'Groups'):
                        entries[-1].setdefault(key, val.split())
                    else:
                        entries[-1].setdefault(key, val.strip())
                    continue

                io_uring_list = ''

            # io_uring files: numbered entries below the SQEs, CQEs,
            # UserFiles and UserBufs lines
            elif io_uring_list:
                entries = raw_output[io_uring_list]
                entry = _io_uring_entry(io_uring_list, line)

                if entry and (io_uring_list != 'user_files' or not entries
                              or int(entry['index']) > int(entries[-1]['index'])):
                    if io_uring_list == 'user_files':
                        entry['name'] = [entry['name']]
                        file_entries.append(entry)
                    entries.append(entry)
                    continue

                # before Linux 6.14 file names are printed as is, so any
                # other line up to UserBufs is part of the previous name
                if io_uring_list == 'user_files' and entries and not line.startswith('UserBufs:\t'):
                    entries[-1]['name'].append(line)
                    continue

                io_uring_list = ''

            # epoll files
            if line.startswith('tfd:'):
                line_match = re.findall(r'(?<!\S)(?P<key>\S+):(?:\s+)?(?P<val>\S+s*)', line)
                if line_match:
                    raw_output.setdefault('epoll', []).append(
                        {k.strip(): v.strip() for k, v in line_match}
                    )
                continue

            # inotify files: one line per watch
            if line.startswith('inotify'):
                split_line = line[8:].split()
                watch = {}
                for item in split_line:
                    k, v = item.split(':', maxsplit=1)
                    watch[k] = v
                raw_output.setdefault('inotify', []).append(watch)
                continue

            # fanotify files: one group flags line, then one line per mark
            if line.startswith('fanotify'):
                split_line = line[9:].split()
                fanotify = raw_output.setdefault('fanotify', {})

                if split_line and split_line[0].startswith('flags:'):
                    fanotify_obj = fanotify
                else:
                    fanotify_obj = {}

                for item in split_line:
                    k, v = item.split(':', maxsplit=1)
                    fanotify_obj[k] = v

                marks = fanotify.setdefault('marks', [])
                if fanotify_obj is not fanotify:
                    marks.append(fanotify_obj)
                continue

            # file locks: one line per lock
            if line.startswith('lock:'):
                raw_output.setdefault('lock', []).append(line[5:].strip())
                continue

            # a line without a key, such as an unknown io_uring list entry
            if ':' not in line:
                continue

            # timerfd files
            if line.split()[0] in split_me:
                split_line = line.replace(':', '').replace('(', '').replace(')', '').replace(',', '').split()
                raw_output.setdefault(split_line[0], [int(x) for x in split_line[1:]])
                continue

            key, val = line.split(':', maxsplit=1)
            key = key.strip()

            # the kernel prints its own fields (pos, flags, mnt_id, ino) first,
            # so a later line with the same name does not replace the value
            raw_output.setdefault(key, val.strip())

            if key in IO_URING_LISTS:
                io_uring_list = IO_URING_LISTS[key]
                if not isinstance(raw_output.get(io_uring_list), list):
                    raw_output[io_uring_list] = []

            continue

        for entry in file_entries:
            entry['name'] = '\n'.join(entry['name'])

    return raw_output if raw else _process(raw_output)
