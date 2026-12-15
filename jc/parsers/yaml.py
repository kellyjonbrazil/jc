r"""jc - JSON Convert `YAML` file parser

> Note: `datetime` objects will be converted to strings.

Usage (cli):

    $ cat foo.yaml | jc --yaml

Usage (module):

    import jc
    result = jc.parse('yaml', yaml_file_output)

Schema:

YAML Document converted to a Dictionary.
See https://pypi.org/project/ruamel.yaml for details.

    [
      {
        "key1":     string/int/float/boolean/null/array/object,
        "key2":     string/int/float/boolean/null/array/object
      }
    ]

Examples:

    $ cat file.yaml
    apiVersion: "authentication.istio.io/v1alpha1"
    kind: "Policy"
    metadata:
      name: "default"
      namespace: "default"
    spec:
      peers:
      - mtls: {}
    ---
    apiVersion: "networking.istio.io/v1alpha3"
    kind: "DestinationRule"
    metadata:
      name: "default"
      namespace: "default"
    spec:
      host: "*.default.svc.cluster.local"
      trafficPolicy:
        tls:
          mode: ISTIO_MUTUAL

    $ cat file.yaml | jc --yaml -p
    [
      {
        "apiVersion": "authentication.istio.io/v1alpha1",
        "kind": "Policy",
        "metadata": {
          "name": "default",
          "namespace": "default"
        },
        "spec": {
          "peers": [
            {
              "mtls": {}
            }
          ]
        }
      },
      {
        "apiVersion": "networking.istio.io/v1alpha3",
        "kind": "DestinationRule",
        "metadata": {
          "name": "default",
          "namespace": "default"
        },
        "spec": {
          "host": "*.default.svc.cluster.local",
          "trafficPolicy": {
            "tls": {
              "mode": "ISTIO_MUTUAL"
            }
          }
        }
      }
    ]
"""
import math
from collections.abc import Hashable
import jc.utils
from jc.exceptions import LibraryNotInstalled, ParseError


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.10'
    description = 'YAML file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Using the ruamel.yaml library at https://pypi.org/project/ruamel.yaml'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'file', 'string']


__version__ = info.version


def _process(proc_data):
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Each dictionary represents a YAML document.
    """
    # No further processing
    return proc_data


def parse(data, raw=False, quiet=False):
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries representing the YAML documents.
    """
    # check if yaml library is installed and fail gracefully if it is not
    try:
        from ruamel.yaml import YAML
        from ruamel.yaml.constructor import SafeConstructor, ConstructorError, DuplicateKeyError
        from ruamel.yaml.composer import Composer
        from ruamel.yaml.comments import CommentedKeySeq, CommentedKeyMap, CommentedSet
        from ruamel.yaml.nodes import MappingNode, SequenceNode
    except Exception:
        raise LibraryNotInstalled('The ruamel.yaml library is not installed.')

    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output = []

    if jc.utils.has_data(data):

        # the changes below are made on subclasses so the ruamel.yaml
        # classes stay unchanged for other code in the same process

        # disable plugins since we don't use them and in ruamel.yaml
        # versions prior to 0.17.0 the use of __file__ in the plugin code
        # is incompatible with the pyoxidizer packager
        class JcYAML(YAML):
            def official_plug_ins(self):
                return []

        # output size of the keys copied by merge keys (<<)
        merge_size = [0]
        merge_limit = jc.utils.expansion_limit(len(data))

        # the safe constructor loads plain dictionaries and lists. jc does
        # not use the round-trip constructor's bookkeeping for writing a
        # document back, which is slow for some documents. Mappings are
        # built like the round-trip constructor builds them: merged keys
        # follow the mapping's own keys, and sequences and mappings used as
        # keys load as CommentedKeySeq and CommentedKeyMap. add_constructor()
        # gives the subclass its own copy of the constructor table.
        class JcConstructor(SafeConstructor):
            def construct_yaml_map(self, node):
                data = {}
                yield data
                data.update(self.construct_jc_mapping(node))

            def construct_yaml_set(self, node):
                data = CommentedSet()
                yield data
                data |= self.construct_jc_mapping(node).keys()

            def construct_jc_unknown(self, node):
                """Load a value with an unknown tag as if it had no tag"""
                if isinstance(node, MappingNode):
                    return self.construct_yaml_map(node)
                if isinstance(node, SequenceNode):
                    return self.construct_yaml_seq(node)
                return self.construct_scalar(node)

            def construct_merge_sources(self, node, value_node):
                """Return the mappings merged by a `<<` key"""
                if isinstance(value_node, MappingNode):
                    return [self.construct_object(value_node, deep=True)]
                if isinstance(value_node, SequenceNode):
                    sources = []
                    for subnode in value_node.value:
                        if not isinstance(subnode, MappingNode):
                            raise ConstructorError(
                                'while constructing a mapping',
                                node.start_mark,
                                'expected a mapping for merging, but found %s' % subnode.id,
                                subnode.start_mark
                            )
                        sources.append(self.construct_object(subnode, deep=True))
                    return sources
                raise ConstructorError(
                    'while constructing a mapping',
                    node.start_mark,
                    'expected a mapping or list of mappings for merging, but found %s' % value_node.id,
                    value_node.start_mark
                )

            def construct_jc_mapping(self, node):
                """Return a dictionary with the mapping's own and merged keys"""
                if not isinstance(node, MappingNode):
                    raise ConstructorError(
                        None, None,
                        'expected a mapping node, but found %s' % node.id,
                        node.start_mark
                    )
                mapping = {}
                sources = []
                for key_node, value_node in node.value:
                    if key_node.tag == 'tag:yaml.org,2002:merge':
                        if sources:
                            raise DuplicateKeyError(
                                'while constructing a mapping',
                                node.start_mark,
                                'found duplicate merge key "<<"',
                                key_node.start_mark
                            )
                        sources = self.construct_merge_sources(node, value_node)
                        continue
                    key = self.construct_object(key_node, deep=True)
                    if isinstance(key, list):
                        key = CommentedKeySeq(key)
                    elif isinstance(key, dict):
                        key = CommentedKeyMap(key)
                    if not isinstance(key, Hashable):
                        raise ConstructorError(
                            'while constructing a mapping',
                            node.start_mark,
                            'found unhashable key',
                            key_node.start_mark
                        )
                    if key in mapping:
                        raise DuplicateKeyError(
                            'while constructing a mapping',
                            node.start_mark,
                            'found duplicate key "%s"' % (key,),
                            key_node.start_mark
                        )
                    mapping[key] = self.construct_object(value_node, deep=True)
                # the first mapping in a merge list has precedence, so a
                # repeat of it adds nothing
                merged = set()
                for source in sources:
                    if id(source) in merged:
                        continue
                    merged.add(id(source))
                    for key, value in source.items():
                        if key not in mapping:
                            mapping[key] = value
                            # the keys are copied now, unlike aliases, so
                            # count their output size towards the limit
                            # before they use more memory. "key":0 is the
                            # shortest output for an entry.
                            merge_size[0] += len(key) + 4 if isinstance(key, str) else 5
                            if merge_size[0] > merge_limit:
                                raise ParseError(
                                    'Output would be too large: merge keys expand '
                                    f'to more than {merge_limit} characters.'
                                )
                return mapping

        JcConstructor.add_constructor('tag:yaml.org,2002:map', JcConstructor.construct_yaml_map)
        JcConstructor.add_constructor('tag:yaml.org,2002:set', JcConstructor.construct_yaml_set)
        JcConstructor.add_constructor(None, JcConstructor.construct_jc_unknown)

        # a reused anchor name is valid YAML (the later anchor applies), so
        # don't write a warning for each one, even with quiet=True
        class JcComposer(Composer):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.warn_double_anchors = False

        str_constructor = SafeConstructor.yaml_constructors['tag:yaml.org,2002:str']

        # modify the timestamp constructor to output datetime objects as
        # strings since JSON does not support datetime objects
        JcConstructor.add_constructor('tag:yaml.org,2002:timestamp', str_constructor)

        # modify the value constructor to output values starting with a
        # literal "=" as a string.
        JcConstructor.add_constructor('tag:yaml.org,2002:value', str_constructor)

        # load nan and inf as None since JSON does not support them
        float_constructor = SafeConstructor.yaml_constructors['tag:yaml.org,2002:float']

        def finite_float_constructor(constructor, node):
            value = float_constructor(constructor, node)
            if isinstance(value, float) and not math.isfinite(value):
                return None
            return value

        JcConstructor.add_constructor('tag:yaml.org,2002:float', finite_float_constructor)

        # the pure Python parser resolves tags like the round-trip loader
        # (YAML 1.2 by default) and loads values that start with a literal "="
        yaml = JcYAML(typ='safe', pure=True)
        yaml.Constructor = JcConstructor
        yaml.Composer = JcComposer

        for document in yaml.load_all(data):
            raw_output.append(document)

        # aliases load as shared objects that are written out in full for
        # each reference, so limit how much the output can grow from them
        jc.utils.expansion_check(raw_output, len(data))

    return raw_output if raw else _process(raw_output)
