[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.find"></a>

# jc.parsers.find

jc - JSON Convert `find` command output parser

This parser returns a list of objects by default and a list of strings if
the `--raw` option is used.

> Note: Output lines that start with `find: ` are treated as error
> messages, so a path that starts with `find: ` is reported as an error.
> Use `./` paths (e.g. `find ./dir`) to avoid this.

Usage (cli):

    $ find | jc --find

Usage (module):

    import jc
    result = jc.parse('find', find_command_output)

Schema:

    [
      {
        "path":           string,
        "node":           string,
        "error":          string,
        "link_to":        string,       # [0]
        "inode":          integer,      # [1]
        "blocks":         integer,      # [1]
        "flags":          string,       # [1]
        "links":          integer,      # [1]
        "owner":          string,       # [1]
        "group":          string,       # [1]
        "size":           integer,      # [1]
        "major_number":   integer,      # [2]
        "minor_number":   integer,      # [2]
        "date":           string        # [1]
      }
    ]

    [0] only exists for symbolic links if -ls is used
    [1] only exists if -ls is used
    [2] only exists for block (b) and character (c) device entries if -ls is
        used, in place of size

Examples:

    $ find | jc --find -p
    [
        {
          "path": "./directory"
          "node": "filename"
        },
        {
          "path": "./anotherdirectory"
          "node": "anotherfile"
        },
        {
          "path":   null
          "node":   null
          "error":  "find: './inaccessible': Permission denied"
        }
        ...
    ]

    $ find . -ls | jc --find -p
    [
      {
        "path": "./docs",
        "node": "read me.txt",
        "inode": 2605316,
        "blocks": 4,
        "flags": "-rw-r--r--",
        "links": 1,
        "owner": "root",
        "group": "root",
        "size": 120,
        "date": "Dec 30 19:55"
      },
      ...
    ]

    $ find | jc --find -p -r
    [
      "./templates/readme_template",
      "./templates/manpage_template",
      "./.github/workflows/pythonapp.yml",
      ...
    ]

<a id="jc.parsers.find.parse"></a>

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

    List of raw strings or
    List of Dictionaries of processed structured data

### Parser Information
Compatibility:  linux

Source: [`jc/parsers/find.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/find.py)

Version 1.2 by Solomon Leang (solomonleang@gmail.com)
