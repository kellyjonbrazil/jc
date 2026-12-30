[Home](https://kellyjonbrazil.github.io/jc/)
<a id="jc.parsers.ss"></a>

# jc.parsers.ss

jc - JSON Convert `ss` command output parser

> Note: The `-H` and `-s` options are not supported.

Usage (cli):

    $ ss | jc --ss

or

    $ jc ss

Usage (module):

    import jc
    result = jc.parse('ss', ss_command_output)

Schema:

Information from https://www.cyberciti.biz/files/ss.html used to define
field names

    [
      {
        "netid":                      string,
        "state":                      string,
        "recv_q":                     integer,
        "send_q":                     integer,
        "local_address":              string,
        "local_port":                 string,
        "local_port_num":             integer,
        "peer_address":               string,
        "peer_port":                  string,
        "peer_port_num":              integer,
        "interface":                  string,
        "link_layer"                  string,
        "channel":                    string,
        "path":                       string,
        "pid":                        integer,
        "opts": {
          "process_id": {
            "<process_id>": {
              "user":                 string,
              "file_descriptor":      string
            }
          },
          "timer": {
            "timer_name":             string,
            "expire_time":            string,
            "retrans":                string
          },
          "inode_number":             string,
          "cookie":                   string,
          "cgroup":                   string,
          "v6only":                   string,
        },
        "tcp_info": {                              # [0]
          "flags": [
                                      string       # [1]
          ],
          "cong_alg":                 string,
          "snd_wscale":               integer,
          "rcv_wscale":               integer,
          "rto":                      float,
          "backoff":                  integer,
          "rtt":                      float,
          "rttvar":                   float,
          "ato":                      float,
          "qack":                     integer,
          "mss":                      integer,
          "pmtu":                     integer,
          "rcvmss":                   integer,
          "advmss":                   integer,
          "cwnd":                     integer,
          "ssthresh":                 integer,
          "bytes_sent":               integer,
          "bytes_retrans":            integer,
          "bytes_acked":              integer,
          "bytes_received":           integer,
          "segs_out":                 integer,
          "segs_in":                  integer,
          "data_segs_out":            integer,
          "data_segs_in":             integer,
          "bbr_bw":                   integer,     # [2]
          "bbr_mrtt":                 float,
          "bbr_pacing_gain":          float,
          "bbr_cwnd_gain":            float,
          "dctcp_ce_state":           integer,
          "dctcp_alpha":              integer,
          "dctcp_ab_ecn":             integer,
          "dctcp_ab_tot":             integer,
          "send":                     integer,     # [2]
          "lastsnd":                  integer,
          "lastrcv":                  integer,
          "lastack":                  integer,
          "pacing_rate":              integer,     # [2]
          "pacing_rate_max":          integer,     # [2]
          "delivery_rate":            integer,     # [2]
          "delivered":                integer,
          "delivered_ce":             integer,
          "busy":                     integer,
          "rwnd_limited":             integer,
          "rwnd_limited_percent":     float,
          "sndbuf_limited":           integer,
          "sndbuf_limited_percent":   float,
          "unacked":                  integer,
          "retrans":                  integer,
          "retrans_total":            integer,
          "lost":                     integer,
          "sacked":                   integer,
          "dsack_dups":               integer,
          "fackets":                  integer,
          "reordering":               integer,
          "reord_seen":               integer,
          "rcv_rtt":                  float,
          "rcv_space":                integer,
          "rcv_ssthresh":             integer,
          "notsent":                  integer,
          "minrtt":                   float,
          "rcv_ooopack":              integer,
          "snd_wnd":                  integer,
          "rcv_wnd":                  integer,
          "rehash":                   integer
        },
        "skmem": {                                 # [3]
          "rmem_alloc":               integer,
          "rcv_buf":                  integer,
          "wmem_alloc":               integer,
          "snd_buf":                  integer,
          "fwd_alloc":                integer,
          "wmem_queued":              integer,
          "opt_mem":                  integer,
          "back_log":                 integer,
          "sock_drop":                integer
        }
      }
    ]

    [0] only exists for TCP sockets if -i is used, with the fields that ss
        prints. Times are in milliseconds.
    [1] words that ss prints without a value (e.g. ts, sack, app_limited)
    [2] in bits per second. ss rounds the value to three digits unless -n
        (--numeric) is used.
    [3] only exists if -m is used

    tcp_info and skmem are not available in one-line mode (-O).

Examples:

      $ sudo ss -a | jc --ss -p
      [
        {
          "netid": "nl",
          "state": "UNCONN",
          "recv_q": 0,
          "send_q": 0,
          "peer_address": "*",
          "channel": "rtnl:kernel"
        },
        {
          "netid": "nl",
          "state": "UNCONN",
          "recv_q": 0,
          "send_q": 0,
          "peer_address": "*",
          "pid": 893,
          "channel": "rtnl:systemd-resolve"
        },
        ...
        {
          "netid": "p_raw",
          "state": "UNCONN",
          "recv_q": 0,
          "send_q": 0,
          "peer_address": "*",
          "link_layer": "LLDP",
          "interface": "ens33"
        },
        {
          "netid": "u_dgr",
          "state": "UNCONN",
          "recv_q": 0,
          "send_q": 0,
          "local_port": "93066",
          "peer_address": "*",
          "peer_port": "0",
          "path": "/run/user/1000/systemd/notify"
        },
        {
          "netid": "u_seq",
          "state": "LISTEN",
          "recv_q": 0,
          "send_q": 128,
          "local_port": "20699",
          "peer_address": "*",
          "peer_port": "0",
          "path": "/run/udev/control"
        },
        ...
        {
          "netid": "icmp6",
          "state": "UNCONN",
          "recv_q": 0,
          "send_q": 0,
          "local_address": "*",
          "local_port": "ipv6-icmp",
          "peer_address": "*",
          "peer_port": "*",
          "interface": "ens33"
        },
        {
          "netid": "udp",
          "state": "UNCONN",
          "recv_q": 0,
          "send_q": 0,
          "local_address": "127.0.0.53",
          "local_port": "domain",
          "peer_address": "0.0.0.0",
          "peer_port": "*",
          "interface": "lo"
        },
        {
          "netid": "tcp",
          "state": "LISTEN",
          "recv_q": 0,
          "send_q": 128,
          "local_address": "127.0.0.53",
          "local_port": "domain",
          "peer_address": "0.0.0.0",
          "peer_port": "*",
          "interface": "lo"
        },
        {
          "netid": "tcp",
          "state": "LISTEN",
          "recv_q": 0,
          "send_q": 128,
          "local_address": "0.0.0.0",
          "local_port": "ssh",
          "peer_address": "0.0.0.0",
          "peer_port": "*"
        },
        {
          "netid": "tcp",
          "state": "LISTEN",
          "recv_q": 0,
          "send_q": 128,
          "local_address": "[::]",
          "local_port": "ssh",
          "peer_address": "[::]",
          "peer_port": "*"
        },
        {
          "netid": "v_str",
          "state": "ESTAB",
          "recv_q": 0,
          "send_q": 0,
          "local_address": "999900439",
          "local_port": "1023",
          "peer_address": "0",
          "peer_port": "976",
          "local_port_num": 1023,
          "peer_port_num": 976
        }
      ]

      $ sudo ss -a | jc --ss -p -r
      [
        {
          "netid": "nl",
          "state": "UNCONN",
          "recv_q": "0",
          "send_q": "0",
          "peer_address": "*",
          "channel": "rtnl:kernel"
        },
        {
          "netid": "nl",
          "state": "UNCONN",
          "recv_q": "0",
          "send_q": "0",
          "peer_address": "*",
          "pid": "893",
          "channel": "rtnl:systemd-resolve"
        },
        ...
        {
          "netid": "p_raw",
          "state": "UNCONN",
          "recv_q": "0",
          "send_q": "0",
          "peer_address": "*",
          "link_layer": "LLDP",
          "interface": "ens33"
        },
        {
          "netid": "u_dgr",
          "state": "UNCONN",
          "recv_q": "0",
          "send_q": "0",
          "local_port": "93066",
          "peer_address": "*",
          "peer_port": "0",
          "path": "/run/user/1000/systemd/notify"
        },
        {
          "netid": "u_seq",
          "state": "LISTEN",
          "recv_q": "0",
          "send_q": "128",
          "local_port": "20699",
          "peer_address": "*",
          "peer_port": "0",
          "path": "/run/udev/control"
        },
        ...
        {
          "netid": "icmp6",
          "state": "UNCONN",
          "recv_q": "0",
          "send_q": "0",
          "local_address": "*",
          "local_port": "ipv6-icmp",
          "peer_address": "*",
          "peer_port": "*",
          "interface": "ens33"
        },
        {
          "netid": "udp",
          "state": "UNCONN",
          "recv_q": "0",
          "send_q": "0",
          "local_address": "127.0.0.53",
          "local_port": "domain",
          "peer_address": "0.0.0.0",
          "peer_port": "*",
          "interface": "lo"
        },
        {
          "netid": "tcp",
          "state": "LISTEN",
          "recv_q": "0",
          "send_q": "128",
          "local_address": "127.0.0.53",
          "local_port": "domain",
          "peer_address": "0.0.0.0",
          "peer_port": "*",
          "interface": "lo"
        },
        {
          "netid": "tcp",
          "state": "LISTEN",
          "recv_q": "0",
          "send_q": "128",
          "local_address": "0.0.0.0",
          "local_port": "ssh",
          "peer_address": "0.0.0.0",
          "peer_port": "*"
        },
        {
          "netid": "tcp",
          "state": "LISTEN",
          "recv_q": "0",
          "send_q": "128",
          "local_address": "[::]",
          "local_port": "ssh",
          "peer_address": "[::]",
          "peer_port": "*"
        },
        {
          "netid": "v_str",
          "state": "ESTAB",
          "recv_q": "0",
          "send_q": "0",
          "local_address": "999900439",
          "local_port": "1023",
          "peer_address": "0",
          "peer_port": "976"
        }
      ]

<a id="jc.parsers.ss.parse"></a>

### parse

```python
def parse(data, raw=False, quiet=False)
```

Main text parsing function

Parameters:

    data:        (string)  text data to parse
    raw:         (boolean) unprocessed output if True
    quiet:       (boolean) suppress warning messages if True

Returns:

    List of Dictionaries. Raw or processed structured data.

### Parser Information
Compatibility:  linux

Source: [`jc/parsers/ss.py`](https://github.com/kellyjonbrazil/jc/blob/master/jc/parsers/ss.py)

Version 1.14 by Kelly Brazil (kellyjonbrazil@gmail.com)
