r"""jc - JSON Convert X.509 Certificate format file parser

This parser will convert DER and PEM encoded X.509 certificate files,
including DER-encoded certificate chains (`SEQUENCE OF Certificate`).

You can convert other certificate formats (e.g. PKCS #7, PKCS #12, etc.) by
processing them through a program like `openssl` and sending the output to
`jc`. (See examples below)

> Note: `jc` does not verify the integrity of the certificate, which
> requires calculating the hash of the certificate body and comparing it to
> the the hash in the certificate's signature after it is decrypted with the
> issuer certificate's public key.

Usage (cli):

    $ cat certificate.pem | jc --x509-cert

Usage (module):

    import jc
    result = jc.parse('x509_cert', x509_cert_file_output)

Schema:

    [
      {
        "tbs_certificate": {
          "version":                      string,
          "serial_number":                string,  # [0]
          "serial_number_str":            string,
          "signature": {
            "algorithm":                  string,
            "parameters":                 string/null,
          },
          "issuer": {  # [5]
            "country_name":               string,
            "state_or_province_name":     string,
            "locality_name":              string,
            "organization_name":          string,
            "organizational_unit_name":   string,
            "common_name":                string,
            "email_address":              string,
            "serial_number":              string,   # [0]
            "serial_number_str":          string
          },
          "validity": {
            "not_before":                 integer,  # [1]
            "not_after":                  integer,  # [1]
            "not_before_iso":             string,
            "not_after_iso":              string
          },
          "subject": {  # [5]
            "country_name":               string,
            "state_or_province_name":     string,
            "locality_name":              string,
            "organization_name":          string,
            "organizational_unit_name":   string,
            "common_name":                string,
            "email_address":              string,
            "serial_number":              string,   # [0]
            "serial_number_str":          string
          },
          "subject_public_key_info": {
            "algorithm": {
              "algorithm":                string,
              "parameters":               string/null,
            },
            "public_key": {  # [6]
              "modulus":                  string,  # [0]
              "public_exponent":          integer
            }
          },
          "issuer_unique_id":             string/null,
          "subject_unique_id":            string/null,
          "extensions": [
            {
              "extn_id":                  string,
              "critical":                 boolean,
              "extn_value":               array/object/string/integer  # [2]
            }
          ]
        },
        "signature_algorithm": {
          "algorithm":                    string,
          "parameters":                   string/null
        },
        "signature_value":                string  # [0]
      }
    ]

    [0] in colon-delimited hex notation
    [1] time-zone-aware (UTC) epoch timestamp
    [2] See below for well-known Extension schemas:

        Basic Constraints:
        {
          "extn_id":                          "basic_constraints",
          "critical":                         boolean,
          "extn_value": {
            "ca":                             boolean,
            "path_len_constraint":            string/null
          }
        }

        Key Usage:
        {
          "extn_id":                          "key_usage",
          "critical":                         boolean,
          "extn_value": [
                                              string
          ]
        }

        Key Identifier:
        {
          "extn_id":                          "key_identifier",
          "critical":                         boolean,
          "extn_value":                       string  # [0]
        }

        Authority Key Identifier:
        {
          "extn_id":                             "authority_key_identifier",
          "critical":                            boolean,
          "extn_value": {
            "key_identifier":                    string,       # [0]
            "authority_cert_issuer":             array/null,
            "authority_cert_issuer_general_names": [  # [3]
              {
                "type":                          string,       # [4]
                "value":                         string/object
              }
            ],
            "authority_cert_serial_number":      string/null,  # [0]
            "authority_cert_serial_number_str":  string
          }
        }

        Subject Alternative Name:
        {
          "extn_id":                          "subject_alt_name",
          "critical":                         boolean,
          "extn_value": [
                                              string/object
          ],
          "extn_value_general_names": [  # [3]
            {
              "type":                         string,  # [4]
              "value":                        string/object
            }
          ]
        }

        Issuer Alternative Name:
        {
          "extn_id":                          "issuer_alt_name",
          "critical":                         boolean,
          "extn_value": [
                                              string/object
          ],
          "extn_value_general_names": [  # [3]
            {
              "type":                         string,  # [4]
              "value":                        string/object
            }
          ]
        }

        Certificate Policies:
        {
          "extn_id":                          "certificate_policies",
          "critical":                         boolean,
          "extn_value": [
            {
              "policy_identifier":            string,
              "policy_qualifiers": [          array or null
                {
                  "policy_qualifier_id":      string,
                  "qualifier":                string
                }
              ]
            }
          ]
        }

        Signed Certificate Timestamp List:
        {
          "extn_id":                    "signed_certificate_timestamp_list",
          "critical":                   boolean,
          "extn_value":                 string  # [0]
        }

        Authority Information Access:
        {
          "extn_id":                          "authority_information_access",
          "critical":                         boolean,
          "extn_value": [
            {
              "access_method":                string,
              "access_location":              string/object,
              "access_location_type":         string  # [4]
            }
          ]
        }

        Subject Information Access:
        {
          "extn_id":                          "subject_information_access",
          "critical":                         boolean,
          "extn_value": [
            {
              "access_method":                string,
              "access_location":              string/object,
              "access_location_type":         string  # [4]
            }
          ]
        }

        CRL Distribution Points:
        {
          "extn_id":                          "crl_distribution_points",
          "critical":                         boolean,
          "extn_value": [
            {
              "distribution_point": [
                                              string/object
              ],
              "distribution_point_general_names": [  # [3]
                {
                  "type":                     string,  # [4]
                  "value":                    string/object
                }
              ],
              "reasons":                      array/null,
              "crl_issuer": [
                                              string/object
              ],
              "crl_issuer_general_names": [  # [3]
                {
                  "type":                     string,  # [4]
                  "value":                    string/object
                }
              ]
            }
          ]
        }

        Freshest CRL:
        {
          "extn_id":                          "freshest_crl",
          "critical":                         boolean,
          "extn_value": [
            {
              "distribution_point": [
                                              string/object
              ],
              "distribution_point_general_names": [  # [3]
                {
                  "type":                     string,  # [4]
                  "value":                    string/object
                }
              ],
              "reasons":                      array/null,
              "crl_issuer": [
                                              string/object
              ],
              "crl_issuer_general_names": [  # [3]
                {
                  "type":                     string,  # [4]
                  "value":                    string/object
                }
              ]
            }
          ]
        }

        Name Constraints:
        {
          "extn_id":                          "name_constraints",
          "critical":                         boolean,
          "extn_value": {
            "permitted_subtrees": [
              {
                "base":                       string/object,
                "base_type":                  string,  # [4]
                "minimum":                    integer,
                "maximum":                    integer/null
              }
            ],
            "excluded_subtrees": [
              {
                "base":                       string/object,
                "base_type":                  string,  # [4]
                "minimum":                    integer,
                "maximum":                    integer/null
              }
            ]
          }
        }

    [3] present when the field before it is a list of GeneralNames
    [4] GeneralName type: dns_name, rfc822_name, uniform_resource_identifier,
        ip_address, directory_name, registered_id, other_name, x400_address
        or edi_party_name
    [5] a name attribute that appears more than once is an array of its
        values (e.g. two organizational_unit_name values)
    [6] a string in colon-delimited hex notation for elliptic curve keys

Examples:

    $ cat entrust-ec1.pem | jc --x509-cert -p
    [
      {
        "tbs_certificate": {
          "version": "v3",
          "serial_number": "a6:8b:79:29:00:00:00:00:50:d0:91:f9",
          "signature": {
            "algorithm": "sha384_ecdsa",
            "parameters": null
          },
          "issuer": {
            "country_name": "US",
            "organization_name": "Entrust, Inc.",
            "organizational_unit_name": [
              "See www.entrust.net/legal-terms",
              "(c) 2012 Entrust, Inc. - for authorized use only"
            ],
            "common_name": "Entrust Root Certification Authority - EC1"
          },
          "validity": {
            "not_before": 1355844336,
            "not_after": 2144764536,
            "not_before_iso": "2012-12-18T15:25:36+00:00",
            "not_after_iso": "2037-12-18T15:55:36+00:00"
          },
          "subject": {
            "country_name": "US",
            "organization_name": "Entrust, Inc.",
            "organizational_unit_name": [
              "See www.entrust.net/legal-terms",
              "(c) 2012 Entrust, Inc. - for authorized use only"
            ],
            "common_name": "Entrust Root Certification Authority - EC1"
          },
          "subject_public_key_info": {
            "algorithm": {
              "algorithm": "ec",
              "parameters": "secp384r1"
            },
            "public_key": "04:84:13:c9:d0:ba:6d:41:7b:e2:6c:d0:eb:55:..."
          },
          "issuer_unique_id": null,
          "subject_unique_id": null,
          "extensions": [
            {
              "extn_id": "key_usage",
              "critical": true,
              "extn_value": [
                "crl_sign",
                "key_cert_sign"
              ]
            },
            {
              "extn_id": "basic_constraints",
              "critical": true,
              "extn_value": {
                "ca": true,
                "path_len_constraint": null
              }
            },
            {
              "extn_id": "key_identifier",
              "critical": false,
              "extn_value": "b7:63:e7:1a:dd:8d:e9:08:a6:55:83:a4:e0:6a:..."
            }
          ]
        },
        "signature_algorithm": {
          "algorithm": "sha384_ecdsa",
          "parameters": null
        },
        "signature_value": "30:64:02:30:61:79:d8:e5:42:47:df:1c:ae:53:..."
      }
    ]

    $ openssl pkcs7 -in thawte.p7b -inform der -print_certs | \\
              jc --x509-cert -p
    [
      {
        "tbs_certificate": {
          "version": "v3",
          "serial_number": "34:4e:d5:57:20:d5:ed:ec:49:f4:2f:ce:37:db...",
          "signature": {
            "algorithm": "sha1_rsa",
            "parameters": null
          },
          "issuer": {
            "country_name": "US",
            "organization_name": "thawte, Inc.",
            "organizational_unit_name": [
              "Certification Services Division",
              "(c) 2006 thawte, Inc. - For authorized use only"
            ],
            "common_name": "thawte Primary Root CA"
          },
          "validity": {
            "not_before": 1163721600,
            "not_after": 2099865599,
            "not_before_iso": "2006-11-17T00:00:00+00:00",
            "not_after_iso": "2036-07-16T23:59:59+00:00"
          },
          "subject": {
            "country_name": "US",
            "organization_name": "thawte, Inc.",
            "organizational_unit_name": [
              "Certification Services Division",
              "(c) 2006 thawte, Inc. - For authorized use only"
            ],
            "common_name": "thawte Primary Root CA"
          },
          "subject_public_key_info": {
            "algorithm": {
              "algorithm": "rsa",
              "parameters": null
            },
            "public_key": {
              "modulus": "ac:a0:f0:fb:80:59:d4:9c:c7:a4:cf:9d:a1:59:73...",
              "public_exponent": 65537
            }
          },
          "issuer_unique_id": null,
          "subject_unique_id": null,
          "extensions": [
            {
              "extn_id": "basic_constraints",
              "critical": true,
              "extn_value": {
                "ca": true,
                "path_len_constraint": null
              }
            },
            {
              "extn_id": "key_usage",
              "critical": true,
              "extn_value": [
                "crl_sign",
                "key_cert_sign"
              ]
            },
            {
              "extn_id": "key_identifier",
              "critical": false,
              "extn_value": "7b:5b:45:cf:af:ce:cb:7a:fd:31:92:1a:6a:b6:..."
            }
          ]
        },
        "signature_algorithm": {
          "algorithm": "sha1_rsa",
          "parameters": null
        },
        "signature_value": "79:11:c0:4b:b3:91:b6:fc:f0:e9:67:d4:0d:6e..."
      }
    ]

    $ openssl pkcs12 -info -in certificate.pfx \\
              -passin pass: -passout pass: | \\
              jc --x509-cert -p
    [
      {
        "tbs_certificate": {
          "version": "v3",
          "serial_number": "01",
          "signature": {
            "algorithm": "sha1_rsa",
            "parameters": null
          },
          "issuer": {
            "country_name": "FR",
            "state_or_province_name": "Alsace",
            "locality_name": "Strasbourg",
            "organization_name": "www.freelan.org",
            "organizational_unit_name": "freelan",
            "common_name": "Freelan Sample Certificate Authority",
            "email_address": "contact@freelan.org"
          },
          "validity": {
            "not_before": 1335522678,
            "not_after": 1650882678,
            "not_before_iso": "2012-04-27T10:31:18+00:00",
            "not_after_iso": "2022-04-25T10:31:18+00:00"
          },
          "subject": {
            "country_name": "FR",
            "state_or_province_name": "Alsace",
            "organization_name": "www.freelan.org",
            "organizational_unit_name": "freelan",
            "common_name": "alice",
            "email_address": "contact@freelan.org"
          },
          "subject_public_key_info": {
            "algorithm": {
              "algorithm": "rsa",
              "parameters": null
            },
            "public_key": {
              "modulus": "dd:6d:bd:f8:80:fa:d7:de:1b:1f:a7:a3:2e:b2:02...",
              "public_exponent": 65537
            }
          },
          "issuer_unique_id": null,
          "subject_unique_id": null,
          "extensions": [
            {
              "extn_id": "basic_constraints",
              "critical": false,
              "extn_value": {
                "ca": false,
                "path_len_constraint": null
              }
            },
            {
              "extn_id": "2.16.840.1.113730.1.13",
              "critical": false,
              "extn_value": "16:1d:4f:70:65:6e:53:53:4c:20:47:65:6e:65..."
            },
            {
              "extn_id": "key_identifier",
              "critical": false,
              "extn_value": "59:5f:c9:13:ba:1b:cc:b9:a8:41:4a:8a:49:79..."
            },
            {
              "extn_id": "authority_key_identifier",
              "critical": false,
              "extn_value": {
                "key_identifier": "23:6c:2d:3d:3e:29:5d:78:b8:6c:3e:aa...",
                "authority_cert_issuer": null,
                "authority_cert_serial_number": null
              }
            }
          ]
        },
        "signature_algorithm": {
          "algorithm": "sha1_rsa",
          "parameters": null
        },
        "signature_value": "13:e7:02:45:3e:a7:ab:bd:b8:da:e7:ef:74:88..."
      }
    ]
"""
import binascii
import re
from collections import OrderedDict
from datetime import datetime, timezone
from typing import List, Dict, Tuple, Union
import jc.utils
from jc.parsers.asn1crypto import core, pem, x509, jc_global
from jc.parsers.asn1crypto.util import extended_datetime


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.7'
    description = 'X.509 PEM and DER certificate file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    details = 'Using the asn1crypto library at https://github.com/wbond/asn1crypto/releases/tag/1.5.1'
    compatible = ['linux', 'darwin', 'cygwin', 'win32', 'aix', 'freebsd']
    tags = ['standard', 'file', 'string', 'binary']


__version__ = info.version


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    return proc_data


def _i2b(integer: int) -> bytes:
    """Convert long integers into a bytes object (big endian)"""
    # zero has a bit length of 0 but is still encoded as one byte (00)
    return integer.to_bytes(max(1, (integer.bit_length() + 7) // 8), byteorder='big')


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


def _is_der(data: bytes) -> bool:
    """
    Returns True if the data starts with the header of a DER or BER encoded
    SEQUENCE. Such data is one encoded object and not a PEM file. Its values
    can hold any bytes, including the text of a PEM block, so it must not be
    searched for PEM blocks.
    """
    # SEQUENCE tag, also in the multi-byte form that some DER readers accept,
    # and the first length byte
    der_match = re.match(rb'(?:\x30|\x3f\x80*\x10)(.)', data, re.DOTALL)
    if not der_match:
        return False

    length_byte = ord(der_match.group(1))

    # A long or indefinite form length is never the start of a text file
    if length_byte >= 0x80:
        return True

    # A short form length is also what text that starts with "0" looks like,
    # so the object has to be the whole input
    return der_match.end() + length_byte == len(data)


def _serial_number(value) -> Tuple[str, str]:
    """Return the hex and text forms of a serial number"""
    # according to the spec this field can be string or integer
    if isinstance(value, int):
        v_str = str(value)
        if value < 0:
            v_hex = "(Negative)" + _b2a(_i2b(abs(value)))
        else:
            v_hex = _b2a(_i2b(value))
    else:
        v_str = str(value)
        v_hex = _b2a(v_str.encode())
    return v_hex, v_str


# Keys that hold a certificate serial number. These can have 20 octets, which
# many JSON readers round, so they are written in hex with the decimal form
# next to them.
_SERIAL_NUMBER_KEYS = {
    'serial_number',                  # a certificate, and the X.520 name attribute
    'authority_cert_serial_number'    # authorityKeyIdentifier
}


def _general_names(names: List) -> List[Dict]:
    """
    Convert the native value of a GeneralNames into a list of objects that
    keep the GeneralName type next to each value
    """
    return [
        {
            'type': getattr(name, 'general_name_type', None),
            'value': _fix_objects(name)
        }
        for name in names
    ]


def _fix_objects(obj):
    """
    Recursively traverse the nested dictionary or list and convert objects
    into JSON serializable types.
    """
    if isinstance(obj, x509.TypedGeneralNameStr):
        obj = str(obj)

    # e.g. a list item of a name attribute that appears more than once
    if isinstance(obj, bytes):
        obj = _b2a(obj)

    if isinstance(obj, tuple):
        obj = list(obj)

    if isinstance(obj, set):
        obj = sorted(list(obj))

    if isinstance(obj, OrderedDict):
        obj = dict(obj)

    if isinstance(obj, dict):
        # keys added after the key they describe: GeneralName types
        added: Dict = {}

        for k, v in obj.copy().items():
            if isinstance(v, x509.GeneralNamesList):
                added[k] = {f'{k}_general_names': _general_names(v)}

            elif isinstance(v, (x509.TypedGeneralNameStr, x509.TypedGeneralNameDict)):
                added[k] = {f'{k}_type': v.general_name_type}

            # an optional serial number that the object does not have stays None
            if k in _SERIAL_NUMBER_KEYS and v is not None:
                # a name that holds the attribute more than once gives a list
                if isinstance(v, list):
                    serials = [_serial_number(i) for i in v]
                    v_hex = [i[0] for i in serials]
                    v_str = [i[1] for i in serials]
                else:
                    v_hex, v_str = _serial_number(v)
                obj.update(
                    {
                        k: v_hex,
                        f'{k}_str': v_str
                    }
                )
                continue

            # a revoked certificate in a CRL, which is also kept as an integer
            if k == 'user_certificate':
                v_hex, v_str = _serial_number(v)
                added[k] = {f'{k}_hex': v_hex, f'{k}_str': v_str}
                continue

            if k == 'modulus':
                obj.update({k: _b2a(_i2b(v))})
                continue

            # a GeneralizedTime in year 0 is returned as an extended_datetime,
            # which is not a datetime subclass
            if isinstance(v, (datetime, extended_datetime)):
                # a GeneralizedTime without a time zone is returned as a
                # naive datetime. Use UTC so the result does not depend on
                # the local time zone.
                if v.tzinfo is None:
                    v = v.replace(tzinfo=timezone.utc)
                iso = v.isoformat()
                v = int(round(v.timestamp()))
                obj.update({k: v, f'{k}_iso': iso})
                continue

            if isinstance(v, bytes):
                v = _b2a(v)
                obj.update({k: v})
                continue

            if isinstance(v, tuple):
                v = list(v)
                obj.update({k: v})

            if isinstance(v, set):
                v = sorted(list(v))
                obj.update({k: v})

            if isinstance(v, OrderedDict):
                v = dict(v)
                obj.update({k: v})

            if isinstance(v, dict):
                obj.update({k: _fix_objects(v)})
                continue

            if isinstance(v, list):
                newlist = []
                for i in v:
                    newlist.append(_fix_objects(i))
                obj.update({k: newlist})
                continue

            if isinstance(v, x509.TypedGeneralNameStr):
                obj.update({k: str(v)})
                continue

        if added:
            new_obj: Dict = {}
            for k, v in obj.items():
                new_obj[k] = v
                if k in added:
                    new_obj.update(added[k])
            obj = new_obj

    if isinstance(obj, list):
        new_list = []
        for i in obj:
            new_list.append(_fix_objects(i))
        obj = new_list

    return obj


class _CertificateChain(core.SequenceOf):
    _child_spec = x509.Certificate


def _parse_der(der_bytes: bytes) -> List[Dict]:
    """
    Parse a single DER-encoded X.509 certificate or a DER-encoded
    SEQUENCE OF Certificate (certificate chain).
    """
    try:
        cert = x509.Certificate.load(der_bytes)
        return [_fix_objects(cert.native)]
    except ValueError as err:
        try:
            chain = _CertificateChain.load(der_bytes)
            certs = [_fix_objects(cert.native) for cert in chain]
        except ValueError:
            raise err

        if not certs:
            raise err

        return certs


def parse(
    data: Union[str, bytes],
    raw: bool = False,
    quiet: bool = False
) -> List[Dict]:
    """
    Main text parsing function

    Parameters:

        data:        (string or bytes) text or binary data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc_global.quiet = quiet  # to inject quiet setting into asn1crypto library

    raw_output: List = []

    if jc.utils.has_data(data):
        # convert to bytes, if not already, for PEM detection since that's
        # what pem.detect() needs. (cli.py will auto-convert to UTF-8 if it can)
        try:
            der_bytes = bytes(data, 'utf-8')  # type: ignore
        except TypeError:
            der_bytes = data  # type: ignore

        if not _is_der(der_bytes) and pem.detect(der_bytes):
            certs = []
            for type_name, headers, der_bytes in pem.unarmor(der_bytes, multiple=True):
                if type_name in ('CERTIFICATE', 'X509 CERTIFICATE', 'TRUSTED CERTIFICATE'):
                    certs.append(x509.Certificate.load(der_bytes))

            raw_output = [_fix_objects(cert.native) for cert in certs]

        else:
            raw_output = _parse_der(der_bytes)

    return raw_output if raw else _process(raw_output)
