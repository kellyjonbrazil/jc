r"""jc - JSON Convert Email Address string parser

Usage (cli):

    $ echo "username@example.com" | jc --email-address

Usage (module):

    import jc
    result = jc.parse('email_address', email_address_string)

Schema:

    {
      "username":             string,
      "domain":               string,
      "local":                string,
      "local_plus_suffix":    string/null,
      "display_name":         string/null
    }

Examples:

    $ echo 'joe.user@gmail.com' | jc --email-address -p
    {
      "username": "joe.user",
      "domain": "gmail.com",
      "local": "joe.user",
      "local_plus_suffix": null,
      "display_name": null
    }

    $ echo 'joe.user+spam@gmail.com' | jc --email-address -p
    {
      "username": "joe.user",
      "domain": "gmail.com",
      "local": "joe.user+spam",
      "local_plus_suffix": "spam",
      "display_name": null
    }

    $ echo 'Joe User <joe.user@gmail.com>' | jc --email-address -p
    {
      "username": "joe.user",
      "domain": "gmail.com",
      "local": "joe.user",
      "local_plus_suffix": null,
      "display_name": "Joe User"
    }
"""
import re
from typing import Dict
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.3'
    description = 'Email Address string parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'string', 'slurpable']


__version__ = info.version


def _unquote(name: str) -> str:
    """Remove the quotes around a display name and its backslash escapes"""
    if len(name) >= 2 and name[0] == name[-1] == '"':
        return re.sub(r'\\(.)', r'\1', name[1:-1])
    return name


def _unquoted_problem(text: str, specials: str, whitespace: bool = False) -> str:
    """
    Return the reason text is not part of a single address: an unquoted
    character from specials (or whitespace), an unquoted `@` after the first
    one, or an unclosed quote. Return an empty string if there is none.
    """
    in_quotes = False
    escaped = False
    at_seen = False
    for char in text:
        if in_quotes:
            if escaped:
                escaped = False
            elif char == '\\':
                escaped = True
            elif char == '"':
                in_quotes = False
        elif char == '"':
            in_quotes = True
        elif char == '@' and '@' not in specials:
            if at_seen:
                return 'more than one unquoted "@" found'
            at_seen = True
        elif char in specials:
            return f'unquoted "{char}" found'
        elif whitespace and char.isspace():
            return 'unquoted whitespace found'
    if in_quotes:
        return 'unclosed quote found'
    if '@' not in specials and not at_seen and '@' in text:
        return 'no unquoted "@" found'
    return ''


def _plus_index(local: str) -> int:
    """
    Return the index of the first unquoted '+' in the local part, or -1.
    A '+' inside a quoted string is part of the username itself, not a
    plus-addressing separator: `"fred+spam"@example.com` has no suffix.
    """
    in_quotes = False
    escaped = False
    for index, char in enumerate(local):
        if in_quotes:
            if escaped:
                escaped = False
            elif char == '\\':
                escaped = True
            elif char == '"':
                in_quotes = False
        elif char == '"':
            in_quotes = True
        elif char == '+':
            return index
    return -1


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> Dict:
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

    raw_output: Dict = {}

    if jc.utils.has_data(data):
        data = data.strip()

        # an address with a display name: `Joe User <joe.user@example.com>`
        display_name = None
        display_name_text = ''
        bracketed = re.search(r'<([^<>]*)>$', data)
        if bracketed:
            display_name_text = data[:bracketed.start()].strip()
            display_name = _unquote(display_name_text) or None
            data = bracketed.group(1).strip()
        elif '<' in data and '>' not in data[data.rindex('<'):]:
            # the closing `>` is missing: `Joe User <joe.user@example.com`
            start = data.rindex('<')
            display_name_text = data[:start].strip()
            display_name = _unquote(display_name_text) or None
            data = data[start + 1:].strip()

        # only one address: `,` `;` `(` `)` `@` etc. are allowed inside quotes
        reason = ''
        if '@' not in data:
            reason = 'Input is not an email address (no "@" found)'
        else:
            problem = _unquoted_problem(display_name_text, '@<>')
            if problem:
                problem += ' in display name'
            else:
                problem = _unquoted_problem(data, ',;()', whitespace=True)
            if problem:
                reason = f'Input is not a single email address ({problem})'

        if reason:
            if not quiet:
                jc.utils.warning_message([reason])

        else:
            domain = data.rsplit('@', maxsplit=1)[1]
            local = data.rsplit('@', maxsplit=1)[0]

            local_plus_prefix = None
            local_plus_suffix = None
            plus_index = _plus_index(local)
            if plus_index >= 0:
                local_plus_prefix = local[:plus_index]
                local_plus_suffix = local[plus_index + 1:]

            raw_output = {
                'username': local_plus_prefix or local,
                'domain': domain,
                'local': local,
                'local_plus_suffix': local_plus_suffix,
                'display_name': display_name
            }

    return raw_output if raw else _process(raw_output)
