[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.sevenzip"></a>

# jc.parsers.sevenzip

jc - JSON Convert `7z l -slt` command output parser

> Note: Only the technical information switch (`-slt`) of the `l` (list)
> command is supported.
>
> 7-Zip 16.02 prints line breaks in file names and comments as they are, so
> these cannot be read reliably. Newer versions do not have this problem,
> except for an archive comment that contains a `Listing archive: ` line.

Usage (cli):

    $ 7z l -slt archive.7z | jc --sevenzip

or

    $ jc 7z l -slt archive.7z

Usage (module):

    import jc
    result = jc.parse('sevenzip', sevenzip_output)

Schema:

    [
      {
        "archive":              string,
        "type":                 string/null,
        "physical_size":        integer/null,
        "headers_size":         integer/null,
        "method":               string/null,
        "solid":                boolean/null,
        "blocks":               integer/null,
        "code_page":            string/null,
        "comment":              string/null,
        "volumes":              integer/null,
        "total_physical_size":  integer/null,
        "streams":              integer/null,
        "tail_size":            integer/null,
        "<property>":           string/null,     # [0]
        "files": [
          {
            "path":                 string,      # [1]
            "folder":               boolean/null,
            "size":                 integer/null,
            "packed_size":          integer/null,
            "modified":             string/null,
            "created":              string/null,
            "accessed":             string/null,
            "attributes":           string/null,
            "mode":                 string/null,
            "user":                 string/null,
            "group":                string/null,
            "user_id":              integer/null,
            "group_id":             integer/null,
            "symbolic_link":        string/null,
            "hard_link":            string/null,
            "device_major":         integer/null,
            "device_minor":         integer/null,
            "crc":                  string/null,
            "encrypted":            boolean/null,
            "comment":              string/null,
            "method":               string/null,
            "block":                integer/null,
            "host_os":              string/null,
            "version":              string/null,
            "volume_index":         integer/null,
            "offset":               integer/null,
            "<property>":           string/null  # [0]
          }
        ]
      }
    ]

    Only the properties that 7-Zip prints are included.

    [0] any other property, with its name in snake case
    [1] missing if the archive does not store a file name (e.g. xz)

Examples:

    $ 7z l -slt hello.7z | jc --sevenzip -p
    [
      {
        "archive": "hello.7z",
        "type": "7z",
        "physical_size": 138,
        "headers_size": 122,
        "method": "LZMA2:12",
        "solid": false,
        "blocks": 1,
        "files": [
          {
            "path": "hello.txt",
            "size": 12,
            "packed_size": 16,
            "modified": "2026-12-28 12:56:39",
            "attributes": "A_ -rw-r--r--",
            "crc": "AF083B2D",
            "encrypted": false,
            "method": "LZMA2:12",
            "block": 0
          }
        ]
      }
    ]

    $ 7z l -slt hello.7z | jc --sevenzip -p -r
    [
      {
        "archive": "hello.7z",
        "type": "7z",
        "physical_size": "138",
        "headers_size": "122",
        "method": "LZMA2:12",
        "solid": "-",
        "blocks": "1",
        "files": [
          {
            "path": "hello.txt",
            "size": "12",
            "packed_size": "16",
            "modified": "2026-12-28 12:56:39",
            "attributes": "A_ -rw-r--r--",
            "crc": "AF083B2D",
            "encrypted": "-",
            "method": "LZMA2:12",
            "block": "0"
          }
        ]
      }
    ]

<a id="jc.parsers.sevenzip.parse"></a>

### parse

```python
def parse(data: str,
          raw: bool = False,
          quiet: bool = False) -> List[Dict[str, Any]]
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    List of Dictionaries. Raw or processed structured data.

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/sevenzip.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/sevenzip.py)

Version 1.1 by aakashkamdi (https://github.com/aakashkamdi)
