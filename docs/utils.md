[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.utils"></a>

# jc.utils

## Table of Contents

* [jc.utils](#jc.utils)
  * [ascii_lower](#jc.utils.ascii_lower)
  * [compatibility](#jc.utils.compatibility)
  * [convert_count_to_int](#jc.utils.convert_count_to_int)
  * [convert_size_to_int](#jc.utils.convert_size_to_int)
  * [convert_to_bool](#jc.utils.convert_to_bool)
  * [convert_to_float](#jc.utils.convert_to_float)
  * [convert_to_int](#jc.utils.convert_to_int)
  * [error_message](#jc.utils.error_message)
  * [expansion_check](#jc.utils.expansion_check)
  * [expansion_limit](#jc.utils.expansion_limit)
  * [has_data](#jc.utils.has_data)
  * [input_type_check](#jc.utils.input_type_check)
  * [is_compatible](#jc.utils.is_compatible)
  * [line_slice](#jc.utils.line_slice)
  * [normalize_key](#jc.utils.normalize_key)
  * [remove_quotes](#jc.utils.remove_quotes)
  * [shell_split](#jc.utils.shell_split)
  * [shell_unquote](#jc.utils.shell_unquote)
  * [splitlines](#jc.utils.splitlines)
  * [unescape_backslashes](#jc.utils.unescape_backslashes)
  * [unquote_git_path](#jc.utils.unquote_git_path)
  * [warning_message](#jc.utils.warning_message)
  * [xml_defaults_check](#jc.utils.xml_defaults_check)

jc - JSON Convert utils

<a id="jc.utils.ascii_lower"></a>

### ascii_lower

```python
def ascii_lower(text: str) -> str
```

Lower-case only the ASCII letters A-Z. Use this for names that are
case-insensitive for ASCII letters only, like HTTP header names and
OpenSSH keywords: `str.lower()` also maps other characters, e.g. U+212A
(Kelvin sign) to `k`, which would make a different name equal to a real
one.

Parameters:

    text:          (string) Input text

Returns:

    string         The text with A-Z lower-cased

<a id="jc.utils.compatibility"></a>

### compatibility

```python
def compatibility(mod_name: str,
                  compatible: List[str],
                  quiet: bool = False) -> None
```

Checks for the parser's compatibility with the running OS platform and
prints a warning message to `STDERR` if not compatible and
`quiet=False.`

Parameters:

    mod_name:     (string) __name__ of the calling module

    compatible:   (list) sys.platform name(s) compatible with
                  the parser. compatible options:
                  linux, darwin, cygwin, win32, aix, freebsd

    quiet:        (bool) suppress compatibility message if `True`

Returns:

    None - just prints output to STDERR

<a id="jc.utils.convert_count_to_int"></a>

### convert_count_to_int

```python
def convert_count_to_int(value: object) -> int | None
```

Convert a counter that may be shortened with a 1024-based unit suffix
(230, 1.21K, 12.5K, 3M), as `zpool` prints them without `-p`, to an
integer. The unit is applied, so 12.5K is 12800 and not 12. Any other
value is converted with `convert_to_int()`.

Parameters:

    value:         (string/float) Input value

Returns:

    integer/None   Integer if successful conversion, otherwise None

<a id="jc.utils.convert_size_to_int"></a>

### convert_size_to_int

```python
def convert_size_to_int(size: str,
                        binary: bool = False,
                        posix_mode: bool = False,
                        decimal_bias: bool = False) -> int | None
```

Parse a human readable data size and return the number of bytes.

Parameters:

    size:           (string) The human readable file size to parse.
    binary:         (boolean) `True` to use binary multiples of bytes
                    (base-2) for ambiguous unit symbols and names,
                    `False` to use decimal multiples of bytes (base-10).
    posix_mode:     (boolean) Treat one-letter units (k, m, g, etc.) as
                    binary.
    decimal_bias:   (boolean) `True` to treat slightly ambiguous two-
                    letter unit symbols ending in "i" (e.g. Ki, Gi) to
                    use decimal multiples of bytes (base-10). `False`
                    (default) to use binary multiples of bytes.
Returns:

    integer/None    Integer if successful conversion, otherwise None

This function knows how to parse sizes in bytes, kilobytes, megabytes,
gigabytes, terabytes and petabytes. Some examples:

    >>> convert_size_to_int('42')
    42
    >>> convert_size_to_int('13b')
    13
    >>> convert_size_to_int('5 bytes')
    5
    >>> convert_size_to_int('1 KB')
    1000
    >>> convert_size_to_int('1 kilobyte')
    1000
    >>> convert_size_to_int('1 KiB')
    1024
    >>> convert_size_to_int('1 Ki')
    1024
    >>> convert_size_to_int('1 Ki', decimal_bias=True)
    1000
    >>> convert_size_to_int('1 KB', binary=True)
    1024
    >>> convert_size_to_int('1.5 GB')
    1500000000
    >>> convert_size_to_int('1.5 GB', binary=True)
    1610612736

<a id="jc.utils.convert_to_bool"></a>

### convert_to_bool

```python
def convert_to_bool(value: object) -> bool
```

Converts string, integer, or float input to boolean by checking
for 'truthy' values.

Parameters:

    value:          (string/integer/float) Input value

Returns:

    True/False      False unless a 'truthy' number or string is found
                    ('y', 'yes', 'true', '1', 1, -1, etc.)

<a id="jc.utils.convert_to_float"></a>

### convert_to_float

```python
def convert_to_float(value: object) -> float | None
```

Converts string and int input to float. Strips all non-numeric
characters from strings.

Parameters:

    value:         (string/integer) Input value

Returns:

    float/None     Float if successful conversion, otherwise None.
                   Infinite and NaN results also return None.

<a id="jc.utils.convert_to_int"></a>

### convert_to_int

```python
def convert_to_int(value: object) -> int | None
```

Converts string and float input to int. Strips all non-numeric
characters from strings.

Parameters:

    value:         (string/float) Input value

Returns:

    integer/None   Integer if successful conversion, otherwise None

<a id="jc.utils.error_message"></a>

### error_message

```python
def error_message(message_lines: List[str]) -> None
```

Prints an error message to `STDERR` for fatal issues. The first line is
prepended with 'jc:  Error - ' and subsequent lines are indented.
Wraps text as needed based on the terminal width.

Parameters:

    message:   (list) list of string lines

Returns:

    None - just prints output to `STDERR`

<a id="jc.utils.expansion_check"></a>

### expansion_check

```python
def expansion_check(data: object, input_size: int) -> None
```

Ensure the JSON output for `data` will not be far larger than the
input. Objects referenced more than once (e.g. YAML aliases or binary
plist object references) are counted once per reference, as they are
when serialized, but each object is only walked once. Raises
`ParseError` if the estimated output size is larger than
`expansion_limit(input_size)`.

Parameters:

    data:        (object) parsed data (dictionaries, lists, scalars)
    input_size:  (int) length of the input data

Returns:

    None         raises `ParseError` if the output would be too large

<a id="jc.utils.expansion_limit"></a>

### expansion_limit

```python
def expansion_limit(input_size: int) -> int
```

Return the largest output size (in characters of JSON) accepted for
an input of `input_size` characters or bytes. Used by parsers that
limit how much the output can grow from shared references or
declared default values.

Parameters:

    input_size:  (int) length of the input data

Returns:

    Integer      maximum accepted output size

<a id="jc.utils.has_data"></a>

### has_data

```python
def has_data(data: str | bytes) -> bool
```

Checks if the string input contains data. If there are any
non-whitespace characters then return `True`, else return `False`.

For bytes, returns `True` if there is any data.

Parameters:

    data:        (string, bytes) input to check whether it contains data

Returns:

    Boolean      `True` if input string (data) contains non-whitespace
                 characters, otherwise `False`. For bytes data, returns
                 `True` if there is any data, otherwise `False`.

<a id="jc.utils.input_type_check"></a>

### input_type_check

```python
def input_type_check(data: object) -> None
```

Ensure input data is a string. Raises `TypeError` if not.

<a id="jc.utils.is_compatible"></a>

### is_compatible

```python
def is_compatible(compatible: List[str]) -> bool
```

Returns True if the parser is compatible with the running OS platform.

<a id="jc.utils.line_slice"></a>

### line_slice

```python
def line_slice(
    data: str | Iterable[str] | TextIO | bytes | None,
    slice_start: int | None = None,
    slice_end: int | None = None
) -> str | Iterable[str] | TextIO | bytes | None
```

Slice input data by lines - lazily, if possible.

Accepts a string (for normal parsers) or an iterable (for streaming
parsers). Uses normal start/stop slicing values, but will always slice
on lines instead of characters. Positive slices will use less memory as
the function will attempt to lazily iterate over the input. A negative
slice parameter will force the function to read in all of the data and
then slice, which will use more memory.

Parameters:

    data:              (string or iterable) - input to slice by lines
    slice_start:       (int) - starting line
    slice_end:         (int) - ending line

Returns:
    string if input is a string.
    iterable of strings if input is an iterable (for streaming parsers)

<a id="jc.utils.normalize_key"></a>

### normalize_key

```python
def normalize_key(data: str) -> str
```

Normalize a key name by shifting to lower-case and converting special
characters to underscores.

Special characters are defined as `space` and the following:

    !"#$%&'()*+,-./:;<=>?@[\]^`{|}~

This is a lossy algorithm. Repeating and trailing underscores are
removed.

Parameters:

    data:       (string) Input value

Returns:

    string

<a id="jc.utils.remove_quotes"></a>

### remove_quotes

```python
def remove_quotes(data: str) -> str
```

Remove single or double quotes surrounding a string. If no quotes are
found then the string is returned unmodified.

Parameters:

    data:       (string) Input value

Returns:

    string

<a id="jc.utils.shell_split"></a>

### shell_split

```python
def shell_split(data: str,
                bash_escapes: bool = False,
                keep_quotes: bool = False) -> List[str]
```

Split a string into shell words with the same result as `shlex.split()`
(POSIX mode, no comments), in linear time. (`shlex` takes quadratic time
on a long word.)

Words are separated by spaces, tabs, CRs and LFs outside of quotes.
Raises `ValueError` for an unclosed quote or a trailing backslash, like
`shlex.split()`.

Parameters:

    data:          (string)  text to split
    bash_escapes:  (boolean) inside double quotes, also treat a
                             backslash before `$`, a backtick or a
                             newline as an escape, as bash does
    keep_quotes:   (boolean) return the words as written, with their
                             quotes and escapes (see `shell_unquote()`)

Returns:

    List of strings

<a id="jc.utils.shell_unquote"></a>

### shell_unquote

```python
def shell_unquote(word: str, bash_escapes: bool = False) -> str
```

Remove the quotes and backslash escapes from one shell word, as
`shlex.split()` does in POSIX mode.

Parameters:

    word:          (string)  a word as returned by
                             `shell_split(data, keep_quotes=True)`
    bash_escapes:  (boolean) inside double quotes, also treat a
                             backslash before `$`, a backtick or a
                             newline as an escape, as bash does

Returns:

    string

<a id="jc.utils.splitlines"></a>

### splitlines

```python
def splitlines(text: str,
               keepends: bool = False,
               split_cr: bool = False,
               split_nul: bool = False) -> List[str]
```

Split text into lines on LF and CRLF only (optionally also on a lone CR).

Unlike `str.splitlines()`, this does not treat VT, FF, FS, GS, RS,
NEL (U+0085), LINE SEPARATOR (U+2028) or PARAGRAPH SEPARATOR (U+2029)
as line terminators, so those characters stay inside the line. By
default a lone CR also stays inside the line.

Parameters:

    text:        (string)  text to split
    keepends:    (boolean) keep the line terminators if True
    split_cr:    (boolean) also treat a lone CR as a line terminator
                           if True (for files that may use CR-only
                           line endings)
    split_nul:   (boolean) if True and the text ends with NUL, split on
                           NUL only, so newlines stay inside the line
                           (for commands with an option for
                           NUL-terminated output, e.g. `find -print0`)

Returns:

    List of strings. Like `str.splitlines()`, a trailing line terminator
    does not produce an empty final line.

<a id="jc.utils.unescape_backslashes"></a>

### unescape_backslashes

```python
def unescape_backslashes(data: str,
                         octal_chars: str | None = None,
                         escapes: Dict[str, str] | None = None) -> str
```

Decode the backslash escapes that tools such as `mount` (fstab, mtab),
`getfacl` and `md5sum` use for special characters in names. The input is
read from left to right in a single pass, so an escaped backslash is never
used to start another escape.

A backslash followed by three octal digits (`\040`) is decoded to the
byte it stands for (the value is masked to 8 bits, as in libmount). A run
of these bytes is interpreted as UTF-8 and invalid UTF-8 is shown as
backslash escapes. A backslash that is not followed by three octal digits
or by a key of `escapes` is kept as it is, along with the character after
it.

Parameters:

    data:         (string) Input value
    octal_chars:  (string) Decode an octal escape only when it stands for
                  one of these characters and keep any other octal escape
                  as it is. `None` (default) decodes every octal escape
                  and an empty string decodes none.
    escapes:      (dictionary) Maps the character that follows a
                  backslash to its replacement, e.g. `{'\\': '\\'}`
                  decodes `\\` to a single backslash. Octal escapes are
                  checked first.

Returns:

    string

<a id="jc.utils.unquote_git_path"></a>

### unquote_git_path

```python
def unquote_git_path(data: str) -> str
```

Decode a file path as printed by git. By default (`core.quotePath`) git
wraps a path that has non-ASCII characters, double quotes, backslashes or
control characters in double quotes and C-style escapes those characters
(e.g. `"d\303\251ploy.yml"`). The escapes are decoded and the bytes are
interpreted as UTF-8. Invalid UTF-8 is shown as backslash escapes.

A path that is not quoted is returned unmodified. Each side of a rename
in the `"old" => new` or `old => "new"` form is decoded separately.

Parameters:

    data:       (string) Input value

Returns:

    string

<a id="jc.utils.warning_message"></a>

### warning_message

```python
def warning_message(message_lines: List[str]) -> None
```

Prints warning message to `STDERR` for non-fatal issues. The first line
is prepended with 'jc:  Warning - ' and subsequent lines are indented.
Wraps text as needed based on the terminal width.

Parameters:

    message:   (list) list of string lines

Returns:

    None - just prints output to STDERR

<a id="jc.utils.xml_defaults_check"></a>

### xml_defaults_check

```python
def xml_defaults_check(data: str | bytes) -> None
```

Ensure attribute default values declared in an XML document's DTD
(`<!ATTLIST>`) do not make the output far larger than the input. The
XML parser adds the defaults to every matching element, so they are
counted with a separate pass that keeps no per-element data. Raises
`ParseError` if they would add more than `expansion_limit(len(data))`
characters. The same limit applies to the element names this pass is
given with the declarations, since the whole name is passed again for
each attribute declared for it. Malformed documents and documents with
entity declarations are left for the XML library to report.

Parameters:

    data:        (string, bytes) XML document. A string is parsed as
                 UTF-8, bytes use the document's declared encoding.

Returns:

    None         raises `ParseError` if the output would be too large


