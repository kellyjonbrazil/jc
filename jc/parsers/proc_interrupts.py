r"""jc - JSON Convert `/proc/interrupts` file parser

Usage (cli):

    $ cat /proc/interrupts | jc --proc

or

    $ jc /proc/interrupts

or

    $ cat /proc/interrupts | jc --proc-interrupts

Usage (module):

    import jc
    result = jc.parse('proc', proc_interrupts_file)

or

    import jc
    result = jc.parse('proc_interrupts', proc_interrupts_file)

Schema:

    [
      {
        "irq":                      string,
        "cpu_num":                  integer,
        "interrupts": [
                                    integer
        ],
        "type":                     string/null,    # [0]
        "device": [
                                    string          # [1]
        ]
      }
    ]

    [0] null for the ERR, Err, MIS, and FIQ rows, which have no description
    [1] null if there is no device. This is the handler name in the FIQ row

Examples:

    $ cat /proc/interrupts | jc --proc -p
    [
      {
        "irq": "0",
        "cpu_num": 2,
        "interrupts": [
          18,
          0
        ],
        "type": "IO-APIC",
        "device": [
          "2-edge",
          "timer"
        ]
      },
      {
        "irq": "1",
        "cpu_num": 2,
        "interrupts": [
          0,
          73
        ],
        "type": "IO-APIC",
        "device": [
          "1-edge",
          "i8042"
        ]
      },
      ...
    ]

    $ cat /proc/interrupts | jc --proc-interrupts -p -r
    [
      {
        "irq": "0",
        "cpu_num": 2,
        "interrupts": [
          "18",
          "0"
        ],
        "type": "IO-APIC",
        "device": [
          "2-edge",
          "timer"
        ]
      },
      {
        "irq": "1",
        "cpu_num": 2,
        "interrupts": [
          "0",
          "73"
        ],
        "type": "IO-APIC",
        "device": [
          "1-edge",
          "i8042"
        ]
      },
      ...
    ]
"""
from typing import List, Dict, Optional
import jc.utils


class info():
    """Provides parser metadata (version, author, etc.)"""
    version = '1.2'
    description = '`/proc/interrupts` file parser'
    author = 'Kelly Brazil'
    author_email = 'kellyjonbrazil@gmail.com'
    compatible = ['linux']
    tags = ['file']
    hidden = True


__version__ = info.version


def _process(proc_data: List[Dict]) -> List[Dict]:
    """
    Final processing to conform to the schema.

    Parameters:

        proc_data:   (List of Dictionaries) raw structured data to process

    Returns:

        List of Dictionaries. Structured to conform to the schema.
    """
    for entry in proc_data:
        entry['interrupts'] = [int(x) for x in entry['interrupts']]

    return proc_data


def parse(
    data: str,
    raw: bool = False,
    quiet: bool = False
) -> List[Dict]:
    """
    Main text parsing function

    Parameters:

        data:        (string)  text data to parse
        raw:         (boolean) unprocessed output if True
        quiet:       (boolean) suppress warning messages if True

    Returns:

        List of Dictionaries. Raw or processed structured data.
    """
    jc.utils.compatibility(__name__, info.compatible, quiet)
    jc.utils.input_type_check(data)

    raw_output: List = []

    if jc.utils.has_data(data):
        data_lines = jc.utils.splitlines(data)

        # get the number of cpus
        cpu_num = len(data_lines[0].split())

        for line in filter(None, data_lines):

            # skip non-data lines
            if not ':' in line:
                continue

            # process data lines
            # The name ends at the colon. A count with 10 digits can follow it
            # without a space on ARM (e.g. `IPI0:2768808080`)
            name, _, values = line.partition(':')
            irq = name.strip()
            rest = values.split()

            interrupt_type: Optional[str] = None
            device: List[str] = []

            # one count for the whole system and no description. ARM prints
            # `Err`, other architectures `ERR`
            if irq in ('ERR', 'Err', 'MIS'):
                interrupts = rest

            # 32-bit ARM prints only the name of the FIQ handler
            elif irq == 'FIQ':
                interrupts = []
                device = rest

            elif irq.isdigit():
                if len(rest) <= cpu_num:
                    raise IndexError('pop from empty list')

                interrupts = rest[:cpu_num]
                interrupt_type = rest[cpu_num]
                device = rest[cpu_num + 1:]

            else:
                if len(rest) < cpu_num:
                    raise IndexError('pop from empty list')

                interrupts = rest[:cpu_num]
                interrupt_type = ' '.join(rest[cpu_num:])

            raw_output.append(
                {
                    'irq': irq,
                    'cpu_num': cpu_num,
                    'interrupts': interrupts,
                    'type': interrupt_type,
                    'device': device or None
                }
            )

    return raw_output if raw else _process(raw_output)
