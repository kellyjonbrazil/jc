[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.known_hosts"></a>

# jc.parsers.known_hosts

jc - JSON Convert `known_hosts` file parser

Usage (cli):

    $ ssh-keygen -F example.com | jc --known-hosts

or

    $ jc ssh-keygen -F example.com

or

    $ ssh-keyscan example.com | jc --known-hosts

or

    $ cat ~/.ssh/known_hosts | jc --known-hosts

Usage (module):

    import jc
    result = jc.parse('known_hosts', known_hosts_output)

Schema:

    [
      {
        "matched_host":    string/null,     # [0]
        "hosts": [
                           string
        ],
        "hashed":          boolean,
        "marker":          string/null,
        "type":            string,
        "key":             string,
        "comment":         string/null
      }
    ]

    [0] The host from the `# Host <host> found:` header that `ssh-keygen -F`
        prints before each match, otherwise null.

Examples:

    $ cat ~/.ssh/known_hosts | jc --known-hosts -p
    [
      {
        "matched_host": null,
        "hosts": [
          "github.com",
          "140.82.121.3"
        ],
        "hashed": false,
        "marker": null,
        "type": "ssh-ed25519",
        "key": "AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl",
        "comment": "deploy@ci"
      },
      {
        "matched_host": null,
        "hosts": [
          "|1|abc123=|def456="
        ],
        "hashed": true,
        "marker": "@cert-authority",
        "type": "ssh-rsa",
        "key": "AAAAB3NzaC1yc2EAAAADAQABAAABAQC...",
        "comment": null
      }
    ]

    $ cat ~/.ssh/known_hosts | jc --known-hosts -p -r
    [
      {
        "matched_host": null,
        "hosts": "github.com,140.82.121.3",
        "marker": null,
        "type": "ssh-ed25519",
        "key": "AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl",
        "comment": "deploy@ci"
      },
      {
        "matched_host": null,
        "hosts": "|1|abc123=|def456=",
        "marker": "@cert-authority",
        "type": "ssh-rsa",
        "key": "AAAAB3NzaC1yc2EAAAADAQABAAABAQC...",
        "comment": null
      }
    ]

<a id="jc.parsers.known_hosts.parse"></a>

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

Source: [`jc/parsers/known_hosts.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/known_hosts.py)

Version 1.0 by Michael Bianco (150855+iloveitaly@users.noreply.github.com)
