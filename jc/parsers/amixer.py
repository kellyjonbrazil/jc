r"""jc - JSON Convert `amixer sget` command output parser

Usage (cli):

    $ amixer sget <control_name> | jc --amixer
    $ amixer sget Master | jc --amixer
    $ amixer sget Capture | jc --amixer
    $ amixer sget Speakers | jc --amixer

Usage (module):

    import jc
    result = jc.parse('amixer', <amixer_sget_command_output>)

Schema:

    {
        "control_name":                     string,
        "capabilities": [
                                            string
        ],
        "playback_channels": [
                                            string
        ],
        "limits": {
            "playback_min":                 integer,
            "playback_max":                 integer
        },
        "<channel>": {                                # [0]
            "playback_value":               integer,  # [1]
            "percentage":                   integer,  # [1]
            "db":                           float,    # [1]
            "status":                       boolean   # [2]
        }
    }

    [0] mono, front_left, front_right, rear_left, rear_right, front_center,
        woofer, side_left, side_right, or rear_center
    [1] missing if the control has no volume
    [2] missing if the control has no switch

Examples:

    $ amixer sget Master | jc --amixer -p
    {
      "control_name": "Capture",
      "capabilities": [
        "cvolume",
        "cswitch"
      ],
      "playback_channels": [],
      "limits": {
        "playback_min": 0,
        "playback_max": 63
      },
      "front_left": {
        "playback_value": 63,
        "percentage": 100,
        "db": 30.0,
        "status": true
      },
      "front_right": {
        "playback_value": 63,
        "percentage": 100,
        "db": 30.0,
        "status": true
      }
    }

    $ amixer sget Master | jc --amixer -p -r
    {
        "control_name": "Master",
        "capabilities": [
            "pvolume",
            "pvolume-joined",
            "pswitch",
            "pswitch-joined"
        ],
        "playback_channels": [
            "Mono"
        ],
        "limits": {
            "playback_min": "0",
            "playback_max": "87"
        },
        "mono": {
            "playback_value": "87",
            "percentage": "100%",
            "db": "0.00db",
            "status": "on"
        }
    }
"""
import re
from typing import Dict

import jc.utils
from jc.utils import convert_to_int
from jc.exceptions import ParseError

class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`amixer` command parser'
    author = 'Eden Refael'
    author_email = 'edenraf@hotmail.com'
    compatible = ['linux']
    magic_commands = ['amixer']
    tags = ['command']


__version__ = info.version

# channel names printed by amixer and their field names
_CHANNELS = {
    "Mono": "mono",
    "Front Left": "front_left",
    "Front Right": "front_right",
    "Rear Left": "rear_left",
    "Rear Right": "rear_right",
    "Front Center": "front_center",
    "Woofer": "woofer",
    "Side Left": "side_left",
    "Side Right": "side_right",
    "Rear Center": "rear_center"
}


def _process(proc_data: Dict) -> Dict:
    """
    Processes raw structured data to match the schema requirements.

    Parameters:
        proc_data: (dict) raw structured data from the parser

    Returns:
        (dict) processed structured data adhering to the schema
    """
    if not proc_data:
        return {}

    # Initialize the processed dictionary
    processed = {
        "control_name": proc_data.get("control_name", ""),
        "capabilities": proc_data.get("capabilities", []),
        "playback_channels": proc_data.get("playback_channels", []),
        "limits": {
            "playback_min": convert_to_int(proc_data.get("limits", {}).get("playback_min", 0)),
            "playback_max": convert_to_int(proc_data.get("limits", {}).get("playback_max", 0)),
        },
    }

    # Process Mono or channel-specific data
    for channel in _CHANNELS.values():
        if channel in proc_data:
            channel_data = proc_data[channel]
            entry = {}
            # a switch has no volume and a volume may have no switch
            if "playback_value" in channel_data:
                entry["playback_value"] = convert_to_int(channel_data["playback_value"])
            if "percentage" in channel_data:
                entry["percentage"] = convert_to_int(channel_data["percentage"].strip("%"))
            if "db" in channel_data:
                entry["db"] = float(channel_data["db"].strip("db"))
            if "status" in channel_data:
                entry["status"] = channel_data["status"] == "on"
            processed[channel] = entry

    return processed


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
    """
    The Algorithm for parsing the `amixer sget` command, Input Explained/Rules/Pseudo Algorithm:
    1. There will always be the first line which tells the user about the control name.
    2. There will always be the Capabilities which include many of capabilities - It will be listed and separated by `" "`.
    3. After that we'll need to distinct between the Channel - Could be many of channels - It will be listed and separated
       by `" "`.
        3a. Capture channels - List of channels
        3b. Playback channels - List of channels
    4. Limits - We'll always have the minimum limit and the maximum limit.

    Input Example:
        1."":~$ amixer sget Capture
        Simple mixer control 'Capture',0
          Capabilities: cvolume cswitch
          Capture channels: Front Left - Front Right
          Limits: Capture 0 - 63
          Front Left: Capture 63 [100%] [30.00db] [on]
          Front Right: Capture 63 [100%] [30.00db] [on]

        2."":~$ amixer sget Master
        Simple mixer control 'Master',0
          Capabilities: pvolume pvolume-joined pswitch pswitch-joined
          Playback channels: Mono
          Limits: Playback 0 - 87
          Mono: Playback 87 [100%] [0.00db] [on]

        3."":~$ amixer sget Speaker
        Simple mixer control 'Speaker',0
          Capabilities: pvolume pswitch
          Playback channels: Front Left - Front Right
          Limits: Playback 0 - 87
          Mono:
          Front Left: Playback 87 [100%] [0.00db] [on]
          Front Right: Playback 87 [100%] [0.00db] [on]

        4."":~$ amixer sget Headphone
        Simple mixer control 'Headphone',0
          Capabilities: pvolume pswitch
          Playback channels: Front Left - Front Right
          Limits: Playback 0 - 87
          Mono:
          Front Left: Playback 0 [0%] [-65.25db] [off]
          Front Right: Playback 0 [0%] [-65.25db] [off]
    """
    # checks os compatibility and print a stderr massage if not compatible. quiet True could remove this check.
    jc.utils.compatibility(__name__, info.compatible, quiet)

    # check if string
    jc.utils.input_type_check(data)

    # starts the parsing from here
    mapping: Dict = {}

    if jc.utils.has_data(data):
        # split lines and than work on each line
        lines = jc.utils.splitlines(data)
        first_line = lines[0].strip()

        # Extract the control name from the first line
        if first_line.startswith("Simple mixer control"):
            control_name = first_line.split("'")[1]
        else:
            raise ParseError("Invalid amixer output format: missing control name.")
        # map the control name
        mapping["control_name"] = control_name

        # Process subsequent lines for capabilities, channels, limits, and channel-specific mapping.
        # gets the lines from the next line - because we already took care the first line.
        for line in lines[1:]:
            # strip the line (maybe there are white spaces in the begin&end)
            line = line.strip()

            if line.startswith("Capabilities:"):
                mapping["capabilities"] = line.split(":")[1].strip().split()
            elif line.startswith("Playback channels:"):
                mapping["playback_channels"] = line.split(":")[1].strip().split(" - ")
            elif line.startswith("Limits:"):
                # "Playback 0 - 87", "Capture 0 - 63", both of them, or only
                # "0 - 3" for a volume common to playback and capture
                limits = re.search(r"(-?\d+) - (-?\d+)", line)
                if limits:
                    mapping["limits"] = {
                        "playback_min": limits[1],
                        "playback_max": limits[2]
                    }
            elif line.split(":")[0] in _CHANNELS:
                # Identify the channel name and parse its information
                channel_name = _CHANNELS[line.split(":")[0]]
                channel_info = line.split(":")[1].strip()
                # Examples: "Playback 255 [100%] [0.00dB] [on]", "Playback [on]"
                # (switch only), "0 [0%] [0.00dB]" (common volume) and
                # "[on] Playback 255 [100%] [0.00dB]" (common switch)
                channel_data = channel_info.split()
                if not channel_data:
                    continue

                # only read the capture values when there are no other values
                if "Capture" in channel_data[1:]:
                    channel_data = channel_data[:channel_data.index("Capture")]

                # Store channel mapping in the dictionary
                channel = {}
                for item in channel_data:
                    value = item.strip("[]")
                    if value.lstrip("-").isdigit():
                        channel["playback_value"] = value
                    elif value.endswith("%"):
                        channel["percentage"] = value  # e.g., "100%"
                        channel["db"] = "0.0db"  # not all controls print a dB value
                    elif value.lower().endswith("db"):
                        channel["db"] = value.lower()
                    elif value in ("on", "off"):
                        channel["status"] = value

                mapping[channel_name] = channel

    return mapping if raw else _process(mapping)
