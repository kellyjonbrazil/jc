import os
import json
import unittest
import jc.parsers.netstat
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    #
    # input
    #

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/netstat-rn-4-6.out'), 'r', encoding='utf-8') as f:
        debian_12_netstat_rn_4_6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/netstat-rn-4-6.json'), 'r', encoding='utf-8') as f:
        debian_12_netstat_rn_4_6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/netstat-r6.out'), 'r', encoding='utf-8') as f:
        debian_12_netstat_r6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/debian-12/netstat-r6.json'), 'r', encoding='utf-8') as f:
        debian_12_netstat_r6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-protocol-names.out'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_protocol_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-protocol-names.json'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_protocol_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-peer-host-udp.out'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_peer_host_udp = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-peer-host-udp.json'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_peer_host_udp_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-dotted-service-name.out'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_dotted_service_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-dotted-service-name.json'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_dotted_service_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-icmp-b.out'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_icmp_b = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-icmp-b.json'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_icmp_b_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-anv.out'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_anv = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-anv.json'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_anv_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-icmp-v.out'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_icmp_v = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-icmp-v.json'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_icmp_v_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-udp-x.out'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_udp_x = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-udp-x.json'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_udp_x_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-icmp-T.out'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_icmp_T = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-icmp-T.json'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_icmp_T_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-route-host-names.out'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_route_host_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-route-host-names.json'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_route_host_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-ia-multicast-groups.out'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_ia_multicast_groups = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-ia-multicast-groups.json'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_ia_multicast_groups_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-service-port-names.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_service_port_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-service-port-names.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_service_port_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-proto-text-in-program-name.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_proto_text_in_program_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-proto-text-in-program-name.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_proto_text_in_program_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-title-text-in-program-name.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_title_text_in_program_name = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-title-text-in-program-name.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_title_text_in_program_name_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-route-host-names.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_route_host_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-route-host-names.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_route_host_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-interface-met.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_interface_met = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-interface-met.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_interface_met_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-interface-names.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_interface_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-interface-names.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_interface_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-raw-connected.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_raw_connected = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-raw-connected.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_raw_connected_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-raw-connected-e.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_raw_connected_e = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-raw-connected-e.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_raw_connected_e_json = json.loads(f.read())

    # netstat
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-l.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_l = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-l.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_l = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-p.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_p = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-p.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_p = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-sudo-lnp.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_sudo_lnp = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-sudo-lnp.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_sudo_lnp = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-sudo-lnp-space.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_sudo_lnp_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-sudo-aeep.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_sudo_aeep = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-sudo-aeep.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_sudo_aeep = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/fedora32/netstat.out'), 'r', encoding='utf-8') as f:
        fedora32_netstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat.out'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-An.out'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_An = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-Abn.out'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_Abn = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-Aa.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_Aa = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-an.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_an = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-AanP.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_AanP = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-AaT.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_AaT = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-Aax.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_Aax = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-aT.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_aT = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-an.out'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_an = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-anf-unix.out'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_anf_unix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-ib.out'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_ib = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-ibh.out'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_ibh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-ih.out'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_ih = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-old.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_old = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-no-state.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_no_state = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat.out'), 'r', encoding='utf-8') as f:
        windows_netstat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat-an.out'), 'r', encoding='utf-8') as f:
        windows_netstat_an = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat-aon.out'), 'r', encoding='utf-8') as f:
        windows_netstat_aon = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat-aonb.out'), 'r', encoding='utf-8') as f:
        windows_netstat_aonb = f.read()

    # netstat -r
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-r.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_r = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-rne.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_rne = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-rnee.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_rnee = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-r.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_r = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-rne.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_rne = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-rnee.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_rnee = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-r.out'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_r = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-rnl.out'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_rnl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-rnl.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_rnl = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-rn.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_rn = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-r.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_r = f.read()

    # netstat -i
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-i.out'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-i.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-i.out'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-i.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_i = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-ib.out'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_ib = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.2.1/netstat-ibn.out'), 'r', encoding='utf-8') as f:
        osx_27_2_1_netstat_ibn = f.read()

    #
    # output
    #

    # netstat
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-l.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_l_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-l.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_l_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-p.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_p_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-p.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_p_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-sudo-lnp.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_sudo_lnp_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-sudo-lnp.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_sudo_lnp_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-sudo-lnp-space.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_sudo_lnp_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-sudo-aeep.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_sudo_aeep_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-sudo-aeep.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_sudo_aeep_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/fedora32/netstat.json'), 'r', encoding='utf-8') as f:
        fedora32_netstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat.json'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-An.json'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_An_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-Abn.json'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_Abn_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-Aa.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_Aa_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-AanP.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_AanP_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-AaT.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_AaT_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-Aax.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_Aax_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-aT.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_aT_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-an.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_an_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-anf-unix.json'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_anf_unix_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-ibh.json'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_ibh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd15/netstat-ih.json'), 'r', encoding='utf-8') as f:
        freebsd15_netstat_ih_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-old.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_old_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-no-state.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_no_state_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat.json'), 'r', encoding='utf-8') as f:
        windows_netstat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat-an.json'), 'r', encoding='utf-8') as f:
        windows_netstat_an_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat-aon.json'), 'r', encoding='utf-8') as f:
        windows_netstat_aon_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/windows/windows-10/netstat-aonb.json'), 'r', encoding='utf-8') as f:
        windows_netstat_aonb_json = json.loads(f.read())

    # netsat -r
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-r.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_r_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-rne.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_rne_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-rnee.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_rnee_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-r.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_r_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-rne.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_rne_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-rnee.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_rnee_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-r.json'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_r_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-rnl.json'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_rnl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-rnl.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_rnl_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-rn.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_rn_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-r.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_r_json = json.loads(f.read())

    # netstat -i
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/netstat-i.json'), 'r', encoding='utf-8') as f:
        centos_7_7_netstat_i_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/netstat-i.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_netstat_i_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/netstat-i.json'), 'r', encoding='utf-8') as f:
        osx_14_6_netstat_i_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-i.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_i_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/freebsd12/netstat-ib.json'), 'r', encoding='utf-8') as f:
        freebsd12_netstat_ib_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-27.2.1/netstat-ibn.json'), 'r', encoding='utf-8') as f:
        osx_27_2_1_netstat_ibn_json = json.loads(f.read())


    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-program-name-state-words.out'), 'r', encoding='utf-8') as f:
        generic_netstat_state_words = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-program-name-state-words-e.out'), 'r', encoding='utf-8') as f:
        generic_netstat_state_words_e = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-program-name-state-words.json'), 'r', encoding='utf-8') as f:
        generic_netstat_state_words_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-program-name-state-words-e.json'), 'r', encoding='utf-8') as f:
        generic_netstat_state_words_e_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-program-name-space.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_program_name_space = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-program-name-space.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_program_name_space_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-wide-columns.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_wide_columns = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-wide-columns.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_wide_columns_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-program-name-context-timer.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_program_name_context_timer = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-program-name-context-timer.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_program_name_context_timer_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-brackets.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_brackets = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-brackets.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_brackets_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-path-whitespace.out'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_path_whitespace = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-linux-unix-path-whitespace.json'), 'r', encoding='utf-8') as f:
        generic_netstat_linux_unix_path_whitespace_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-unix-path-newlines.out'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_unix_path_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-freebsd-unix-path-newlines.json'), 'r', encoding='utf-8') as f:
        generic_netstat_freebsd_unix_path_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-unix-path-newlines.out'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_unix_path_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-osx-unix-path-newlines.json'), 'r', encoding='utf-8') as f:
        generic_netstat_osx_unix_path_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-service-name-protocol-prefix.out'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_service_name_protocol_prefix = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-service-name-protocol-prefix.json'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_service_name_protocol_prefix_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-cut-short-owner-line.out'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_cut_short_owner_line = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-cut-short-owner-line.json'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_cut_short_owner_line_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-cut-short-udp-before-pid.out'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_cut_short_udp_before_pid = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-cut-short-udp-before-pid.json'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_cut_short_udp_before_pid_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-cut-short-mid-address.out'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_cut_short_mid_address = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/netstat-windows-cut-short-mid-address.json'), 'r', encoding='utf-8') as f:
        generic_netstat_windows_cut_short_mid_address_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-an-icm6.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_an_icm6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-an-icm6.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_an_icm6_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-anv-icm6.out'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_anv_icm6 = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-26.7.3/netstat-anv-icm6.json'), 'r', encoding='utf-8') as f:
        osx_26_7_3_netstat_anv_icm6_json = json.loads(f.read())

    def test_netstat_nodata(self):
        """
        Test 'netstat' with no data
        """
        self.assertEqual(jc.parsers.netstat.parse('', quiet=True), [])

    def test_netstat_centos_7_7(self):
        """
        Test 'netstat' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat, quiet=True), self.centos_7_7_netstat_json)

    def test_netstat_ubuntu_18_4(self):
        """
        Test 'netstat' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat, quiet=True), self.ubuntu_18_4_netstat_json)

    def test_netstat_l_centos_7_7(self):
        """
        Test 'netstat -l' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_l, quiet=True), self.centos_7_7_netstat_l_json)

    def test_netstat_l_ubuntu_18_4(self):
        """
        Test 'netstat -l' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_l, quiet=True), self.ubuntu_18_4_netstat_l_json)

    def test_netstat_p_centos_7_7(self):
        """
        Test 'netstat -l' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_p, quiet=True), self.centos_7_7_netstat_p_json)

    def test_netstat_p_ubuntu_18_4(self):
        """
        Test 'netstat -l' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_p, quiet=True), self.ubuntu_18_4_netstat_p_json)

    def test_netstat_sudo_lnp_centos_7_7(self):
        """
        Test 'sudo netstat -lnp' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_sudo_lnp, quiet=True), self.centos_7_7_netstat_sudo_lnp_json)

    def test_netstat_sudo_lnp_ubuntu_18_4(self):
        """
        Test 'sudo netstat -lnp' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_sudo_lnp, quiet=True), self.ubuntu_18_4_netstat_sudo_lnp_json)

    def test_netstat_sudo_lnp_ubuntu_18_4(self):
        """
        Test 'sudo netstat -lnp' on Ubuntu 18.4 with a space in the process name(special case)
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_sudo_lnp_space, quiet=True), self.ubuntu_18_4_netstat_sudo_lnp_space_json)

    def test_netstat_sudo_aeep_centos_7_7(self):
        """
        Test 'sudo netstat -aeep' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_sudo_aeep, quiet=True), self.centos_7_7_netstat_sudo_aeep_json)

    def test_netstat_sudo_aeep_ubuntu_18_4(self):
        """
        Test 'sudo netstat -aeep' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_sudo_aeep, quiet=True), self.ubuntu_18_4_netstat_sudo_aeep_json)

    def test_netstat_fedora32(self):
        """
        Test 'netstat' on Fedora32
        """
        self.assertEqual(jc.parsers.netstat.parse(self.fedora32_netstat, quiet=True), self.fedora32_netstat_json)

    def test_netstat_osx_14_6(self):
        """
        Test 'netstat' on OSX 14.6
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_14_6_netstat, quiet=True), self.osx_14_6_netstat_json)

    def test_netstat_An_osx_14_6(self):
        """
        Test 'netstat -An' on OSX 14.6
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_14_6_netstat_An, quiet=True), self.osx_14_6_netstat_An_json)

    def test_netstat_Abn_osx_14_6(self):
        """
        Test 'netstat -Abn' on OSX 14.6
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_14_6_netstat_Abn, quiet=True), self.osx_14_6_netstat_Abn_json)

    def test_netstat_Aa_freebsd12(self):
        """
        Test 'netstat -Aa' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_Aa, quiet=True), self.freebsd12_netstat_Aa_json)

    def test_netstat_AanP_freebsd12(self):
        """
        Test 'netstat -AanP' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_AanP, quiet=True), self.freebsd12_netstat_AanP_json)

    def test_netstat_AaT_freebsd12(self):
        """
        Test 'netstat -AaT' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_AaT, quiet=True), self.freebsd12_netstat_AaT_json)

    def test_netstat_AaT_freebsd12_udp_fields(self):
        """
        Test 'netstat -AaT' on FreeBSD12 keeps the addresses and ports of udp rows, as 'netstat -aT' does
        """
        data_AaT = (
            'Active Internet connections (including servers)\n'
            'Tcpcb            Proto Rexmit OOORcv 0-win  Local Address      Foreign Address\n'
            'fffff80003df4b70 tcp4       0      0      0 *.ssh              *.*                \n'
            'fffff80003ae8000 udp4                       *.31337            *.*                \n'
        )
        data_aT = (
            'Active Internet connections (including servers)\n'
            'Proto Rexmit OOORcv 0-win  Local Address          Foreign Address\n'
            'tcp4       0      0      0 *.ssh                  *.*                    \n'
            'udp4                       *.31337                *.*                    \n'
        )
        result = jc.parsers.netstat.parse(data_AaT, quiet=True)
        self.assertEqual(result[1]['tcpcb'], 'fffff80003ae8000')
        self.assertEqual(result[1]['proto'], 'udp4')
        self.assertEqual(result[1]['rexmit'], None)
        self.assertEqual(result[1]['ooorcv'], None)
        self.assertEqual(result[1]['0_win'], None)
        self.assertEqual(result[1]['local_address'], '*')
        self.assertEqual(result[1]['local_port'], '31337')
        self.assertEqual(result[1]['local_port_num'], 31337)
        self.assertEqual(result[1]['foreign_address'], '*')
        self.assertEqual(result[1]['foreign_port'], '*')

        expected = jc.parsers.netstat.parse(data_aT, quiet=True)
        for record in result:
            del record['tcpcb']
        self.assertEqual(result, expected)

    def test_netstat_Aax_freebsd12(self):
        """
        Test 'netstat -Aax' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_Aax, quiet=True), self.freebsd12_netstat_Aax_json)

    def test_netstat_aT_freebsd12(self):
        """
        Test 'netstat -aT' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_aT, quiet=True), self.freebsd12_netstat_aT_json)

    def test_netstat_an_freebsd12(self):
        """
        Test 'netstat -an' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_an, quiet=True), self.freebsd12_netstat_an_json)

    def test_netstat_old_generic(self):
        """
        Test 'netstat' with older version of netstat on linux
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_old, quiet=True), self.generic_netstat_linux_old_json)

    def test_netstat_no_state_generic(self):
        """
        Test 'netstat' with no state in network output
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_no_state, quiet=True), self.generic_netstat_linux_no_state_json)

    def test_netstat_r_centos_7_7(self):
        """
        Test 'netstat -r' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_r, quiet=True), self.centos_7_7_netstat_r_json)

    def test_netstat_rne_centos_7_7(self):
        """
        Test 'netstat -rne' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_rne, quiet=True), self.centos_7_7_netstat_rne_json)

    def test_netstat_rnee_centos_7_7(self):
        """
        Test 'netstat -rnee' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_rnee, quiet=True), self.centos_7_7_netstat_rnee_json)

    def test_netstat_r_ubuntu_18_4(self):
        """
        Test 'netstat -r' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_r, quiet=True), self.ubuntu_18_4_netstat_r_json)

    def test_netstat_rne_ubuntu_18_4(self):
        """
        Test 'netstat -rne' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_rne, quiet=True), self.ubuntu_18_4_netstat_rne_json)

    def test_netstat_rnee_ubuntu_18_4(self):
        """
        Test 'netstat -rnee' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_rnee, quiet=True), self.ubuntu_18_4_netstat_rnee_json)

    def test_netstat_r_osx_14_6(self):
        """
        Test 'netstat -r' on OSX 14.6
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_14_6_netstat_r, quiet=True), self.osx_14_6_netstat_r_json)

    def test_netstat_rnl_osx_14_6(self):
        """
        Test 'netstat -rnl' on OSX 14.6
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_14_6_netstat_rnl, quiet=True), self.osx_14_6_netstat_rnl_json)

    def test_netstat_rnl_osx_26_7_3(self):
        """
        Test 'netstat -rnl' on macOS 26.7.3, which has an RT_IFA column
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_26_7_3_netstat_rnl, quiet=True), self.osx_26_7_3_netstat_rnl_json)

    def test_netstat_rn_osx_26_7_3(self):
        """
        Test 'netstat -rn' on macOS 26.7.3 with the 'g' (GLOBAL) route flag
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_26_7_3_netstat_rn, quiet=True), self.osx_26_7_3_netstat_rn_json)

    def test_netstat_r_freebsd12(self):
        """
        Test 'netstat -r' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_r, quiet=True), self.freebsd12_netstat_r_json)

    def test_netstat_i_centos_7_7(self):
        """
        Test 'netstat -i' on Centos 7.7
        """
        self.assertEqual(jc.parsers.netstat.parse(self.centos_7_7_netstat_i, quiet=True), self.centos_7_7_netstat_i_json)

    def test_netstat_i_ubuntu_18_4(self):
        """
        Test 'netstat -i' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.netstat.parse(self.ubuntu_18_4_netstat_i, quiet=True), self.ubuntu_18_4_netstat_i_json)

    def test_netstat_i_osx_14_6(self):
        """
        Test 'netstat -i' on OSX 14.6
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_14_6_netstat_i, quiet=True), self.osx_14_6_netstat_i_json)

    def test_netstat_i_freebsd12(self):
        """
        Test 'netstat -i' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_i, quiet=True), self.freebsd12_netstat_i_json)

    def test_netstat_ibn_osx_27_2_1(self):
        """
        Test 'netstat -ibn' on OSX 27.2.1. The interface table header has 11
        columns but <Link#> rows with no hardware address print only 10, so the
        empty Address column has to be filled in without shifting the counters.
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_27_2_1_netstat_ibn, quiet=True), self.osx_27_2_1_netstat_ibn_json)

    def test_netstat_ibn_osx_truncated_counter(self):
        """
        Test that a row which is one field short because a counter (not the
        Address) is empty keeps its address instead of having one inserted.
        """
        data = (
            'Name       Mtu   Network       Address            Ipkts Ierrs     Ibytes    Opkts Oerrs     Obytes  Coll\n'
            'en0        1500  <Link#11>   02:00:00:00:00:07 45957504     0 43554010692 35123912     0 16391416235\n'
        )
        expected = [{
            'iface': 'en0', 'mtu': 1500, 'network': '<Link#11>',
            'address': '02:00:00:00:00:07', 'ipkts': 45957504, 'ierrs': 0,
            'ibytes': 43554010692, 'opkts': 35123912, 'oerrs': 0,
            'obytes': 16391416235, 'kind': 'interface'
        }]
        self.assertEqual(jc.parsers.netstat.parse(data, quiet=True), expected)

    def test_netstat_ib_freebsd12(self):
        """
        Test 'netstat -ib' on FreeBSD12
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd12_netstat_ib, quiet=True), self.freebsd12_netstat_ib_json)

    def test_netstat_windows(self):
        """
        Test 'netstat' on Windows
        """
        self.assertEqual(jc.parsers.netstat.parse(self.windows_netstat, quiet=True), self.windows_netstat_json)

    def test_netstat_an_windows(self):
        """
        Test 'netstat -an' on Windows
        """
        self.assertEqual(jc.parsers.netstat.parse(self.windows_netstat_an, quiet=True), self.windows_netstat_an_json)

    def test_netstat_aon_windows(self):
        """
        Test 'netstat -aon' on Windows
        """
        self.assertEqual(jc.parsers.netstat.parse(self.windows_netstat_aon, quiet=True), self.windows_netstat_aon_json)

    def test_netstat_aonb_windows(self):
        """
        Test 'netstat -aonb' on Windows
        """
        self.assertEqual(jc.parsers.netstat.parse(self.windows_netstat_aonb, quiet=True), self.windows_netstat_aonb_json)


    def test_netstat_line_separator(self):
        """
        Test 'netstat' with a line-break character other than LF inside a field
        """
        data = 'Active UNIX domain sockets (only servers)\nProto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\nunix  2      [ ACC ]     STREAM     LISTENING     55555    31337/prog           @x\x1eunix  2      [ ACC ]     STREAM     LISTENING     99999    1/init               /run/other.sock\n'
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['inode'], 55555)
        self.assertEqual(result[0]['pid'], 31337)
        self.assertEqual(result[0]['path'], '@x\x1eunix  2      [ ACC ]     STREAM     LISTENING     99999    1/init               /run/other.sock')


    def test_netstat_other_whitespace_in_program_name(self):
        """
        Test 'netstat' UNIX sockets with tab and non-ASCII whitespace in the program name
        """
        header = 'Active UNIX domain sockets (servers and established)\nProto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\n'
        for name in ('ab\t/dev/log', 'a\t/dev/log', 'ab\xa0/dev/log', 'ab\x1f/dev/log', 'ab\u3000/dev/log'):
            data = header + 'unix  2      [ ]         DGRAM                    34693    1898/' + name + '     /run/user/1000/systemd/notify\n'
            result = jc.parsers.netstat.parse(data, quiet=True)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]['program_name'], name)
            self.assertEqual(result[0]['path'], '/run/user/1000/systemd/notify')

        data = header + 'unix  3      [ ]         STREAM     CONNECTED     34694    1899/ab\t/dev/log     /run/user/1000/bus\n'
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['program_name'], 'ab\t/dev/log')
        self.assertEqual(result[0]['state'], 'CONNECTED')
        self.assertEqual(result[0]['path'], '/run/user/1000/bus')

    def test_netstat_program_name_state_words(self):
        """
        Test 'netstat -lnp' with state words in the PID/Program name column
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_state_words, quiet=True), self.generic_netstat_state_words_json)

    def test_netstat_program_name_state_words_e(self):
        """
        Test 'netstat -lnpe' with state words in the PID/Program name column
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_state_words_e, quiet=True), self.generic_netstat_state_words_e_json)

    def test_netstat_freebsd_protocol_names(self):
        """
        Test 'netstat' with tcp46, sctp46 and divert protocol names
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_freebsd_protocol_names, quiet=True), self.generic_netstat_freebsd_protocol_names_json)

    def test_netstat_osx_peer_host_udp(self):
        """
        Test 'netstat -A' with a peer host name that contains 'udp' on a tcp4 row
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_osx_peer_host_udp, quiet=True), self.generic_netstat_osx_peer_host_udp_json)

    def test_netstat_osx_icmp_b(self):
        """
        Test 'netstat -Ab' on OSX with an icm4 row, which has no state
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_osx_icmp_b, quiet=True), self.generic_netstat_osx_icmp_b_json)

    def test_netstat_osx_icmp_v(self):
        """
        Test 'netstat -v' on OSX with an icm4 row, which has no state
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_osx_icmp_v, quiet=True), self.generic_netstat_osx_icmp_v_json)

    def test_netstat_freebsd_udp_x(self):
        """
        Test 'netstat -x' on FreeBSD with a udp4 row: there is no state column
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_freebsd_udp_x, quiet=True), self.generic_netstat_freebsd_udp_x_json)

    def test_netstat_freebsd_icmp_T(self):
        """
        Test 'netstat -T' on FreeBSD with an icm4 row, which has no counters
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_freebsd_icmp_T, quiet=True), self.generic_netstat_freebsd_icmp_T_json)

    def test_netstat_freebsd_route_host_names(self):
        """
        Test 'netstat -r' with route rows for hosts named 'Name' and 'Destination'
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_freebsd_route_host_names, quiet=True), self.generic_netstat_freebsd_route_host_names_json)

    def test_netstat_service_port_names(self):
        """
        Test 'netstat' with service names that contain digits as ports
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_service_port_names, quiet=True), self.generic_netstat_linux_service_port_names_json)



    def test_netstat_linux_proto_text_in_program_name(self):
        """
        Test Linux 'netstat' where a line starting with Proto is not a
        full header line: it is skipped and the header in use is kept
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_proto_text_in_program_name, quiet=True), self.generic_netstat_linux_proto_text_in_program_name_json)

    def test_netstat_linux_title_text_in_program_name(self):
        """
        Test Linux 'netstat -lnp' where a line starting with section title
        text has no header line after it: it is skipped and the rows after
        it are kept
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_title_text_in_program_name, quiet=True), self.generic_netstat_linux_title_text_in_program_name_json)

    def test_netstat_linux_title_text_in_program_name_fields(self):
        """
        Test Linux 'netstat -tulpn' keeps the rows after section title text
        that follows a newline in a program name
        """
        data = (
            'Active Internet connections (only servers)\n'
            'Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name    \n'
            'tcp        0      0 127.0.0.1:42351         0.0.0.0:*               LISTEN      1112/x\n'
            'Active UNIX  \n'
            'tcp        0      0 0.0.0.0:22              0.0.0.0:*               LISTEN      1127/sshd           \n'
            'udp        0      0 127.0.0.53:53           0.0.0.0:*                           885/systemd-resolve \n'
            'udp        0      0 0.0.0.0:68              0.0.0.0:*                           9/\n'
            'Active Internet  \n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual([(r['kind'], r['local_port_num'], r['pid']) for r in result],
                         [('network', 42351, 1112), ('network', 22, 1127), ('network', 53, 885), ('network', 68, 9)])

    def test_netstat_linux_title_line_from_program_name_and_path(self):
        """
        Test Linux 'netstat -xp' (older format, no blank between the program
        name column and the path) where the end of a program name and the path
        make up a whole section title line: the rows after it are kept
        """
        data = (
            'Active UNIX domain sockets (servers and established)\n'
            'Proto RefCnt Flags       Type       State         I-Node PID/Program name    Path\n'
            'unix  2      [ ACC ]     STREAM     LISTENING      18438 1/systemd           /run/lvm/lvmpolld.socket\n'
            'unix  2      [ ]         DGRAM                     23569 871/xxx\n'
            'Active UNIX domain sockets (only servers)\n'
            'unix  2      [ ACC ]     STREAM     LISTENING      23584 872/gssproxy        /run/gssproxy.sock\n'
            'unix  2      [ ACC ]     STREAM     LISTENING      18511 1/systemd           /run/rpcbind.sock\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual([(r['kind'], r['inode'], r.get('path')) for r in result],
                         [('socket', 18438, '/run/lvm/lvmpolld.socket'), ('socket', 23569, None),
                          ('socket', 23584, '/run/gssproxy.sock'), ('socket', 18511, '/run/rpcbind.sock')])

    def test_netstat_linux_route_host_names(self):
        """
        Test Linux 'netstat -r' with route rows for hosts named 'Proto.vpn.test' and 'Destination'
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_route_host_names, quiet=True), self.generic_netstat_linux_route_host_names_json)

    def test_netstat_linux_route_ipv6(self):
        """
        Test Linux 'netstat -r6' (the IPv6 routing table)
        """
        self.assertEqual(jc.parsers.netstat.parse(self.debian_12_netstat_r6, quiet=True), self.debian_12_netstat_r6_json)

    def test_netstat_linux_route_ipv4_and_ipv6(self):
        """
        Test Linux 'netstat -rn -4 -6' (both routing tables)
        """
        self.assertEqual(jc.parsers.netstat.parse(self.debian_12_netstat_rn_4_6, quiet=True), self.debian_12_netstat_rn_4_6_json)

    def test_netstat_linux_interface_met(self):
        """
        Test Linux 'netstat -i' from net-tools 1.60, which has a Met column after MTU
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_interface_met, quiet=True), self.generic_netstat_linux_interface_met_json)

    def test_netstat_linux_interface_names(self):
        """
        Test Linux 'netstat -i' with interfaces named 'Iface' and 'Proto0'
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_interface_names, quiet=True), self.generic_netstat_linux_interface_names_json)

    def test_netstat_linux_header_of_other_section(self):
        """
        Test Linux 'netstat' where a full header line of another section
        follows a row: it is skipped and the header in use is kept
        """
        data = (
            'Active Internet connections (servers and established)\n'
            'Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name\n'
            'tcp        0      0 127.0.0.1:631           0.0.0.0:*               LISTEN      1234/cupsd\n'
            'Proto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\n'
            'tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      3456/httpd\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[1]['local_address'], '0.0.0.0')
        self.assertEqual(result[1]['local_port'], '80')
        self.assertEqual(result[1]['state'], 'LISTEN')
        self.assertEqual(result[1]['program_name'], 'httpd')

    def test_netstat_linux_unix_program_name_space(self):
        """
        Test Linux 'netstat -xp' with a space near the end of the program name column
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_unix_program_name_space, quiet=True), self.generic_netstat_linux_unix_program_name_space_json)

    def test_netstat_linux_unix_program_name_space_fields(self):
        """
        Test Linux 'netstat -xp' program name and path with a space in the last columns of the name
        """
        data = (
            'Active UNIX domain sockets (servers and established)\n'
            'Proto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\n'
            'unix  2      [ ]         DGRAM                    34693    1899/aaaaaaaaaaa xx  /run/user/1000/systemd/notify\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['program_name'], 'aaaaaaaaaaa xx')
        self.assertEqual(result[0]['pid'], 1899)
        self.assertEqual(result[0]['path'], '/run/user/1000/systemd/notify')

    def test_netstat_linux_unix_wide_columns(self):
        """
        Test Linux 'netstat -xp' with a refcnt or inode wider than its column and with multibyte program names
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_unix_wide_columns, quiet=True), self.generic_netstat_linux_unix_wide_columns_json)

    def test_netstat_linux_unix_wide_columns_fields(self):
        """
        Test Linux 'netstat -xp' rows that a wide refcnt or inode moves to the right of the header
        """
        data = (
            'Active UNIX domain sockets (only servers)\n'
            'Proto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     99999999 31337/example        1/systemd\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     100000000 31337/example        1/systemd\n'
            'unix  1000000 [ ACC ]     STREAM     LISTENING     34696    31337/example        1/systemd\n'
            'unix  1000000 [ ]         DGRAM                    4294967295 31337/example        1/systemd\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual([row['refcnt'] for row in result], [2, 2, 1000000, 1000000])
        self.assertEqual([row['state'] for row in result], ['LISTENING', 'LISTENING', 'LISTENING', None])
        self.assertEqual([row['inode'] for row in result], [99999999, 100000000, 34696, 4294967295])
        for row in result:
            self.assertEqual(row['pid'], 31337)
            self.assertEqual(row['program_name'], 'example')
            self.assertEqual(row['path'], '1/systemd')

    def test_netstat_linux_program_name_context_timer(self):
        """
        Test Linux 'netstat -pZo', '-pZ', '-xpZ' and '-po' with blanks in the program name
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_program_name_context_timer, quiet=True), self.generic_netstat_linux_program_name_context_timer_json)

    def test_netstat_linux_program_name_context_timer_fields(self):
        """
        Test Linux 'netstat -pZo' and '-xpZ' keep a blank in the program name out of the Security Context and Timer columns
        """
        data = (
            'Active Internet connections (only servers)\n'
            'Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name     Security Context                                   Timer\n'
            'tcp        0      0 0.0.0.0:4444            0.0.0.0:*               LISTEN      912/x u:r:init_t:s0  user_u:user_r:user_t:s0                            off (0.00/0/0)\n'
            'udp        0      0 0.0.0.0:5353            0.0.0.0:*                           442/avahi-daemon: r  system_u:system_r:avahi_t:s0                       off (0.00/0/0)\n'
            'Active UNIX domain sockets (only servers)\n'
            'Proto RefCnt Flags       Type       State         I-Node   PID/Program name     Security Context                                   Path\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     34697    912/x u:r:init_t:s0  user_u:user_r:user_t:s0                            /run/x.sock\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     34699    -                    -                                                  /run/dbus/system_bus_socket\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     34701    912/\u65e5\u672c           user_u:user_r:user_t:s0                            /run/n.sock\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['pid'], 912)
        self.assertEqual(result[0]['program_name'], 'x u:r:init_t:s0')
        self.assertEqual(result[0]['security_context'], 'user_u:user_r:user_t:s0')
        self.assertEqual(result[0]['timer'], 'off (0.00/0/0)')
        self.assertEqual(result[1]['state'], None)
        self.assertEqual(result[1]['program_name'], 'avahi-daemon: r')
        self.assertEqual(result[1]['security_context'], 'system_u:system_r:avahi_t:s0')
        self.assertEqual(result[1]['timer'], 'off (0.00/0/0)')
        self.assertEqual(result[2]['program_name'], 'x u:r:init_t:s0')
        self.assertEqual(result[2]['security_context'], 'user_u:user_r:user_t:s0')
        self.assertEqual(result[2]['path'], '/run/x.sock')
        self.assertEqual(result[3]['program_name'], None)
        self.assertEqual(result[3]['security_context'], '-')
        self.assertEqual(result[3]['path'], '/run/dbus/system_bus_socket')
        self.assertEqual(result[4]['pid'], 912)
        self.assertEqual(result[4]['program_name'], '\u65e5\u672c')
        self.assertEqual(result[4]['security_context'], 'user_u:user_r:user_t:s0')
        self.assertEqual(result[4]['path'], '/run/n.sock')

    def test_netstat_linux_program_name_context_timer_short_row(self):
        """
        Test Linux 'netstat -pZo' row that ends before the Timer column: nothing is taken from the program name
        """
        data = (
            'Active Internet connections (only servers)\n'
            'Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name     Security Context                                   Timer\n'
            'tcp        0      0 0.0.0.0:4444            0.0.0.0:*               LISTEN      912/x u:r:init_t:s0\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['pid'], 912)
        self.assertEqual(result[0]['program_name'], 'x u:r:init_t:s0')
        self.assertNotIn('security_context', result[0])
        self.assertNotIn('timer', result[0])

    def test_netstat_linux_unix_brackets(self):
        """
        Test Linux 'netstat -xp' with brackets in program names and paths
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_unix_brackets, quiet=True), self.generic_netstat_linux_unix_brackets_json)

    def test_netstat_linux_unix_brackets_fields(self):
        """
        Test Linux 'netstat -xp' keeps brackets outside the Flags column
        """
        data = (
            'Active UNIX domain sockets (servers and established)\n'
            'Proto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\n'
            'unix  2      [ ]         DGRAM                    40001    1898/systemd         /run/[a]/b\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     40003    31337/systemd        [/var/run/docker.sock\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['flags'], None)
        self.assertEqual(result[0]['path'], '/run/[a]/b')
        self.assertEqual(result[1]['flags'], 'ACC')
        self.assertEqual(result[1]['path'], '[/var/run/docker.sock')

    def test_netstat_linux_unix_path_whitespace(self):
        """
        Test Linux 'netstat -xp' with whitespace characters in paths on rows with and without a state
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_unix_path_whitespace, quiet=True), self.generic_netstat_linux_unix_path_whitespace_json)

    def test_netstat_linux_unix_path_whitespace_fields(self):
        """
        Test Linux 'netstat -xp' path with a 0x1f character is the same with and without a state
        """
        data = (
            'Active UNIX domain sockets (servers and established)\n'
            'Proto RefCnt Flags       Type       State         I-Node   PID/Program name     Path\n'
            'unix  2      [ ACC ]     STREAM     LISTENING     34696    1898/systemd         /run/bus\x1f/hidden\n'
            'unix  2      [ ]         DGRAM                    34693    1898/systemd         /run/bus\x1f/hidden\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['path'], '/run/bus\x1f/hidden')
        self.assertEqual(result[1]['path'], '/run/bus\x1f/hidden')
        self.assertEqual(result[1]['state'], None)
        self.assertEqual(result[1]['inode'], 34693)

    def test_netstat_windows_service_name_protocol_prefix(self):
        """
        Test Windows 'netstat -b' with service names that start with a protocol name
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_windows_service_name_protocol_prefix, quiet=True), self.generic_netstat_windows_service_name_protocol_prefix_json)

    def test_netstat_windows_cut_short_owner_line(self):
        """
        Test Windows 'netstat -b' output cut short on an owner line before any
        connection line was seen does not raise IndexError
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_windows_cut_short_owner_line, quiet=True), self.generic_netstat_windows_cut_short_owner_line_json)

    def test_netstat_windows_cut_short_udp_before_pid(self):
        """
        Test Windows 'netstat' output cut short at the end of a UDP row before
        the PID column does not raise KeyError
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_windows_cut_short_udp_before_pid, quiet=True), self.generic_netstat_windows_cut_short_udp_before_pid_json)

    def test_netstat_windows_cut_short_mid_address(self):
        """
        Test Windows 'netstat' output cut short in the middle of an address
        before its port does not raise ValueError
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_windows_cut_short_mid_address, quiet=True), self.generic_netstat_windows_cut_short_mid_address_json)

    def test_netstat_windows_service_name_protocol_prefix_fields(self):
        """
        Test Windows 'netstat -b' keeps one record per socket for a service named TCPSvc
        """
        data = (
            'Active Connections\n\n'
            '  Proto  Local Address          Foreign Address        State           PID\n'
            '  TCP    0.0.0.0:4325           0.0.0.0:0              LISTENING       5876\n'
            '  TCPSvc\n'
            ' [svchost.exe]\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['proto'], 'TCP')
        self.assertEqual(result[0]['program_name'], '[svchost.exe]')

    def test_netstat_linux_raw_connected(self):
        """
        Test Linux 'netstat -anp' with raw sockets before and after connect()
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_raw_connected, quiet=True), self.generic_netstat_linux_raw_connected_json)

    def test_netstat_linux_raw_connected_e(self):
        """
        Test Linux 'netstat -aneep' with raw sockets before and after connect()
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_linux_raw_connected_e, quiet=True), self.generic_netstat_linux_raw_connected_e_json)

    def test_netstat_linux_raw_connected_fields(self):
        """
        Test Linux 'netstat' keeps the state, user, inode and pid of a connected raw socket
        """
        result = jc.parsers.netstat.parse(self.generic_netstat_linux_raw_connected_e, quiet=True)
        self.assertEqual([r['state'] for r in result], ['LISTEN', None, None, '7', '1', '7', '1'])
        self.assertEqual([r['user'] for r in result], ['0', '0', '1', '1000', '1000', '0', '1000'])
        self.assertEqual([r['inode'] for r in result], [20817, 20818, 20823, 20819, 20820, 20821, 20822])
        self.assertEqual([r['pid'] for r in result], [600, 700, 701, 4242, 4242, 865, 4243])

        result = jc.parsers.netstat.parse(self.generic_netstat_linux_raw_connected, quiet=True)
        self.assertEqual([r['state'] for r in result], ['LISTEN', None, None, '7', '1', '7', '1'])
        self.assertEqual([r['pid'] for r in result], [600, 700, 701, 4242, 4242, 865, 4243])

    def test_netstat_osx_dotted_service_name(self):
        """
        Test OSX 'netstat -a' with the service name z39.50 (port 210), which contains a dot
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_osx_dotted_service_name, quiet=True), self.generic_netstat_osx_dotted_service_name_json)

    def test_netstat_freebsd_dotted_service_name_fields(self):
        """
        Test FreeBSD 'netstat' keeps the address and the service name z39.50 whole and still splits a port number 50
        """
        data = (
            'Active Internet connections (including servers)\n'
            'Proto Recv-Q Send-Q Local Address          Foreign Address        (state)\n'
            'tcp4       0      0 10.0.0.5.ssh           203.0.113.9.z39.50     ESTABLISHED\n'
            'tcp4       0      0 *.z39.50               *.*                    LISTEN\n'
            'tcp6       0      0 fe80::1%lo0.z39.50     *.*                    LISTEN\n'
            'tcp4       0      0 10.0.0.5.ssh           host.example.com.z39.5 ESTABLISHED\n'
            'tcp4       0      0 10.0.0.5.50            203.0.113.9.https      ESTABLISHED\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(result[0]['local_address'], '10.0.0.5')
        self.assertEqual(result[0]['local_port'], 'ssh')
        self.assertEqual(result[0]['foreign_address'], '203.0.113.9')
        self.assertEqual(result[0]['foreign_port'], 'z39.50')
        self.assertNotIn('foreign_port_num', result[0])
        self.assertEqual(result[1]['local_address'], '*')
        self.assertEqual(result[1]['local_port'], 'z39.50')
        self.assertNotIn('local_port_num', result[1])
        self.assertEqual(result[1]['foreign_address'], '*')
        self.assertEqual(result[1]['foreign_port'], '*')
        self.assertEqual(result[2]['local_address'], 'fe80::1%lo0')
        self.assertEqual(result[2]['local_port'], 'z39.50')
        self.assertEqual(result[3]['foreign_address'], 'host.example.com')
        self.assertEqual(result[3]['foreign_port'], 'z39.5')
        self.assertNotIn('foreign_port_num', result[3])
        self.assertEqual(result[4]['local_address'], '10.0.0.5')
        self.assertEqual(result[4]['local_port'], '50')
        self.assertEqual(result[4]['local_port_num'], 50)
        self.assertEqual(result[4]['foreign_address'], '203.0.113.9')
        self.assertEqual(result[4]['foreign_port'], 'https')

    def test_netstat_ia_freebsd_multicast_groups(self):
        """
        Test FreeBSD 'netstat -ia': the indented multicast group lines are not interface records
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_freebsd_ia_multicast_groups, quiet=True), self.generic_netstat_freebsd_ia_multicast_groups_json)

    def test_netstat_ia_freebsd_multicast_groups_fields(self):
        """
        Test FreeBSD 'netstat -ia' gives the same records as 'netstat -i' on the same host
        """
        result = jc.parsers.netstat.parse(self.generic_netstat_freebsd_ia_multicast_groups, quiet=True)
        self.assertEqual([entry['iface'] for entry in result], ['em0', 'em0', 'em0', 'lo0', 'lo0', 'lo0', 'lo0'])
        self.assertEqual(result, jc.parsers.netstat.parse(self.freebsd12_netstat_i, quiet=True))

    def test_netstat_ia_osx_multicast_groups(self):
        """
        Test OSX 'netstat -ia': the indented multicast group lines are not interface records
        """
        data = (
            'Name  Mtu   Network       Address            Ipkts Ierrs    Opkts Oerrs  Coll\n'
            'lo0   16384 <Link#1>                       1580150     0  1580150     0     0\n'
            'lo0   16384 127           localhost        1580150     -  1580150     -     -\n'
            '                        224.0.0.251\n'
            '                        224.0.0.1\n'
            'en0   1500  <Link#10>   a4:83:e7:2d:62:8f 23300545     0 26448755   464     0\n'
            '                        1:0:5e:0:0:fb\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual([entry['iface'] for entry in result], ['lo0', 'lo0', 'en0'])
        self.assertEqual(result[2]['address'], 'a4:83:e7:2d:62:8f')


    def test_netstat_freebsd_unix_path_newlines(self):
        """
        Test FreeBSD 'netstat -an' with UNIX domain socket paths that contain newlines and section titles
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_freebsd_unix_path_newlines, quiet=True), self.generic_netstat_freebsd_unix_path_newlines_json)

    def test_netstat_osx_unix_path_newlines(self):
        """
        Test OSX 'netstat' with UNIX domain socket paths that contain newlines and section titles
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_osx_unix_path_newlines, quiet=True), self.generic_netstat_osx_unix_path_newlines_json)

    def test_netstat_freebsd_unix_path_newlines_fields(self):
        """
        Test FreeBSD 'netstat -an' keeps every line of a UNIX domain socket path in the record of its socket
        """
        for path in (
            'x\nActive Internet\nProto Local Address State\ntcp4 *.3389 LISTEN\nActive Multipath Internet connections',
            'x\nActive Internet connections\nProto Local Address State\ntcp4 *.3389 LISTEN',
            'x\nActive kernel event sockets\nActive Internet connections\nProto Local Address State\ntcp4 *.3389 LISTEN',
            'x\nRouting tables\nDestination Gateway Flags Netif\ndefault 10.0.0.1 UGS em0',
            'x\nName Mtu Network Address Ipkts\nem9 1500 <Link#9> 00:00:00:00:00:00 1',
            'x\nRegistered kernel control modules\nid name\n1 x',
            'x\nActive UNIX domain sockets\nAddress Type',
            'x\n0 stream 0 0 0 0 0 0 /var/run/log',
            'x\nfffff80003ab6100 stream      0      0                0 fffff80003ab6200                0 0 /var/run/log',
        ):
            # the socket with the path is a row inside the table and then its last row
            for replaced in ('/var/run/devd.pipe', '/var/run/devd.seqpacket.pipe'):
                data = self.freebsd12_netstat_an.replace(replaced, path)
                expected = [dict(x, addr=path) if x.get('addr') == replaced else x for x in self.freebsd12_netstat_an_json]
                self.assertEqual(jc.parsers.netstat.parse(data, quiet=True), expected)

    def test_netstat_osx_unix_path_newlines_fields(self):
        """
        Test OSX 'netstat' reads the sections after a UNIX domain socket path that contains their titles
        """
        path = 'x\nActive kernel event sockets\nProto Local Address\nkevt *.3389\nRegistered kernel control modules'
        data = self.osx_14_6_netstat.replace('/var/run/mDNSResponder', path, 1)
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual([x for x in result if 'addr' not in x], [x for x in self.osx_14_6_netstat_json if 'addr' not in x])
        self.assertEqual(len(result), len(self.osx_14_6_netstat_json))
        self.assertEqual([x['addr'] for x in result if x.get('addr', '').startswith('x')], [path])

    def test_netstat_osx_anv(self):
        """
        Test 'netstat -anv' on macOS 26: process names with spaces, the socket state column and routing sockets
        """
        self.assertEqual(jc.parsers.netstat.parse(self.generic_netstat_osx_anv, quiet=True), self.generic_netstat_osx_anv_json)

    def test_netstat_osx_process_names(self):
        """
        Test 'netstat -anv' and 'netstat -Aanv' on macOS with process names that start with a number and a space
        """
        header = 'Proto Recv-Q Send-Q  Local Address          Foreign Address        (state)          rxbytes      txbytes  rhiwat  shiwat          process:pid    state  options           gencnt    flags   flags1 usecnt rtncnt fltrs\n'
        rows = (
            'tcp4       0      0  192.0.2.10.53003       198.51.100.20.443      ESTABLISHED        10754         2967  131072  132480    7 Days to Die:12345  00102 00000108 0000000000001002 00000081 04000900      2      0 000000\n',
            'udp4       0      0  *.5353                 *.*                                           0          456  786896    9216    7 Days to Die:12345  00100 00000204 0000000000001005 00000000 00000800      1      0 000000\n'
        )
        expected = [
            ('tcp4', 'ESTABLISHED', 10754, '132480', '7 Days to Die:12345', '00102', '00000108', '000000'),
            ('udp4', None, 0, '9216', '7 Days to Die:12345', '00100', '00000204', '000000')
        ]
        keys = ('proto', 'state', 'rxbytes', 'shiwat', 'process:pid', 'so_state', 'options', 'fltrs')
        title = 'Active Internet connections (including servers)\n'
        cases = {
            '-anv': title + header + ''.join(rows),
            '-Aanv': title + 'Socket           Flowhash ' + header + ''.join('1a2b3c4d5e6f7081 cedd0cbf ' + row for row in rows)
        }
        for option, data in cases.items():
            with self.subTest(option=option):
                result = jc.parsers.netstat.parse(data, quiet=True)
                self.assertEqual([tuple(x[key] for key in keys) for x in result], expected)

    def test_netstat_osx_no_process_name(self):
        """
        Test 'netstat -anv' on macOS with an empty process name and a UNIX socket path that looks like the columns
        """
        data = (
            'Active LOCAL (UNIX) domain sockets\n'
            'Address          Type   Recv-Q Send-Q            Inode             Conn             Refs          Nextref      rxbytes      txbytes  rhiwat  shiwat          process:pid    state  options           gencnt    flags   flags1 usecnt rtncnt fltrs Addr\n'
            '1a2b3c4d5e6f7083 stream      0      0 1a2b3c4d5e6f7084                0                0                0            0            0    8192    8192                 :1003   00182 00000000 0000000000001007 00048001 01000000      1      0 000000 /tmp/x e:9 00182 00000000 0000000000001007 y\n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['process:pid'], ':1003')
        self.assertEqual(result[0]['gencnt'], '0000000000001007')
        self.assertEqual(result[0]['addr'], '/tmp/x e:9 00182 00000000 0000000000001007 y')

    def test_netstat_osx_routing_sockets(self):
        """
        Test 'netstat -an' on macOS 26, where the routing sockets follow the kernel control sockets
        """
        data = (
            'Active kernel control sockets\n'
            'Proto Recv-Q Send-Q   unit     id name\n'
            'kctl       0      0      1      2 com.apple.flow-divert\n'
            'Active pfkey sockets\n'
            'Proto  Recv-Q Send-Q Local Address      Foreign Address    \n'
            'Active routing sockets\n'
            'Proto  Recv-Q Send-Q Local Address      Foreign Address    \n'
            'unspec    166      0                                       \n'
        )
        expected = [
            {"proto":"kctl","recv_q":0,"send_q":0,"unit":1,"id":"2","name":"com.apple.flow-divert","kind":"Active kernel control socket"},
            {"proto":"unspec","recv_q":166,"send_q":0,"local_address":None,"foreign_address":None,"kind":"Active routing socket"}
        ]
        self.assertEqual(jc.parsers.netstat.parse(data, quiet=True), expected)

    def test_netstat_an_osx_26_7_3_icm6(self):
        """
        Test 'netstat -an' and 'netstat -anv' on macOS 26.7.3, where the icm6 row of the Internet connections follows the Multipath header
        """
        self.assertEqual(jc.parsers.netstat.parse(self.osx_26_7_3_netstat_an_icm6, quiet=True), self.osx_26_7_3_netstat_an_icm6_json)
        self.assertEqual(jc.parsers.netstat.parse(self.osx_26_7_3_netstat_anv_icm6, quiet=True), self.osx_26_7_3_netstat_anv_icm6_json)

        for fixture in (self.osx_26_7_3_netstat_an_icm6, self.osx_26_7_3_netstat_anv_icm6):
            result = jc.parsers.netstat.parse(fixture, quiet=True)
            self.assertEqual([x.get('proto') for x in result], ['tcp4', 'tcp6', 'udp46', 'icm6', None])
            self.assertEqual(result[3]['kind'], 'network')
            self.assertEqual(result[3]['local_address'], '*')
            self.assertEqual(result[3]['network_protocol'], 'ipv6')
            self.assertEqual(result[4]['addr'], '/var/run/mDNSResponder')

        self.assertEqual(jc.parsers.netstat.parse(self.osx_26_7_3_netstat_anv_icm6, quiet=True)[3]['process:pid'], 'configd:544')

    def test_netstat_osx_icm6_same_as_before_multipath_title(self):
        """
        Test that the icm6 row after the Multipath header gives the same record as before it ('netstat -anf inet6')
        """
        lines = self.osx_26_7_3_netstat_an_icm6.splitlines()
        row = lines.index('icm6       0      0  *.*                    *.*                               ')
        before = lines[:row - 2] + [lines[row]] + lines[row - 2:row] + lines[row + 1:]
        self.assertEqual(
            jc.parsers.netstat.parse('\n'.join(before), quiet=True),
            self.osx_26_7_3_netstat_an_icm6_json
        )

    def test_netstat_osx_multipath_rows(self):
        """
        Test that the rows of the Multipath connections on macOS are still skipped (layout from mptcp.c of netstat)
        """
        data = (
            'Active Internet connections (including servers)\n'
            'Proto Recv-Q Send-Q  Local Address          Foreign Address        (state)    \n'
            'tcp4       0      0  192.0.2.10.49152       192.0.2.20.443         ESTABLISHED\n'
            'Active Multipath Internet connections\n'
            'Proto/ID  Flags      Local Address          Foreign Address        (state)    \n'
            'mptcp/00  00000001/00000002                                        ESTABLISHED \n'
            '      [tok(0x1234abcd) snd(0x1234) rcv(0x5678) aid(0)]\n'
            ' tcp4/01  00000001   192.0.2.10.49160       192.0.2.20.443         ESTABLISHED \n'
            '      [relseq(0001), err(0)]\n'
            ' tcp6/02  00000001   2001:db8::10.49161     2001:db8::20.443       ESTABLISHED \n'
            '      [relseq(0002), err(0)]\n'
            'ip6        0      0  *.*                    *.*                               \n'
            'icm6       0      0  *.*                    *.*                               \n'
        )
        result = jc.parsers.netstat.parse(data, quiet=True)
        self.assertEqual([x['proto'] for x in result], ['tcp4', 'ip6', 'icm6'])
        self.assertEqual(result[1]['state'], None)
        self.assertEqual(result[2]['transport_protocol'], 'icmp')

    def test_netstat_osx_listen_queue_sizes(self):
        """
        Test 'netstat -aLn' on macOS 26.7.3 (listen queue sizes), which is not supported and raises an error
        """
        data = (
            'Current listen queue sizes (qlen/incqlen/maxqlen)\n'
            'Listen         Local Address                          \n'
            '0/0/128        *.5000                 \n'
            '0/0/128        192.0.2.10.8021        \n'
            '0/0/128        ::1.8021               \n'
            'Active pfkey sockets\n'
            'Proto  Recv-Q Send-Q Local Address      Foreign Address    \n'
            'Active routing sockets\n'
            'Proto  Recv-Q Send-Q Local Address      Foreign Address    \n'
            'unspec      0      0                                       \n'
        )
        with self.assertRaises(ParseError) as context:
            jc.parsers.netstat.parse(data, quiet=True)

        self.assertIn('netstat -L', str(context.exception))
        self.assertRaises(ParseError, jc.parsers.netstat.parse, data, raw=True, quiet=True)


    def test_netstat_anf_unix_freebsd15(self):
        """
        Test 'netstat -anf unix' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd15_netstat_anf_unix, quiet=True), self.freebsd15_netstat_anf_unix_json)

    def test_netstat_anf_unix_freebsd15_same_as_an(self):
        """
        Test 'netstat -anf unix' on FreeBSD 15.2 gives the socket records of 'netstat -an' on the same host
        """
        result = jc.parsers.netstat.parse(self.freebsd15_netstat_anf_unix, quiet=True)
        sockets = [x for x in jc.parsers.netstat.parse(self.freebsd15_netstat_an, quiet=True) if x['kind'] == 'socket']
        self.assertEqual(len(result), 35)
        self.assertEqual(result, sockets)
        raw_sockets = [x for x in jc.parsers.netstat.parse(self.freebsd15_netstat_an, raw=True, quiet=True) if x['kind'] == 'socket']
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd15_netstat_anf_unix, raw=True, quiet=True), raw_sockets)


    def test_netstat_ibh_freebsd15(self):
        """
        Test 'netstat -ibh' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd15_netstat_ibh, quiet=True), self.freebsd15_netstat_ibh_json)

    def test_netstat_ih_freebsd15(self):
        """
        Test 'netstat -ih' on FreeBSD 15.2
        """
        self.assertEqual(jc.parsers.netstat.parse(self.freebsd15_netstat_ih, quiet=True), self.freebsd15_netstat_ih_json)

    def test_netstat_ibh_freebsd15_units(self):
        """
        Test 'netstat -ibh' on FreeBSD 15.2: Mtu and byte counts are powers of 1024, packet counts powers of 1000
        """
        result = jc.parsers.netstat.parse(self.freebsd15_netstat_ibh, quiet=True)
        self.assertEqual(result[0]['mtu'], 1536)
        self.assertEqual(result[0]['ipkts'], 49000)
        self.assertEqual(result[0]['ibytes'], 64 * 1024 * 1024)
        self.assertEqual(result[0]['opkts'], 25000)
        self.assertEqual(result[0]['obytes'], int(1.3 * 1024 * 1024))
        self.assertEqual(result[4]['mtu'], 16384)
        self.assertEqual(result[4]['ibytes'], 78 * 1024)
        raw = jc.parsers.netstat.parse(self.freebsd15_netstat_ibh, raw=True, quiet=True)
        self.assertEqual(raw[0]['mtu'], '1.5K')
        self.assertEqual(raw[0]['ipkts'], '49k')

    def test_netstat_ibh_freebsd15_close_to_ib(self):
        """
        Test 'netstat -ibh' on FreeBSD 15.2 gives the values of 'netstat -ib' of the same moment within the rounding of the units
        """
        exact = jc.parsers.netstat.parse(self.freebsd15_netstat_ib, quiet=True)
        human = jc.parsers.netstat.parse(self.freebsd15_netstat_ibh, quiet=True)
        self.assertEqual(len(exact), len(human))
        for exact_row, human_row in zip(exact, human):
            for key in ('mtu', 'ipkts', 'ierrs', 'idrop', 'ibytes', 'opkts', 'oerrs', 'obytes', 'coll'):
                if exact_row[key] is None:
                    self.assertIsNone(human_row[key])
                else:
                    self.assertAlmostEqual(human_row[key], exact_row[key], delta=exact_row[key] * 0.05)


    def test_netstat_freebsd15_m(self):
        """
        Test 'netstat -m' on FreeBSD 15.2 (memory statistics), which is not supported and raises an error
        """
        data = (
            '580/1460/2040 mbufs in use (current/cache/total)\n'
            '1/507/508/125892 mbuf clusters in use (current/cache/total/max)\n'
            '1/507 mbuf+clusters out of packet secondary zone in use (current/cache)\n'
            '1427K/4163K/5590K bytes allocated to network (current/cache/total)\n'
            '0/0/0 requests for mbufs denied (mbufs/clusters/mbuf+clusters)\n'
            '0 sendfile syscalls\n'
        )
        with self.assertRaises(ParseError) as context:
            jc.parsers.netstat.parse(data, quiet=True)

        self.assertIn('netstat -m', str(context.exception))
        self.assertRaises(ParseError, jc.parsers.netstat.parse, data, raw=True, quiet=True)

    def test_netstat_statistics_and_groups(self):
        """
        Test 'netstat -s', 'netstat -st', and 'netstat -g' (net-tools 2.10), which
        raise a ParseError instead of giving an empty result
        """
        for data, option in (
            ('Ip:\n    Forwarding: 2\n    208352 total packets received\n    0 forwarded\n', 'netstat -s'),
            ('Tcp:\n    1284 active connection openings\n', 'netstat -s'),
            ('IPv6/IPv4 Group Memberships\nInterface       RefCnt Group\n--------------- ------ ---------------------\n'
             'lo              1      224.0.0.1\neth0            1      224.0.0.1\n', 'netstat -g')
        ):
            with self.subTest(data=data):
                with self.assertRaisesRegex(ParseError, option):
                    jc.parsers.netstat.parse(data, quiet=True)

    def test_netstat_statistics_windows_and_macos(self):
        """
        Test that 'netstat -s' and '-e' on Windows 11 and 'netstat -g' on macOS
        26.7.3 raise ParseError
        """
        for data in (
            '\r\nIPv4 Statistics\r\n\r\n  Packets Received                   = 69816\r\n',
            'Interface Statistics\r\n\r\n                           Received            Sent\r\n\r\n'
            'Bytes                      79369208         3827768\r\n',
            'Link-layer Multicast Group Memberships\nGroup               \tLink-layer Address\tNetif\n'
            '1:0:5e:0:0:1        \t<none>\ten0\n',
        ):
            with self.subTest(data=data):
                with self.assertRaises(ParseError):
                    jc.parsers.netstat.parse(data, quiet=True)


if __name__ == '__main__':
    unittest.main()
