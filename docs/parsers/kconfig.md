[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.kconfig"></a>

# jc.parsers.kconfig

jc - JSON Convert KDE KConfig file parser

Parses KDE KConfig files (such as `plasmarc`, `kdeglobals`, and `kwinrc`)
with bracket-nested group headers like `[Top][Middle][42]` into nested
dictionaries. Use `--ini` for plain INI files.

- Nested groups like `[a][b][c]` are merged into nested objects,
  preserving all group names (including numeric IDs) as keys.
- A trailing `[$i]` immutability flag on a group header (such as
  `[Group][$i]`) is stripped rather than creating a `$i` subgroup, and
  a lone `[$i]` header is ignored.
- Key flags and locale suffixes (such as `Exec[$e]` and `Name[de]`)
  stay part of the key name.
- Key/value lines split only at the first `=`. Missing values are
  supported.
- Only lines starting with `#` are treated as comments. Lines starting
  with `;` are parsed as entries.
- Each line is its own entry; continuation lines are not supported.
- If duplicate keys are found in the same group, only the last value
  will be used.
- If a group name has the same name as a key at the same level, the
  group data takes precedence over the key.

> Note: KConfig escape sequences (`\s`, `\t`, `\n`, `\r`, `\\`, `\xNN`)
> in group names, key names, and values are decoded by default. If you
> would like to keep escape sequences as written, use the `-r`
> command-line argument or the `raw=True` argument in `parse()`.

Usage (cli):

    $ cat plasmarc | jc --kconfig

Usage (module):

    import jc
    result = jc.parse('kconfig', kconfig_file_output)

Schema:

KConfig document converted to a nested dictionary:

    {
      "<key1>":               string,
      "<group1>": {
        "<key1>":             string,
        "<subgroup1>": {
          "<key1>":           string
        }
      }
    }

Examples:

    $ cat example.rc
    [Containments][1]
    plugin=org.kde.plasma.folder

    [Containments][1][Applets][26]
    immutability=1
    plugin=org.kde.plasma_applet_dict

    [Containments][1][Applets][26][Configuration][General]
    dictionary=all,fd-eng-rus
    greeting=\shello\nworld\s

    $ cat example.rc | jc --kconfig -p
    {
      "Containments": {
        "1": {
          "plugin": "org.kde.plasma.folder",
          "Applets": {
            "26": {
              "immutability": "1",
              "plugin": "org.kde.plasma_applet_dict",
              "Configuration": {
                "General": {
                  "dictionary": "all,fd-eng-rus",
                  "greeting": " hello\nworld "
                }
              }
            }
          }
        }
      }
    }

    $ cat example.rc | jc --kconfig -p -r
    {
      "Containments": {
        "1": {
          "plugin": "org.kde.plasma.folder",
          "Applets": {
            "26": {
              "immutability": "1",
              "plugin": "org.kde.plasma_applet_dict",
              "Configuration": {
                "General": {
                  "dictionary": "all,fd-eng-rus",
                  "greeting": "\\shello\\nworld\\s"
                }
              }
            }
          }
        }
      }
    }

<a id="jc.parsers.kconfig.parse"></a>

### parse

```python
def parse(data: str, raw: bool = False, quiet: bool = False) -> Dict[str, Any]
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    Dictionary representing the KConfig file.

### Parser Information
Compatibility:  linux, darwin, cygwin, win32, aix, freebsd

Source: [`jc/parsers/kconfig.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/kconfig.py)

Version 1.0 by mayoka0 (207376648+mayoka0@users.noreply.github.com)
