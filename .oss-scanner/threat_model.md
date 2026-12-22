# Threat model: jc (JSON Convert)

## What this project does and where untrusted input enters

jc converts the text output of CLI tools, file formats and strings into JSON, YAML or Python dictionaries. There are about 240 standard parsers and 22 streaming parsers (`*_s.py`). It is used in two ways:

- **CLI:** `some-command | jc --parser`. Output often goes to `jq`, scripts, or config management tools such as Ansible's `community.general.jc` filter.
- **Python library:** `jc.parse('parser_name', data)`, `jc.get_parser()`, or calling `jc.parsers.<name>.parse()` directly.

**Input is untrusted when someone with less control than the person running jc can set it.** That includes file, directory, socket and mount names; process and thread names; GECOS fields that users can change with `chfn`; DNS answers and PTR names; Wi-Fi SSIDs and Bluetooth or USB device names; HTTP headers and bodies sent by servers; URLs; certificates and CSRs; `/proc` files in containers; log lines written by other users or services; and YAML, XML, plist, JSON, CSV and INI documents from untrusted sources. Such input can be any byte sequence: non-UTF-8 data, very long lines, deep nesting, or data that is valid for one parser but is passed to a different one.

**Input that only root or its owner can write is not attacker input.** That covers `/etc/fstab`, `passwd`, `group`, `shadow`, `os-release`, `sshd_config`, Apache configuration, nftables rulesets (which need CAP_NET_ADMIN), package repository indexes and the kernel command line, and also the user's own crontab, ssh config, `.netrc`, shell history and environment. Wrong output for such input is an ordinary bug, not a security issue. Process names are not unique, so a process name that makes jc misreport only itself adds nothing an attacker can't already do.

## Components that matter most / least

In scope (most important first):

1. `jc/parsers/*.py`: the parsers themselves, including the streaming parsers (`*_s.py`) and the shared helpers in `jc/utils.py` and `jc/streaming.py`.
2. Parsers for structured or encoded formats, where the risk is higher: `xml` (uses xmltodict/expat), `yaml` (ruamel.yaml), `plist`, `x509_cert`, `x509_csr`, `x509_crl` and other ASN.1/DER/PEM parsers (these use a vendored copy of asn1crypto in `jc/parsers/asn1crypto/`), `jwt`, `csv`, `ini` and `toml` (vendored tomli). The vendored asn1crypto, tomli, pbPlist and pyedid copies carry local changes and are maintained as part of jc, so issues in them are in scope.
3. Regex-heavy parsers. Catastrophic backtracking (ReDoS) on crafted input is a real concern.
4. `jc/cli.py` and `jc/lib.py`: argument handling, output formatting, and the `jc.parse()` dispatch.

Out of scope:

- **Magic mode** (`jc dig example.com`, `jc --magic`): it runs the command the user typed. That is by design, so it is not command injection unless an attacker can control the command line.
- **Local plugin parsers** loaded from `<user_data_dir>/jc/jcparsers/`. That directory belongs to the user and is trusted, just like their `PYTHONPATH`.
- Build, docs, and release tooling: `docgen.sh`, `mangen.py`, `readmegen.py`, `llmsgen.py`, `build-*.sh`, `pypi-upload.sh`, `snap/`, `templates/`, and the `tests/` fixtures.
- Vulnerabilities in third-party dependencies (ruamel.yaml, xmltodict, Pygments) that jc's usage does not trigger. A jc call pattern that makes one of them unsafe *is* in scope.

## How to exercise it

- Library: `python3 -c "import jc; print(jc.parse('dig', open('f').read()))"`
- Streaming: `list(jc.parse('ls_s', iter(lines)))`
- CLI: `cat input | jc --dig -p`. Use `-r` for raw output.
- Every parser has sample inputs under `tests/fixtures/<platform>/` and tests in `tests/test_<parser>.py`.
- Run the whole suite with `TZ=America/Los_Angeles python3 -m unittest discover -s tests`. Some tests depend on that timezone.
- Each parser's `info` object lists its compatible platforms and tags (`file`, `string`, `command`, `slurpable`).

## How I rate severity

jc is a parsing library with no network service and no privileges. Most of its impact reaches the scripts and pipelines that consume its output.

- **Critical:** arbitrary code execution, or reading or writing files, caused by parsing untrusted data through `jc.parse()` or the CLI. Examples: unsafe deserialization, `eval`, or a YAML or XML feature that triggers code or file access.
- **High:**
  - A small input (well under 1 MB) causes a hang for minutes, or memory blow-up out of proportion to the input. Examples: ReDoS, an infinite loop, or XML/YAML entity or alias expansion.
  - Crafted input makes a parser emit structurally misleading JSON that a reasonable consumer would trust. Examples: one record's data injecting extra keys or records, or a value moving into a security-relevant field (user, permission, IP address, certificate fields).
- **Medium:**
  - Slowdowns that scale super-linearly but need large inputs.
  - Incorrect output that is plausibly security-relevant but needs an unusual consumer to matter.
  - A streaming parser that swallows or misreports errors when `ignore_exceptions` is off.
- **Low:**
  - Unhandled exceptions or tracebacks on malformed input. jc is expected to raise `ParseError` or handle the input gracefully, so a crash is a bug, but it is not a security issue on its own.
  - Cosmetic parsing errors.

Do not report these unless they lead to something above:

- Wrong output for genuinely ambiguous input formats.
- Output differences between platforms or versions of the tool that produced the input.
- Output that is large because the input describes a large table. Table parsers (`csv`, `asciitable`, and the parsers built on the simple and sparse table helpers in `jc/parsers/universal.py`) emit every header column as a key in every record, with `null` for missing cells. Output that grows with rows × columns, or long header names repeated in each record, is expected. Only growth beyond what the input describes counts, such as shared references or entity and alias expansion.
- Large pretty-printed output (`-p`) from deeply nested input. The indentation grows with the nesting depth; the data itself is not duplicated.
- Limitations documented in a parser's docstring, for example `mount` points containing ` on `, file names with newlines in `ls` output without `-b`, `find` output lines that start with `find: `, or `xml` raw output (`-r`) where an attribute and a child element named `_<attr>` share a key.
- `finger` rows with multibyte characters in the name column: `finger` pads its columns in bytes, so such a row can shift.
- Crashes or wrong output on truncated or hand-made input that no real version of the tool prints. Include a real capture (tool, version and options) when reporting that a tool prints something.
- Slowdowns caused by input an attacker can't control, or that need tens of thousands of lines. The size and expansion limits of `yaml`, `xml` and `plist` stay in scope.
- Input formats the tool itself never produces, such as DER certificates concatenated end to end or a dpkg architecture containing a space.
- Library-only edge cases, such as a Python `str` argument that declares a different encoding.
- Deprecated parsers (`airport`, `airport-s`), unless the issue is High or Critical.

## Parsing rules jc follows

These describe intended behavior. A parser that breaks one of them is in scope.

- Lines end at LF or CRLF in every line-based parser. A lone CR also ends a line for `csv`, `hosts`, `jar_manifest`, `m3u`, `ics` files that use only CR, and `--slurp`. Other line-break characters (U+2028, U+2029, U+0085, VT, FF, 0x1C-0x1E) are part of the value they appear in.
- Where the tool separates fields with spaces or tabs, other Unicode whitespace (such as NBSP or U+3000) is part of the value.
- Values are decoded the way the tool encodes them: `\ooo` octal escapes in `fstab`, `/proc/<pid>/mountinfo` and `/proc/swaps` (as libmount and the kernel write them), the escapes `getfacl` and `md5sum`/`sha*sum` write in names, and git's C-quoted paths. Text that only looks like an escape in other parsers is left as is.
- Each value stays in its own record and field. A value that looks like a header, separator, keyword or `key=value` pair does not start a new record or set another field.
- Where a tool uses the first of several repeated keywords (`ssh_config`, `sshd_config`), jc does too. Where it uses every occurrence, jc outputs a list.
- No value is silently dropped when a key repeats. Where the tool has no rule of its own, jc keeps every value: in a `<field>_list` next to the field (`needrestart` `container_list`), as numbered keys (`<key>_2` in `dmidecode`), or in a `*_repeated` object (`proc_pid_mountinfo`, `syslog`).
- YAML and plist mapping keys that are not strings get their names in JSON (`501` becomes `"501"`). Two keys of one mapping with the same name in JSON raise `ParseError`.
- Table columns are measured in display cells, except for tools that pad their columns in bytes (`lsof`). A column the tool right-aligns and whose values can contain blanks, such as the user name in `lsof` and `ps`, is read up to the column's right edge.
- In `url`, an encoded `/` (`%2F`) is data inside its path segment: the decoded fields are decoded segment by segment and never split at it. The encoded fields keep characters that are already percent-encoded.
- A field keeps its type for every input. A field that is a string is never turned into a number for some inputs; converted numbers go in separate fields such as `<field>_bytes`, `<field>_seconds` or `<field>_epoch`. A value that can't be converted is `null`.
- JSON output never contains `NaN` or `Infinity`: non-finite numbers are written as `null`. Parsers that guess types from free text keep strings like `inf` as strings.
- `-y` YAML output quotes strings that a YAML 1.1 reader would load as booleans or sexagesimal numbers (`yes`, `no`, `on`, `off`, `1:30`).
- X.509 GeneralName values keep their type in `*_general_names` and `*_type` fields, so `DNS:example.com` and `email:example.com` can be told apart.
- With `-qq` (`ignore_exceptions=True`), a line a streaming parser can't parse becomes a record with `"_jc_meta": {"success": false, ...}` and parsing continues. Without it, the parser raises `ParseError` or returns the documented `unparsable` record.
- `jc.parse()`, `jc.get_parser()` and `jc.parser_info()` raise `ModuleNotFoundError` for a name that is not a registered parser.
- `yaml`, `plist` and `xml` raise `ParseError` when the output would be larger than 1000 × the input size + 50 MB. Expansion below that limit is not High severity.
- CLI JSON output escapes U+0000-U+001F, DEL, the C1 controls U+0080-U+009F and lone surrogates. Other printable Unicode is written as is.
- Warning and error messages show control characters as `\xNN` escapes and shorten very long lines.

## How I'd like reports and patches

- Include the parser name, a minimal input that reproduces the issue, and the exact `jc.parse()` call or CLI command.
- Patches should be small and match the existing parser style: keep the schema stable and don't add new dependencies. Each patch should come with a fixture and a test in `tests/test_<parser>.py`.
- Parsers support Python 3.6+ syntax, so avoid newer language features in patches.

## Anything to leave alone

- Don't report that magic mode runs commands, or that local plugin parsers can run arbitrary code.
- Don't report that `--debug` or `-dd` prints tracebacks or local variables.
- JSON output escapes control characters, so ANSI or terminal escape sequences in input are not an issue unless they appear unescaped in `-C` colored output or in YAML output.

