r"""jc - JSON Convert PLIST file parser

Converts binary, XML, and NeXTSTEP PLIST files.

Binary values are converted into an ASCII hex representation.

Datetime objects are converted into Unix epoch timestamps and ISO strings.
The timestamp and ISO string will maintain the same naive or timezone-aware
properties as the object in the original PLIST file. Datetime objects inside
arrays are converted into ISO strings.

UID objects (binary PLIST files) are converted into `{"CF$UID": <integer>}`
objects.

Usage (cli):

    $ cat file.plist | jc --plist

Usage (module):

    import jc
    result = jc.parse('plist', plist_file_output)

Schema:

    {
      "<key>":            string/integer/float/boolean/object/array/null  # [0]
    }

    [0] number and boolean keys (binary PLIST files) are strings: their
        names in JSON. Two keys with the same name in one dictionary
        (e.g. 501 and "501") are an error.

Examples:

    $ cat info.plist | jc --plist -p
    {
      "NSAppleScriptEnabled": true,
      "LSMultipleInstancesProhibited": true,
      "CFBundleInfoDictionaryVersion": "6.0",
      "DTPlatformVersion": "GM",
      "CFBundleIconFile": "GarageBand.icns",
      "CFBundleName": "GarageBand",
      "DTSDKName": "macosx10.13internal",
      "NSSupportsAutomaticGraphicsSwitching": true,
      "RevisionDate": "2018-12-03_14:10:56",
      "UTImportedTypeDeclarations": [
        {
          "UTTypeConformsTo": [
            "public.data",
            "public.content"
      ...
    }
"""
import sys

# ugly hack because I accidentally shadowed the xml module from the
# standard library with the xml parser. :(
# sys.path belongs to the whole process, so it is only filtered (in place)
# for the import that needs it and then put back.
_sys_path = sys.path[:]
sys.path[:] = [x for x in sys.path if 'jc/jc/parsers' not in str(x)]

try:
    import plistlib
finally:
    sys.path[:] = _sys_path
    del _sys_path

import math
import struct
from typing import Dict, Union
import binascii
from datetime import datetime
import jc.utils
from jc.exceptions import ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.4'
    description = 'PLIST file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Using the pbPlist library from https://github.com/samdmarshall/pbPlist/releases/tag/v1.0.4 for NeXTSTEP support'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'file', 'string', 'binary']


__version__ = info.version

# plistlib.UID was added in python 3.8
_UID = getattr(plistlib, 'UID', ())


def _process(proc_data: Dict) -> Dict:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (Dictionary) raw structured data to process

    Returns:

        Dictionary. Structured to conform to the schema.
    """
    return proc_data


def _b2a(byte_string: bytes) -> str:
    """Convert a byte string to a colon-delimited hex ascii string"""
    # need try/except since separator was only introduced in python 3.8.
    # provides compatibility for python 3.6 and 3.7.
    try:
      return binascii.hexlify(byte_string, ':').decode('utf-8')
    except TypeError:
      hex_string = binascii.hexlify(byte_string).decode('utf-8')
      colon_separated = ':'.join(hex_string[i:i+2] for i in range(0, len(hex_string), 2))
      return colon_separated


def _json_name(key):
    """
    Return the name json.dumps() writes for a dictionary key. Raises
    `ParseError` for a key it can't write.
    """
    if isinstance(key, str):
        return key
    if key is True:
        return 'true'
    if key is False:
        return 'false'
    if isinstance(key, int):
        return int.__repr__(key)
    if isinstance(key, float):
        if key != key:
            return 'NaN'
        if math.isinf(key):
            return 'Infinity' if key > 0 else '-Infinity'
        return float.__repr__(key)
    raise ParseError(f'Plist contains a dictionary key of type {type(key).__name__}, which has no name in JSON.')


class _JsonNameDict(dict):
    """
    The dictionary type for plistlib.loads(). Binary plists can have number
    and boolean keys: each key is stored under its name in JSON as it is
    added, so loading stays linear (integer keys that hash alike would make
    it quadratic) and keys that Python treats as equal (1, 1.0, True) stay
    apart. Raises `ParseError` if keys of different types get the same name.
    A key repeated as it is replaces the earlier value, as in a plain dict.
    """
    # the original key of each name that came from a key that isn't a str
    _originals = None

    def __setitem__(self, key, value):
        name = _json_name(key)

        if self._originals is None:
            if type(key) is str:
                dict.__setitem__(self, name, value)
                return
            self._originals = {}

        earlier = self._originals.get(name, name) if name in self else None
        if name in self and (type(earlier) is not type(key) or earlier != key):
            raise ParseError(f'Keys {earlier!r} and {key!r} of a dictionary have the same name in JSON.')

        if type(key) is not str:
            self._originals[name] = key

        dict.__setitem__(self, name, value)


def _fix_value(value, _memo):
    """
    Convert a value that is not a dictionary or list (an array item or the
    root object) into a JSON serializable type. Datetime objects become ISO
    strings, since there is no key to hold the timestamp next to it.
    """
    if isinstance(value, (bytes, bytearray)):
        # binary data referenced more than once is only converted once
        if id(value) not in _memo:
            _memo[id(value)] = [value, _b2a(value), True]
        return _memo[id(value)][1]

    # JSON has no inf or nan
    if isinstance(value, float) and not math.isfinite(value):
        return None

    if isinstance(value, datetime):
        return value.isoformat()

    if isinstance(value, _UID):
        return {'CF$UID': value.data}

    return value


def _fix_objects(obj):
    """
    Convert the nested dictionary or list into JSON serializable types.

    Objects referenced more than once (binary plist object references) are
    only converted once and stay shared, so the work and memory used here
    follow the size of the input. The walk uses an explicit stack so a
    deeply nested plist cannot hit Python's recursion limit.
    """
    # converted objects keyed by id(): [original, converted, finished]
    # The original is kept so its id cannot be reused during the walk.
    # _fix_value() shares this memo for binary data.
    memo = {}
    holder = [None]

    def assign(parent, key, value):
        if parent is holder:
            holder[0] = value
        elif isinstance(parent, dict):
            parent.update({key: value})
        else:
            parent[key] = value

    # tasks are ('enter', value, parent, key), ('dict_value', dict, key,
    # value) and ('exit', container); children are pushed in reverse so
    # they are handled in document order, as the recursive walk did
    stack = [('enter', obj, holder, 0)]
    while stack:
        task = stack.pop()

        if task[0] == 'exit':
            memo[id(task[1])][2] = True
            continue

        if task[0] == 'dict_value':
            _, parent, key, value = task
            if isinstance(value, datetime):
                iso = value.isoformat()
                parent.update({key: int(round(value.timestamp()))})
                # do not replace a key of the same name from the document
                if f'{key}_iso' not in parent:
                    parent.update({f'{key}_iso': iso})
            elif isinstance(value, (bytes, bytearray, _UID)):
                parent.update({key: _fix_value(value, memo)})
            elif isinstance(value, (dict, list)):
                stack.append(('enter', value, parent, key))
            elif isinstance(value, float) and not math.isfinite(value):
                parent.update({key: None})
            continue

        _, value, parent, key = task
        if not isinstance(value, (dict, list)):
            assign(parent, key, _fix_value(value, memo))
            continue

        entry = memo.get(id(value))
        if entry is not None:
            if not entry[2]:
                raise ParseError('Plist contains a circular reference.')
            assign(parent, key, entry[1])
            continue

        converted = value if isinstance(value, dict) else [None] * len(value)
        memo[id(value)] = [value, converted, False]
        assign(parent, key, converted)
        stack.append(('exit', value))

        if isinstance(value, dict):
            for child_key, child_value in reversed(list(value.items())):
                stack.append(('dict_value', value, child_key, child_value))
        else:
            for index in range(len(value) - 1, -1, -1):
                stack.append(('enter', value[index], converted, index))

    return holder[0]


def _binary_size_check(data: bytes) -> None:
    """
    Ensure the objects of a binary plist are not larger than the file in
    total. plistlib creates a separate object for every entry of the offset
    table, even if several entries point to the same or overlapping bytes,
    so a small file could otherwise be loaded as objects many times its
    size. Raises `ParseError` if they are. Files that are not binary plists
    or have an unusable trailer are left for plistlib to report.
    """
    file_size = len(data)

    # 8 byte header and 32 byte trailer
    if data[:8] != b'bplist00' or file_size < 40:
        return

    offset_size, ref_size, num_objects, _, table_start = struct.unpack('>6xBBQQQ', data[-32:])
    table_end = table_start + num_objects * offset_size

    if not offset_size or table_end > file_size:
        return

    # bytes per item for the objects that have an item count:
    # data, ASCII string, UTF-16 string, array, dictionary
    item_sizes = {0x40: 1, 0x50: 1, 0x60: 2, 0xA0: ref_size, 0xD0: 2 * ref_size}
    total = 0
    offset_format = {1: '>B', 2: '>H', 4: '>L', 8: '>Q'}.get(offset_size)

    if offset_format:
        offsets = (x[0] for x in struct.iter_unpack(offset_format, data[table_start:table_end]))
    else:
        offsets = (
            int.from_bytes(data[pos:pos + offset_size], 'big')
            for pos in range(table_start, table_end, offset_size)
        )

    for offset in offsets:
        if offset >= file_size:
            continue

        marker = data[offset]
        kind = marker & 0xF0

        if kind == 0x10:
            # integer of 2 ** length bytes
            size = 1 << (marker & 0x0F)

        elif kind in item_sizes:
            length = marker & 0x0F

            if length == 0x0F and offset + 1 < file_size:
                # the item count follows as an integer of 1, 2, 4 or 8 bytes
                count_size = 1 << (data[offset + 1] & 0x03)
                length = int.from_bytes(data[offset + 2:offset + 2 + count_size], 'big')

            size = length * item_sizes[kind]

        else:
            # the other objects are 16 bytes or less
            continue

        # an object cannot use more bytes than follow its offset
        total += min(size, file_size - offset)

        if total > file_size:
            raise ParseError('Binary plist objects overlap: their total size is larger than the file.')


def parse(
    data: Union[str, bytes],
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

    raw_output: Dict = {}

    if jc.utils.has_data(data):

        if isinstance(data, str):
            data = bytes(data, 'utf-8')

        # attribute default values declared in the DTD of an XML plist are
        # added to every matching element by the XML parser, so limit how
        # much they can add
        jc.utils.xml_defaults_check(data)

        # offset table entries of a binary plist that point to the same or
        # overlapping bytes are loaded as separate objects, so check their
        # total size before loading
        _binary_size_check(data)

        try:
            raw_output = plistlib.loads(data, dict_type=_JsonNameDict)

        except ParseError:
            raise

        except RecursionError:
            raise ParseError('Plist is nested too deeply.')

        except Exception:
            # Try parsing as an old-style NeXTSTEP Plist format
            # pbPlist library only works on file paths, not strings :(
            from jc.parsers.pbPlist.pbPlist import PBPlist
            import tempfile
            import os

            # use delete=False for windows compatibility
            plist_file = tempfile.NamedTemporaryFile(mode='w+b', delete=False)
            plist_file_name = plist_file.name

            # always delete the temp file, even if parsing fails
            try:
                with plist_file:
                    plist_file.write(data)
                    plist_file.seek(0)
                    parsed_plist = PBPlist(plist_file_name)
                    raw_output = parsed_plist.root.nativeType()

            except RecursionError:
                raise ParseError('Plist is nested too deeply.')

            finally:
                if os.path.exists(plist_file_name):
                    os.remove(plist_file_name)

        raw_output = _fix_objects(raw_output)

        # objects referenced more than once are written out in full for
        # each reference, so limit how much the output can grow from them
        jc.utils.expansion_check(raw_output, len(data))

    return raw_output if raw else _process(raw_output)
