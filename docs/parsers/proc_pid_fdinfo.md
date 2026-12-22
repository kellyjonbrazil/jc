[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.proc_pid_fdinfo"></a>

# jc.parsers.proc_pid_fdinfo

jc - JSON Convert `/proc/<pid>/fdinfo/<fd>` file parser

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

<a id="jc.parsers.proc_pid_fdinfo.parse"></a>

### parse

```python
def parse(data: str, raw: bool = False, quiet: bool = False) -> Dict
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    Dictionary. Raw or processed structured data.

### Parser Information
Compatibility:  linux

Source: [`jc/parsers/proc_pid_fdinfo.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/proc_pid_fdinfo.py)

Version 2.1 by Kelly Brazil (kellyjonbrazil@gmail.com)
