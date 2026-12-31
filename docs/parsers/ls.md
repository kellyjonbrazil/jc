[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.ls"></a>

# jc.parsers.ls

jc - JSON Convert `ls` and `vdir` command output parser

Options supported:
- `lbaR1Z`
- `--time-style=full-iso`
- `--time-style=long-iso`
- `T` (macOS and BSD)

Block (`b`) and character (`c`) device entries report `major_number` and
`minor_number` instead of `size`, since `ls` prints the device's major and
minor numbers in that column rather than a byte count.

Entries that `ls` cannot stat (e.g. `-????????? ? ? ? ?  ? name`) report
`null` for `links`, `owner`, `group`, `size`, and `date`.

Extended attribute lines (`-@`) and access control list lines (`-e`), which
macOS prints below an entry, are reported in the `extended_attributes` and
`acl` fields of that entry.

A time that `ls` cannot convert to a date is printed as a number of seconds
since the epoch (e.g. `9223372036854775807`). It is reported as is in `date`,
and `epoch` and `epoch_utc` are `null`.

Only symbolic link (`l`) entries have a `link_to` field. The filename is
split at the first ` -> `, so a link whose name contains ` -> ` reports
the rest of its name as part of `link_to`.

`--time-style=iso` is not supported since its date field is a different
width depending on how old each file is, which this parser cannot detect
reliably. Use `--time-style=long-iso` or `--time-style=full-iso` instead.

> Note: The `-b` option of `ls` should be used to correctly parse
> filenames that include newline characters. Since `ls` does not encode
> newlines in filenames when outputting to a pipe it will cause `jc` to see
> multiple files instead of a single file if `-b` is not used. `-l` without
> `-b` handles most of these filenames, but not when only files (no
> directories) are listed, since there is no `total` line to identify the
> output as `ls -l` output. Alternatively, `vdir` can be used, which is the
> same as running `ls -lb`.

> Note: Long listings need the owner and group columns. Listings without
> one or both of them (e.g. `ls -g`, `ls -o`, or `ls -lG` with GNU `ls`)
> raise a `ParseError`. So do long listings with inode numbers or block counts
> (e.g. `ls -li` or `ls -ls`).

The `epoch` calculated timestamp field is naive. (i.e. based on the local
time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is only
available if the timezone field is UTC.

Usage (cli):

    $ ls | jc --ls

or

    $ jc ls

Usage (module):

    import jc
    result = jc.parse('ls', ls_command_output)

Schema:

    [
      {
        "filename":     string,
        "flags":        string,
        "links":        integer,
        "parent":       string,
        "owner":        string,
        "group":        string,
        "file_flags": [              # [0]
                        string
        ],
        "security_context": string,  # [7]
        "size":         integer,
        "size_bytes":   integer,     # [4]
        "major_number": integer,     # [1]
        "minor_number": integer,     # [1]
        "date":         string,
        "epoch":        integer,     # [2]
        "epoch_utc":    integer,     # [3]
        "extended_attributes": [     # [5]
          {
            "name":       string,
            "size":       integer,
            "size_bytes": integer    # [4]
          }
        ],
        "acl": [                     # [6]
                        string
        ]
      }
    ]

    [0] only exists if the file flags column is printed (e.g. `ls -lO`
        on macOS). Empty if the entry has no flags.
    [1] only exists for block (b) and character (c) device entries,
        in place of size. A single device number, as printed on macOS
        (e.g. 0x3000002), is split into both numbers.
    [2] naive timestamp if date field exists and can be converted.
    [3] timezone aware timestamp if date field is in UTC and can
        be converted.
    [4] only exists if the size is printed with a unit (e.g. `ls -lh`),
        since `size` is then only the number before it. This is not the
        exact size, since `ls` rounds it. M and larger units are read as
        powers of 1024, so the value is too high if `--si` is used.
    [5] only exists if extended attributes are printed below the entry
        (`ls -l@` on macOS). size_bytes only exists as described in [4].
    [6] only exists if an access control list is printed below the entry
        (`ls -le` on macOS)
    [7] only exists if the security context column is printed (`ls -lZ` on
        Linux). Null if the entry has no security context.

Examples:

    $ ls /usr/bin | jc --ls -p
    [
      {
        "filename": "apropos"
      },
      {
        "filename": "arch"
      },
      ...
    ]

    $ ls -l /usr/bin | jc --ls -p
    [
      {
        "filename": "apropos",
        "link_to": "whatis",
        "flags": "lrwxrwxrwx.",
        "links": 1,
        "owner": "root",
        "group": "root",
        "size": 6,
        "date": "Aug 15 10:53"
      },
      {
        "filename": "ar",
        "flags": "-rwxr-xr-x.",
        "links": 1,
        "owner": "root",
        "group": "root",
        "size": 62744,
        "date": "Aug 8 16:14"
      },
      ...
    ]

    $ ls -l /usr/bin | jc --ls -p -r
    [
      {
        "filename": "apropos",
        "link_to": "whatis",
        "flags": "lrwxrwxrwx.",
        "links": "1",
        "owner": "root",
        "group": "root",
        "size": "6",
        "date": "Aug 15 10:53"
      },
      {
        "filename": "arch",
        "flags": "-rwxr-xr-x.",
        "links": "1",
        "owner": "root",
        "group": "root",
        "size": "33080",
        "date": "Aug 19 23:25"
      },
      ...
    ]

    $ ls -l /dev | jc --ls -p
    [
      {
        "filename": "null",
        "flags": "crw-rw-rw-",
        "links": 1,
        "owner": "root",
        "group": "root",
        "major_number": 1,
        "minor_number": 3,
        "date": "Sep 16 08:00"
      },
      ...
    ]

<a id="jc.parsers.ls.parse"></a>

### parse

```python
def parse(data, raw=False, quiet=False)
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    List of Dictionaries. Raw or processed structured data.

### Parser Information
Compatibility:  linux, darwin, cygwin, aix, freebsd

Source: [`jc/parsers/ls.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/ls.py)

Version 1.17 by Kelly Brazil (kellyjonbrazil@gmail.com)
