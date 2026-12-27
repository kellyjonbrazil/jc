r"""jc - JSON Convert `wg show` command output parser

Parses the output of the `wg show all dump` command, providing structured JSON output for easy integration and analysis.

Usage (cli):

    $ wg show all dump | jc --wg-show

or

    $ jc wg show all dump

Usage (module):

    import jc
    result = jc.parse('wg-show', wg_command_output)

Schema:

    [
      {
        "device":                       string,
        "private_key":                  string,
        "public_key":                   string,
        "listen_port":                  integer,
        "fwmark":                       integer,
        "peers": [
          {
            "public_key":               string,
            "preshared_key":            string,
            "endpoint":                 string,
            "latest_handshake":         integer,
            "transfer_rx":              integer,
            "transfer_sx":              integer,
            "persistent_keepalive":     integer,
            "allowed_ips": [
                                        string
            ]
          }
        ]
      }
    ]

Examples:

    $ wg show all dump | jc --wg-show -p
    [
      {
        "device": "wg0",
        "private_key": "aEbVdvHSEp3oofHDNVCsUoaRSxk1Og8/pTLof5yF+1M=",
        "public_key": "OIxbQszw1chdO5uigAxpsl4fc/h04yMYafl72gUbakM=",
        "listen_port": 51820,
        "fwmark": null,
        "peers": [
          {
            "public_key": "sQFGAhSdx0aC7DmTFojzBOW8Ccjv1XV5+N9FnkZu5zc=",
            "preshared_key": null,
            "endpoint": "79.134.136.199:40036",
            "latest_handshake": 1728809756,
            "transfer_rx": 1378724,
            "transfer_sx": 406524,
            "persistent_keepalive": null,
            "allowed_ips": ["10.10.0.2/32"]
          },
          {
            "public_key": "B9csmpvrv4Q7gpjc6zAbNNO8hIOYfpBqxmik2aNpwwE=",
            "preshared_key": null,
            "endpoint": "79.134.136.199:35946",
            "latest_handshake": 1728809756,
            "transfer_rx": 4884248,
            "transfer_sx": 3544596,
            "persistent_keepalive": null,
            "allowed_ips": ["10.10.0.3/32"]
          },
          {
            "public_key": "miiSYR5UdevREhlWpmnci+vv/dEGLHbNtKu7u1CuOD4=",
            "preshared_key": null,
            "allowed_ips": ["10.10.0.4/32"]
          },
          {
            "public_key": "gx9+JHLHJvOfBNjTmZ8KQAnThFFiZMQrX1kRaYcIYzw=",
            "preshared_key": null,
            "endpoint": "173.244.225.194:45014",
            "latest_handshake": 1728809827,
            "transfer_rx": 1363652,
            "transfer_sx": 458252,
            "persistent_keepalive": null,
            "allowed_ips": ["10.10.0.5/32"]
          }
        ]
      }
    ]

    $ wg show all dump | jc --wg-show -p -r
    [
      {
        "device": "wg0",
        "private_key": "aEbVdvHSEp3oofHDNVCsUoaRSxk1Og8/pTLof5yF+1M=",
        "public_key": "OIxbQszw1chdO5uigAxpsl4fc/h04yMYafl72gUbakM=",
        "listen_port": 51820,
        "fwmark": null,
        "peers": {
          "sQFGAhSdx0aC7DmTFojzBOW8Ccjv1XV5+N9FnkZu5zc=": {
            "preshared_key": null,
            "endpoint": "79.134.136.199:40036",
            "latest_handshake": 1728809756,
            "transfer_rx": 1378724,
            "transfer_sx": 406524,
            "persistent_keepalive": -1,
            "allowed_ips": ["10.10.0.2/32"]
          },
          "B9csmpvrv4Q7gpjc6zAbNNO8hIOYfpBqxmik2aNpwwE=": {
            "preshared_key": null,
            "endpoint": "79.134.136.199:35946",
            "latest_handshake": 1728809756,
            "transfer_rx": 4884248,
            "transfer_sx": 3544596,
            "persistent_keepalive": -1,
            "allowed_ips": ["10.10.0.3/32"]
          },
          "miiSYR5UdevREhlWpmnci+vv/dEGLHbNtKu7u1CuOD4=": {
            "preshared_key": null,
            "allowed_ips": ["10.10.0.4/32"]
          },
          "gx9+JHLHJvOfBNjTmZ8KQAnThFFiZMQrX1kRaYcIYzw=": {
            "preshared_key": null,
            "endpoint": "173.244.225.194:45014",
            "latest_handshake": 1728809827,
            "transfer_rx": 1363652,
            "transfer_sx": 458252,
            "persistent_keepalive": -1,
            "allowed_ips": ["10.10.0.5/32"]
          }
        }
      }
    ]
"""

from typing import List, Dict, Optional, Union
from jc.exceptions import ParseError
from jc.jc_types import JSONDictType
import jc.utils
import re

PeerData = Dict[str, Union[Optional[str], Optional[int], List[str]]]
DeviceData = Dict[str, Union[Optional[str], Optional[int], Dict[str, PeerData]]]


class info:
    """Provides parser metadata (version, author, etc.)"""

    version = "1.3"
    description = "`wg show` command parser"
    author = "Hamza Saht"
    author_email = "hamzasaht01@gmail.com"
    compatible = ["linux", "darwin", "cygwin", "win32", "aix", "freebsd"]
    tags = ["command"]
    magic_commands = ["wg show"]


__version__ = info.version

# don't show the line in the error message: it can hold a private key
_NOT_DUMP_MESSAGE = "Only the output of `wg show all dump` is supported."


def _process(proc_data: List[DeviceData]) -> List[JSONDictType]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List[Dict]) Raw structured data to process

    Returns:

        List[Dict]: Structured data that conforms to the schema
    """
    processed_data: List[JSONDictType] = []
    for device in proc_data:
        processed_device = {
            "device": device["device"],
            "private_key": device.get("private_key"),
            "public_key": device.get("public_key"),
            "listen_port": device.get("listen_port"),
            "fwmark": device.get("fwmark"),
            "peers": [
                {
                    "public_key": peer_key,
                    "preshared_key": peer_data.get("preshared_key"),
                    "endpoint": peer_data.get("endpoint"),
                    "latest_handshake": peer_data.get("latest_handshake", 0),
                    "transfer_rx": peer_data.get("transfer_rx", 0),
                    "transfer_sx": peer_data.get("transfer_sx", 0),
                    "persistent_keepalive": peer_data.get("persistent_keepalive", -1),
                    "allowed_ips": peer_data.get("allowed_ips", []),
                }
                for peer_key, peer_data in device.get("peers", {}).items()
            ],
        }
        processed_data.append(processed_device)
    return processed_data


def _device_data(fields: List[str]) -> DeviceData:
    """Return the data of a device line, without the device name"""
    private_key, public_key, listen_port, fwmark = fields

    return {
        "private_key": None if private_key == "(none)" else private_key,
        "public_key": None if public_key == "(none)" else public_key,
        "listen_port": None if listen_port == "0" else int(listen_port),
        "fwmark": None if fwmark == "off" else int(fwmark, 0),
        "peers": {},
    }


def _peer_data(fields: List[str]) -> PeerData:
    """Return the data of a peer line, without the device name and public key"""
    _, preshared_key, endpoint, allowed_ips, handshake, rx, tx, keepalive = fields

    peer: PeerData = {
        "preshared_key": None if preshared_key == "(none)" else preshared_key,
        "endpoint": None if endpoint == "(none)" else endpoint,
        "latest_handshake": int(handshake),
        "transfer_rx": int(rx),
        "transfer_sx": int(tx),
        "persistent_keepalive": -1 if keepalive == "off" else int(keepalive),
        "allowed_ips": [] if allowed_ips == "(none)" else allowed_ips.split(","),
    }

    return {key: value for key, value in peer.items() if value is not None}


def parse(data: str, raw: bool = False, quiet: bool = False) -> List[JSONDictType]:
    """
    Main text parsing function.

    Parses the output of the `wg` command, specifically `wg show all dump`, into structured JSON format.

    Parameters:

        data:        (str)  Text data to parse, typically the output from `wg show all dump`
        raw:         (bool) If True, returns unprocessed output
        quiet:       (bool) Suppress warning messages if True

    Returns:

        List[Dict]: Parsed data in JSON-friendly format, either raw or processed.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: List[DeviceData] = []

    if jc.utils.has_data(data):
        for line in filter(None, jc.utils.splitlines(data)):
            device, *fields = re.split(r"\s+", line.strip())

            try:
                if len(fields) == 4:
                    raw_output.append({"device": device, **_device_data(fields)})

                # the peers follow the line of their device
                elif len(fields) == 8 and raw_output and raw_output[-1]["device"] == device:
                    public_key = fields[0]
                    raw_output[-1]["peers"][public_key] = _peer_data(fields)

                else:
                    raise ParseError(_NOT_DUMP_MESSAGE)

            # a field that should be a number isn't one
            except ValueError:
                raise ParseError(_NOT_DUMP_MESSAGE) from None

    return raw_output if raw else _process(raw_output)
