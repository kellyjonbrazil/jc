[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.git_log_s"></a>

# jc.parsers.git_log_s

jc - JSON Convert `git log` command output streaming parser

> This streaming parser outputs JSON Lines (cli) or returns an Iterable of
> Dictionaries (module)

Can be used with the following format options:
- `oneline`
- `short`
- `medium`
- `full`
- `fuller`

Additional options supported:
- `--stat`
- `--shortstat`
- `--numstat`
- `--name-status`
- `--patch`

> Note: Options that print other lines are not supported and give an error
> (e.g. `git log --graph`, `--color=always`, `-z`, `--name-only`, or `--raw`).

The `epoch` calculated timestamp field is naive. (i.e. based on the
local time of the system the parser is run on)

The `epoch_utc` calculated timestamp field is timezone-aware and is
only available if the timezone field is UTC.

> Note: File names that git quotes (e.g. non-ASCII characters) are
> decoded to the actual name.

> Note: File name bytes that are not valid UTF-8 are shown as `\xNN`
> escapes, so the name can look the same as one containing that text.

Usage (cli):

    $ git log | jc --git-log-s

Usage (module):

    import jc

    result = jc.parse('git_log_s', git_log_command_output.split('\n'))
    for item in result:
        # do something

Schema:

    {
      "commit":               string,
      "refs":                 string,        # [8]
      "author":               string/null,
      "author_email":         string/null,
      "date":                 string,
      "epoch":                integer,       # [0]
      "epoch_utc":            integer,       # [1]
      "commit_by":            string/null,
      "commit_by_email":      string/null,
      "commit_by_date":       string,
      "message":              string,
      "notes": [                             # [5]
        {
          "ref":              string/null,   # [6]
          "text":             string
        }
      ],
      "patch":                string,        # [4]
      "stats" : {
        "files_changed":      integer,
        "insertions":         integer,
        "deletions":          integer,
        "files": [
                              string
        ],
        "file_stats": [
          {
            "name":           string,        # [7]
            "lines_changed":  integer,       # [2]
            "insertions":     integer,       # [3]
            "deletions":      integer,       # [3]
            "status":         string,        # [9]
            "similarity":     integer,       # [10]
            "old_name":       string         # [10]
          }
        ]
      }

      # below object only exists if using -qq or ignore_exceptions=True
      "_jc_meta": {
        "success":      boolean,     # false if error parsing
        "error":        string,      # exists if "success" is false
        "line":         string       # exists if "success" is false
      }
    }

    [0] naive timestamp if "date" field is parsable, else null
    [1] timezone aware timestamp available for UTC, else null
    [2] only available with `--stat`
    [3] only available with `--numstat`. null for binary files
    [4] only available with `--patch`. Raw unified diff for the commit,
        absent if the commit has no patch. Binary diffs are kept as-is
        (e.g. "Binary files ... differ")
    [5] git notes shown by `git log`. Only available if the commit has
        notes. Not included in "message"
    [6] null for the default notes ref (`Notes:`), else the ref name
        shown in `Notes (<ref>):`
    [7] with `--stat`, a name that starts with three or more spaces or
        ends with spaces is not shown exactly
    [8] ref names of the commit as shown with `--decorate`. Only available
        if git printed them. With the `oneline` formats they stay at the
        start of "message"
    [9] only available with `--name-status`: A (added), C (copied),
        D (deleted), M (modified), R (renamed), T (type changed), U
        (unmerged), X (unknown) or B (broken). One letter for each parent
        for a merge commit with `-c` or `--cc`
    [10] only available with `--name-status` for copied and renamed
        files. similarity is a percent value (the dissimilarity for a
        modified file, which git only prints with `-B`)

Examples:

    $ git log | jc --git-log-s
    {"commit":"a730ae18c8e81c5261db132df73cd74f272a0a26","author":"Kelly...}
    {"commit":"930bf439c06c48a952baec05a9896c8d92b7693e","author":"Kelly...}
    ...

<a id="jc.parsers.git_log_s.parse"></a>

### parse

```python
def parse(data: Iterable[str],
          raw: bool = False,
          quiet: bool = False,
          ignore_exceptions: bool = False) -> Iterable[Dict] | tuple
```

Main text parsing generator function. Returns an iterable object.

Parameters:

    data:              (iterable)  line-based text data to parse
                                   (e.g. sys.stdin or str.split('\n'))

    raw:               (boolean)   unprocessed output if True
    quiet:             (boolean)   suppress warning messages if True
    ignore_exceptions: (boolean)   ignore parsing exceptions if True


Returns:

    Iterable of Dictionaries

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/git_log_s.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/git_log_s.py)

Version 1.11 by Kelly Brazil (kellyjonbrazil@gmail.com)
