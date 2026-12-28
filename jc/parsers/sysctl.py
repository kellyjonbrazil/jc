r"""jc - JSON Convert `sysctl -a` command output parser

> Note: Since `sysctl` output is not easily parsable only a very simple
> key/value object will be output. An attempt is made to convert obvious
> integers and floats. If no conversion is desired, use the `-r`
> command-line argument or the `raw=True` argument in `parse()`.

Usage (cli):

    $ sysctl -a | jc --sysctl

or

    $ jc sysctl -a

Usage (module):

    import jc
    result = jc.parse('sysctl', sysctl_command_output)

Schema:

    {
      "key1":     string/integer/float,     # best guess based on value
      "key2":     string/integer/float,
      "key3":     string/integer/float
    }

Examples:

    $ sysctl -a | jc --sysctl -p
    {
      "user.cs_path": "/usr/bin:/bin:/usr/sbin:/sbin",
      "user.bc_base_max": 99,
      "user.bc_dim_max": 2048,
      "user.bc_scale_max": 99,
      "user.bc_string_max": 1000,
      "user.coll_weights_max": 2,
      "user.expr_nest_max": 32
      ...
    }

    $ sysctl -a | jc --sysctl -p -r
    {
      "user.cs_path": "/usr/bin:/bin:/usr/sbin:/sbin",
      "user.bc_base_max": "99",
      "user.bc_dim_max": "2048",
      "user.bc_scale_max": "99",
      "user.bc_string_max": "1000",
      "user.coll_weights_max": "2",
      "user.expr_nest_max": "32",
      ...
    }
"""
import math
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = '`sysctl` command parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'freebsd']
    magic_commands = ['sysctl']
    tags = ['command']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured data to conform to the schema.
    """
    for key in proc_data:
        try:
            proc_data[key] = int(proc_data[key])
        except (ValueError):
            try:
                float_value = float(proc_data[key])
                # keep the text of inf and nan
                if math.isfinite(float_value):
                    proc_data[key] = float_value
            except (ValueError):
                pass
    return proc_data


def parse(data, raw=False, quiet=False):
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

    raw_output = {}

    if jc.utils.has_data(data):
        data = jc.utils.splitlines(data)

        # linux uses = and bsd uses :
        # the first one in the line counts, since values can contain the other one
        first_before_colon = data[0].split(': ', maxsplit=1)[0]
        if ' = ' in first_before_colon or first_before_colon.endswith(' ='):
            delim = ' = '
        else:
            delim = ': '
        delim_bare = delim.rstrip()

        # values are collected as lists of lines and joined once at the end
        parts = {}
        last_key = None

        for line in data:
            if delim in line:
                key, value = line.split(delim, maxsplit=1)
                has_delim = True
            elif line.endswith(delim_bare):
                key, value = line[:-len(delim_bare)], ''
                has_delim = True
            else:
                has_delim = False

            # bsd adds values to newlines, which need to be fixed up with this else block
            if has_delim:
                # syctl -a repeats some keys on linux. Append values from repeating keys
                # to the previous key value
                if key in parts:
                    parts[key].append(value)
                    continue

                # fix for weird multiline output in bsd
                # if the key looks strange (has spaces or no dots) then it's probably a value field
                # on a separate line. in this case, just append it to the previous key in the dictionary.
                if '.' not in key or ' ' in key:
                    if last_key is None:
                        raise IndexError('list index out of range')
                    parts[last_key].append(line)
                    continue

                # if the key looks normal then just add to the dictionary as normal
                else:
                    parts[key] = [value]
                    last_key = key
                    continue

            # if there was no delimiter in the line, append the line as a value to the previous key.
            else:
                if last_key is None:
                    raise IndexError('list index out of range')
                parts[last_key].append(line)
                continue

        raw_output = {k: '\n'.join(v) for k, v in parts.items()}

    if raw:
        return raw_output
    else:
        return _process(raw_output)
