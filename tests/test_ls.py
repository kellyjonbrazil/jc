import os
import json
import unittest
from unittest import mock
import jc.parsers.ls
from jc.exceptions import ParseError

THIS_DIR = os.path.dirname(os.path.abspath(__file__))


class MyTests(unittest.TestCase):

    # input
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lh.out'), 'r', encoding='utf-8') as f:
        ls_busybox_lh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lh.json'), 'r', encoding='utf-8') as f:
        ls_busybox_lh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lhR.out'), 'r', encoding='utf-8') as f:
        ls_busybox_lhR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-busybox-lhR.json'), 'r', encoding='utf-8') as f:
        ls_busybox_lhR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-freebsd-lhR.out'), 'r', encoding='utf-8') as f:
        ls_freebsd_lhR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-freebsd-lhR.json'), 'r', encoding='utf-8') as f:
        ls_freebsd_lhR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-al.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-al.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls-al.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-al.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_al = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alh.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alh.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls-alh.out'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alh.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alh = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-R.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_R = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-R.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_R = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-R.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_R = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alR.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alR.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alR.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alR = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-glob.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_glob = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-glob.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_glob = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-glob.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_glob = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-R-newlines.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_R_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-R-newlines.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_R_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-R-newlines.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_R_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-l-newlines.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_l_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-l-newlines.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_l_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-l-newlines.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_l_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-lR-newlines.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_lR_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-lR-newlines.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_lR_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-lR-newlines.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_lR_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-newlines.out'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-newlines.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-newlines.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_newlines = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-lR-empty-folder.out'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_lR_empty_folder = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-l-iso.out'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_l_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-devices.out'), 'r', encoding='utf-8') as f:
        ls_l_devices = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-entry-like-dirnames.out'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_dirnames = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-newline-structure-like-names.out'), 'r', encoding='utf-8') as f:
        ls_l_newline_structure_like_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-entry-like-names.out'), 'r', encoding='utf-8') as f:
        ls_entry_like_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-no-total.out'), 'r', encoding='utf-8') as f:
        ls_l_no_total = f.read()

    # output
    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-al.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_al_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-al.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_al_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls-al.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_al_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-al.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_al_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alh.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alh.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.11.6/ls-alh.json'), 'r', encoding='utf-8') as f:
        osx_10_11_6_ls_alh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alh.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alh_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-R.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_R_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-R.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_R_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-R.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_R_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-alR.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_alR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-alR.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_alR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-alR.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_alR_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-glob.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_glob_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-glob.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_glob_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-glob.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_glob_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-R-newlines.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_R_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-R-newlines.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_R_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-R-newlines.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_R_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-l-newlines.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_l_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-l-newlines.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_l_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-l-newlines.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_l_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-lR-newlines.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_lR_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-lR-newlines.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_lR_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-lR-newlines.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_lR_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/centos-7.7/ls-newlines.json'), 'r', encoding='utf-8') as f:
        centos_7_7_ls_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-newlines.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-newlines.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_newlines_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/osx-10.14.6/ls-lR-empty-folder.json'), 'r', encoding='utf-8') as f:
        osx_10_14_6_ls_lR_empty_folder_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/ubuntu-18.04/ls-l-iso.json'), 'r', encoding='utf-8') as f:
        ubuntu_18_4_ls_l_iso_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-devices.json'), 'r', encoding='utf-8') as f:
        ls_l_devices_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-long-iso.json'), 'r', encoding='utf-8') as f:
        ls_l_long_iso_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-entry-like-dirnames.json'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_dirnames_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-newline-structure-like-names.json'), 'r', encoding='utf-8') as f:
        ls_l_newline_structure_like_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-entry-like-names.json'), 'r', encoding='utf-8') as f:
        ls_entry_like_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-no-total.json'), 'r', encoding='utf-8') as f:
        ls_l_no_total_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-spaces.out'), 'r', encoding='utf-8') as f:
        ls_lR_spaces = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-spaces-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_spaces_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-spaces.json'), 'r', encoding='utf-8') as f:
        ls_lR_spaces_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-spaces-long-iso.json'), 'r', encoding='utf-8') as f:
        ls_l_spaces_long_iso_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-no-stat.out'), 'r', encoding='utf-8') as f:
        ls_lR_no_stat = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-no-stat-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_no_stat_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-lR-no-stat.json'), 'r', encoding='utf-8') as f:
        ls_lR_no_stat_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-no-stat-long-iso.json'), 'r', encoding='utf-8') as f:
        ls_l_no_stat_long_iso_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-arrows.out'), 'r', encoding='utf-8') as f:
        ls_l_arrows = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-arrows.json'), 'r', encoding='utf-8') as f:
        ls_l_arrows_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-empty-first-dirs.out'), 'r', encoding='utf-8') as f:
        ls_l_empty_first_dirs = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-empty-first-dirs.json'), 'r', encoding='utf-8') as f:
        ls_l_empty_first_dirs_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-osx-l-entry-like-empty-dirnames.out'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_empty_dirnames = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-osx-l-entry-like-empty-dirnames.json'), 'r', encoding='utf-8') as f:
        ls_l_entry_like_empty_dirnames_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date.out'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date-long-iso.out'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date_long_iso = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date.json'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-l-seconds-date-long-iso.json'), 'r', encoding='utf-8') as f:
        ls_l_seconds_date_long_iso_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-total-like-names.out'), 'r', encoding='utf-8') as f:
        ls_total_like_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-total-like-names.json'), 'r', encoding='utf-8') as f:
        ls_total_like_names_json = json.loads(f.read())

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-R-total-like-names.out'), 'r', encoding='utf-8') as f:
        ls_R_total_like_names = f.read()

    with open(os.path.join(THIS_DIR, os.pardir, 'tests/fixtures/generic/ls-linux-R-total-like-names.json'), 'r', encoding='utf-8') as f:
        ls_R_total_like_names_json = json.loads(f.read())

    # real output without the owner or the group column: GNU coreutils 9.7 (-lg,
    # -lo, -lgo, -lG is the same as -lo, with long-iso and full-iso dates, and
    # devices), BusyBox 1.38.0 (-lg), uutils coreutils 0.2.2 (-o, -lgh), and
    # macOS 26.7.3 (-lo and -lg)
    missing_column_listings = {
        'gnu -lg': (
            'total 312\n'
            '-rw-r--r--. 1 root      3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x. 2 root      6 Dec 29 21:32 dir with spaces\n'
            'lrwxrwxrwx. 1 root      5 Dec 29 21:32 link.txt -> a.txt\n'
            '-rw-r--r--. 1 root      0 Mar  4  2020 old.txt\n'
        ),
        'gnu -lo': (
            '/w:\n'
            'total 312\n'
            '-rw-r--r--. 1 joeuser      3 Dec 28 19:27 a.txt\n'
            '-rw-r--r--. 1 joeuser   5000 Dec 28 19:27 b.bin\n'
            'drwxr-xr-x. 2 root    196608 Dec 29 21:32 big\n'
        ),
        'gnu -lo old file': '-rw-r--r--. 1 joeuser      0 Mar  4  2020 old.txt\n',
        'gnu -lgo': (
            'total 312\n'
            '-rw-r--r--. 1      3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x. 2      6 Dec 29 21:32 dir with spaces\n'
        ),
        'gnu -lg long-iso': (
            'total 312\n'
            '-rw-r--r--. 1 root      3 2026-12-28 19:27 a.txt\n'
            'drwxr-xr-x. 2 root      6 2026-12-29 21:32 dir with spaces\n'
        ),
        'gnu -lo full-iso': (
            'total 312\n'
            '-rw-r--r--. 1 joeuser      3 2026-12-28 19:27:00.000000000 +0000 a.txt\n'
            'drwxr-xr-x. 2 root         6 2026-12-29 21:32:35.921165449 +0000 dir with spaces\n'
        ),
        'gnu -lg devices': (
            'crw-rw-rw-. 1 nogroup 1, 3 Jul 25 00:00 /dev/null\n'
            'crw-rw-rw-. 1 nogroup 1, 5 Jul 25 00:00 /dev/zero\n'
        ),
        'busybox -lg': (
            'total 312\n'
            '-rw-r--r--    1 root             3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x    2 root             6 Dec 29 21:30 dir with spaces\n'
            '-rw-r--r--    1 root             0 Mar  4  2020 old.txt\n'
        ),
        'busybox -lg devices': 'crw-rw-rw-    1 nobody      1,   3 Jul 25 00:00 /dev/null\n',
        'uutils -o': (
            'total 312\n'
            '-rw-r--r--+ 1 joeuser      3 Dec 28 19:27 a.txt\n'
            'drwxr-xr-x+ 2 root    196608 Dec 29 21:31 big\n'
        ),
        'uutils -lgh': (
            'total 312K\n'
            '-rw-r--r--+ 1 root    3 Dec 28 19:27 a.txt\n'
            '-rw-r--r--+ 1 root 4.9K Dec 28 19:27 b.bin\n'
        ),
        'macos -lo': (
            'total 128\n'
            '-rw-r--r--  2 joeuser    2 Dec 29 10:44 a.txt\n'
            'lrwxr-xr-x  1 joeuser    5 Dec 29 10:44 link -> a.txt\n'
            '-rw-r--r--  1 joeuser    0 Jan  2  2015 old.txt\n'
        ),
        'macos -lg': (
            'total 128\n'
            '-rw-r--r--  2 staff    2 Dec 29 10:44 a.txt\n'
            'drwxr-xr-x  3 staff   96 Dec 29 10:44 sub\n'
        )
    }

    def test_ls_line_separators(self):
        """
        Test 'ls' with line-break characters other than LF in a file name
        """
        data = 'total 20\n-rw-r--r--.   1 root root    7 Aug 15 10:53 a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j\nlrwxrwxrwx.   1 root root    7 Aug 15 10:53 bin -> usr/bin\n'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual(result[0]['filename'], 'a\rb\x0bc\x0cd\x1ce\x1df\x1eg\x85h\u2028i\u2029j')
        self.assertEqual(result[1]['link_to'], 'usr/bin')

    def test_ls_empty_dir(self):
        """
        Test plain 'ls' on an empty directory
        """
        self.assertEqual(jc.parsers.ls.parse('', quiet=True), [])

    def test_ls_centos_7_7(self):
        """
        Test plain 'ls /' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls, quiet=True), self.centos_7_7_ls_json)

    def test_ls_ubuntu_18_4(self):
        """
        Test plain 'ls /' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls, quiet=True), self.ubuntu_18_4_ls_json)

    def test_ls_osx_10_11_6(self):
        """
        Test plain 'ls /' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_11_6_ls, quiet=True), self.osx_10_11_6_ls_json)

    def test_ls_osx_10_14_6(self):
        """
        Test plain 'ls /' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls, quiet=True), self.osx_10_14_6_ls_json)

    def test_ls_al_centos_7_7(self):
        """
        Test 'ls -al /' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_al, quiet=True), self.centos_7_7_ls_al_json)

    def test_ls_al_ubuntu_18_4(self):
        """
        Test 'ls -al /' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_al, quiet=True), self.ubuntu_18_4_ls_al_json)

    def test_ls_al_osx_10_11_6(self):
        """
        Test 'ls -al /' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_11_6_ls_al, quiet=True), self.osx_10_11_6_ls_al_json)

    def test_ls_al_osx_10_14_6(self):
        """
        Test 'ls -al /' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_al, quiet=True), self.osx_10_14_6_ls_al_json)

    def test_ls_alh_centos_7_7(self):
        """
        Test 'ls -alh /' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_alh, quiet=True), self.centos_7_7_ls_alh_json)

    def test_ls_alh_ubuntu_18_4(self):
        """
        Test 'ls -alh /' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_alh, quiet=True), self.ubuntu_18_4_ls_alh_json)

    def test_ls_alh_osx_10_11_6(self):
        """
        Test 'ls -alh /' on OSX 10.11.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_11_6_ls_alh, quiet=True), self.osx_10_11_6_ls_alh_json)

    def test_ls_alh_osx_10_14_6(self):
        """
        Test 'ls -alh /' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_alh, quiet=True), self.osx_10_14_6_ls_alh_json)

    def test_ls_R_centos_7_7(self):
        """
        Test 'ls -R /usr' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_R, quiet=True), self.centos_7_7_ls_R_json)

    def test_ls_R_ubuntu_18_4(self):
        """
        Test 'ls -R /usr' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_R, quiet=True), self.ubuntu_18_4_ls_R_json)

    def test_ls_R_osx_10_14_6(self):
        """
        Test 'ls -R /usr' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_R, quiet=True), self.osx_10_14_6_ls_R_json)

    def test_ls_alR_centos_7_7(self):
        """
        Test 'ls -alR /usr' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_alR, quiet=True), self.centos_7_7_ls_alR_json)

    def test_ls_alR_ubuntu_18_4(self):
        """
        Test 'ls -alR /usr' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_alR, quiet=True), self.ubuntu_18_4_ls_alR_json)

    def test_ls_alR_osx_10_14_6(self):
        """
        Test 'ls -alR /usr' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_alR, quiet=True), self.osx_10_14_6_ls_alR_json)

    def test_ls_glob_centos_7_7(self):
        """
        Test 'ls /usr/*' on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_glob, quiet=True), self.centos_7_7_ls_glob_json)

    def test_ls_glob_ubuntu_18_4(self):
        """
        Test 'ls /usr/*' on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_glob, quiet=True), self.ubuntu_18_4_ls_glob_json)

    def test_ls_glob_osx_10_14_6(self):
        """
        Test 'ls /usr/*' on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_glob, quiet=True), self.osx_10_14_6_ls_glob_json)

    def test_ls_R_newlines_centos_7_7(self):
        """
        Test 'ls -R' for filenames with newline characters on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_R_newlines, quiet=True), self.centos_7_7_ls_R_newlines_json)

    def test_ls_R_newlines_ubuntu_18_4(self):
        """
        Test 'ls -R' for filenames with newline characters on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_R_newlines, quiet=True), self.ubuntu_18_4_ls_R_newlines_json)

    def test_ls_R_newlines_osx_10_14_6(self):
        """
        Test 'ls -R' for filenames with newline characters on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_R_newlines, quiet=True), self.osx_10_14_6_ls_R_newlines_json)

    def test_ls_l_newlines_centos_7_7(self):
        """
        Test 'ls -l' for filenames with newline characters on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_l_newlines, quiet=True), self.centos_7_7_ls_l_newlines_json)

    def test_ls_l_newlines_ubuntu_18_4(self):
        """
        Test 'ls -l' for filenames with newline characters on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_l_newlines, quiet=True), self.ubuntu_18_4_ls_l_newlines_json)

    def test_ls_l_newlines_osx_10_14_6(self):
        """
        Test 'ls -l' for filenames with newline characters on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_l_newlines, quiet=True), self.osx_10_14_6_ls_l_newlines_json)

    def test_ls_lR_newlines_centos_7_7(self):
        """
        Test 'ls -lR' for filenames with newline characters on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_lR_newlines, quiet=True), self.centos_7_7_ls_lR_newlines_json)

    def test_ls_lR_newlines_ubuntu_18_4(self):
        """
        Test 'ls -lR' for filenames with newline characters on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_lR_newlines, quiet=True), self.ubuntu_18_4_ls_lR_newlines_json)

    def test_ls_lR_newlines_osx_10_14_6(self):
        """
        Test 'ls -lR' for filenames with newline characters on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_lR_newlines, quiet=True), self.osx_10_14_6_ls_lR_newlines_json)

    def test_ls_newlines_centos_7_7(self):
        """
        Test 'ls' for filenames with newline characters on Centos 7.7
        """
        self.assertEqual(jc.parsers.ls.parse(self.centos_7_7_ls_newlines, quiet=True), self.centos_7_7_ls_newlines_json)

    def test_ls_newlines_ubuntu_18_4(self):
        """
        Test 'ls' for filenames with newline characters on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_newlines, quiet=True), self.ubuntu_18_4_ls_newlines_json)

    def test_ls_newlines_osx_10_14_6(self):
        """
        Test 'ls' for filenames with newline characters on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_newlines, quiet=True), self.osx_10_14_6_ls_newlines_json)

    def test_ls_lR_empty_folder_osx_10_14_6(self):
        """
        Test 'ls -lR' for empty directories on OSX 10.14.6
        """
        self.assertEqual(jc.parsers.ls.parse(self.osx_10_14_6_ls_lR_empty_folder, quiet=True), self.osx_10_14_6_ls_lR_empty_folder_json)

    def test_ls_l_iso_ubuntu_18_4(self):
        """
        Test 'ls -l --time-style=full-iso' for files with convertible dates on Ubuntu 18.4
        """
        self.assertEqual(jc.parsers.ls.parse(self.ubuntu_18_4_ls_l_iso, quiet=True), self.ubuntu_18_4_ls_l_iso_json)

    def test_ls_l_devices(self):
        """
        Test 'ls -l' on block and character device entries (e.g. /dev),
        which report major/minor numbers instead of a size. Also
        includes a regular file to confirm the two forms coexist in one
        listing.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_devices, quiet=True), self.ls_l_devices_json)

    def test_ls_l_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso', whose date field is 2 tokens
        wide instead of the default/full-iso 3. Includes a symlink to
        confirm link_to parsing still works with the narrower date width.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_long_iso, quiet=True), self.ls_l_long_iso_json)

    def test_ls_l_entry_like_dirnames(self):
        """
        Test 'ls -l -- *' where some directory names look like 'ls -l'
        entry lines or a 'total' line, and a filename ends in ':'. The
        'name:' headers are only recognized by position (first line or
        after a blank line, and followed by a 'total' line).
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_entry_like_dirnames, quiet=True), self.ls_l_entry_like_dirnames_json)

    def test_ls_l_newline_structure_like_names(self):
        """
        Test 'ls -l' with filenames containing a newline followed by text
        that looks like a 'total' line or a 'name:' header. These are
        part of the filename, not structure lines.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_newline_structure_like_names, quiet=True), self.ls_l_newline_structure_like_names_json)

    def test_ls_l_total_only(self):
        """
        Test 'ls -l' on an empty directory (only a 'total 0' line)
        """
        self.assertEqual(jc.parsers.ls.parse('total 0\n', quiet=True), [])

    def test_ls_l_total_units(self):
        """
        Test 'ls -l' 'total' lines with a unit, decimal point, or digit
        grouping (e.g. -h, --si, --block-size=MiB). The listing is still
        identified as 'ls -l' output by its 'total' line.
        """
        for total in ('total 4.0K', 'total 4,0K', 'total 13k', 'total 12MiB', 'total 2kB', 'total 1,234,567', 'total 1\u202f234'):
            data = total + '\n-rw-r--r-- 1 u g 0 Jan  1 10:00 a\nb\n'
            result = jc.parsers.ls.parse(data, raw=True, quiet=True)
            self.assertEqual([r['filename'] for r in result], ['a\nb'])

    def test_ls_total_like_names(self):
        """
        Test plain 'ls' where the first filename looks like a 'total' line.
        Plain 'ls' prints no 'total' line, so it is a filename.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_total_like_names, quiet=True), self.ls_total_like_names_json)

    def test_ls_R_total_like_names(self):
        """
        Test plain 'ls -R' where the first filename of a directory looks
        like a 'total' line
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_R_total_like_names, quiet=True), self.ls_R_total_like_names_json)

    def test_ls_total_like_first_name(self):
        """
        Test plain 'ls' with first filenames that are or only start like a
        'total' line, alone and followed by a filename that looks like an
        'ls -l' entry line
        """
        for name in ('total 1', 'total 1.php', 'total 2024 report.xlsx'):
            result = jc.parsers.ls.parse(name + '\ntrip.jpg\nview.png\n', quiet=True)
            self.assertEqual(result, [{'filename': name}, {'filename': 'trip.jpg'}, {'filename': 'view.png'}])

        self.assertEqual(jc.parsers.ls.parse('total 1.php\n', quiet=True), [{'filename': 'total 1.php'}])

        data = 'total 1.php\n-rw-r--r-- 1 root root 0 Jan  1 10:00 readme.txt\ninvoice.pdf\n'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual(result, [{'filename': 'total 1.php'}, {'filename': '-rw-r--r-- 1 root root 0 Jan  1 10:00 readme.txt'}, {'filename': 'invoice.pdf'}])

    def test_ls_s_total_line(self):
        """
        Test 'ls -s' output (not supported): the 'total' line is not reported
        as a filename
        """
        for data in (
            'total 8\n4 file1\n4 file2\n',
            'total 8\n   4 file1\n  12 file2\n',
            'total 8.0K\n4.0K file1\n'
        ):
            with self.subTest(data=data):
                result = jc.parsers.ls.parse(data, quiet=True)
                self.assertNotIn({'filename': data.split('\n')[0]}, result)
                self.assertEqual(len(result), data.count('\n') - 1)

    def test_ls_entry_like_names(self):
        """
        Test plain 'ls' where the first filenames look like 'ls -l' entry
        lines. The output has no 'total' line and not every line looks
        like an 'ls -l' entry, so it is parsed as plain 'ls' output.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_entry_like_names, quiet=True), self.ls_entry_like_names_json)

    def test_ls_entry_like_permission_name(self):
        """
        Test plain 'ls' where the first filename is only a permission string
        """
        self.assertEqual(jc.parsers.ls.parse('----------\nbin\netc\n', quiet=True), [{'filename': '----------'}, {'filename': 'bin'}, {'filename': 'etc'}])

    def test_ls_l_no_total(self):
        """
        Test 'ls -l file1 file2 dir' which has no leading 'total' line.
        Every entry looks like an 'ls -l' entry, so it is parsed as
        'ls -l' output. Includes a filename that looks like an entry line.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_no_total, quiet=True), self.ls_l_no_total_json)

    def test_ls_l_filename_with_newlines_sections(self):
        """
        Test 'ls -l' filenames with newlines across multiple sections
        """
        data = '/dir:\ntotal 8\n-rw-r--r-- 1 u g 0 Jan  1 10:00 a\nb\nc\n-rw-r--r-- 1 u g 0 Jan  1 10:00 d\n\n/dir2:\ntotal 0\n-rw-r--r-- 1 u g 0 Jan  1 10:00 e\nf\n'
        result = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['a\nb\nc', 'd', 'e\nf'])
        self.assertEqual([r['parent'] for r in result], ['/dir', '/dir', '/dir2'])

    def test_ls_lR_empty_folders_osx_layout(self):
        """
        Test macOS 'ls -lR' layout with several empty directories in a row (no 'total' lines)
        """
        data = 'total 8\ndrwxr-xr-x  2 u  staff   64 Jan  3 14:46 a\ndrwxr-xr-x  2 u  staff   64 Jan  3 14:46 b\n-rw-r--r--  1 u  staff  400 Jan  3 14:46 id_rsa.pub\n\n./a:\n\n./b:\n\n./c:\ntotal 8\n-rw-r--r--  1 u  staff  12 Jan  3 14:46 notes\nmore\n\n./d:\n'
        result = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['a', 'b', 'id_rsa.pub', 'notes\nmore'])
        self.assertEqual([r.get('parent') for r in result], [None, None, None, './c'])

    def test_ls_lR_spaces(self):
        """
        Test 'ls -lR' with filenames and a directory name that start or end with whitespace
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_lR_spaces, quiet=True), self.ls_lR_spaces_json)

    def test_ls_lR_spaces_names(self):
        """
        Test that leading, trailing, repeated, and whitespace-only filenames are kept as printed
        """
        result = jc.parsers.ls.parse(self.ls_lR_spaces, raw=True, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['  ', ' lead', ' sub ', 'co:lon', 'plain', 'trail ', 'two  sp', '\xa0nbsp', '\xfcn\xef', 'x '])
        self.assertEqual(result[-1]['parent'], './ sub ')
        self.assertEqual(result[0]['date'], 'Oct 1 12:00')

    def test_ls_l_spaces_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso' with filenames that start or end with whitespace
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_spaces_long_iso, quiet=True), self.ls_l_spaces_long_iso_json)

    def test_ls_l_device_leading_space(self):
        """
        Test a device entry whose filename starts with a space
        """
        result = jc.parsers.ls.parse('crw-rw-rw- 1 root root 1, 3 Sep 16 08:00  null\n', quiet=True)
        self.assertEqual(result, [{'filename': ' null', 'flags': 'crw-rw-rw-', 'links': 1, 'owner': 'root', 'group': 'root', 'major_number': 1, 'minor_number': 3, 'date': 'Sep 16 08:00'}])

    def test_ls_lR_no_stat(self):
        """
        Test 'ls -lR' with entries in a directory that can be read but not searched
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_lR_no_stat, quiet=True), self.ls_lR_no_stat_json)

    def test_ls_lR_no_stat_names(self):
        """
        Test that entries ls cannot stat are separate entries with null fields
        """
        result = jc.parsers.ls.parse(self.ls_lR_no_stat, raw=True, quiet=True)
        self.assertEqual([(r['parent'], r['filename']) for r in result], [('.', 'locked'), ('.', 'open'), ('./locked', 'afile'), ('./locked', 'alink'), ('./locked', 'fifo'), ('./locked', 'sub'), ('./locked', 'two  sp'), ('./open', 'zfile')])
        self.assertEqual(result[3], {'filename': 'alink', 'parent': './locked', 'flags': 'l?????????', 'links': None, 'owner': None, 'group': None, 'size': None, 'date': None})

    def test_ls_l_no_stat_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso' where the first entries cannot be stat'ed
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_no_stat_long_iso, quiet=True), self.ls_l_no_stat_long_iso_json)

    def test_ls_l_no_stat_device(self):
        """
        Test a character device entry that cannot be stat'ed
        """
        result = jc.parsers.ls.parse('c????????? ? ? ? ?            ? tty0\n', quiet=True)
        self.assertEqual(result, [{'filename': 'tty0', 'flags': 'c?????????', 'links': None, 'owner': None, 'group': None, 'size': None, 'date': None}])

    def test_ls_l_arrows(self):
        """
        Test 'ls -l' with ' -> ' in the names of files, directories, and symbolic links
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_arrows, quiet=True), self.ls_l_arrows_json)

    def test_ls_l_arrows_link_to(self):
        """
        Test that only symbolic links get link_to, split at the first ' -> '
        """
        result = jc.parsers.ls.parse(self.ls_l_arrows, raw=True, quiet=True)
        self.assertEqual([(r['filename'], r.get('link_to')) for r in result], [('arrowtarget', 'a -> b'), ('deploy.key', None), ('deploy.key -> old', None), ('dir -> y', None), ('lnk', 'x -> target'), ('normallnk', 'tgt')])
        self.assertEqual(result[2]['flags'], '-rw-r--r--.')

    def test_ls_l_empty_first_dirs(self):
        """
        Test 'ls -l dir1 dir2 ...' where the first directories are empty
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_empty_first_dirs, quiet=True), self.ls_l_empty_first_dirs_json)

    def test_ls_l_empty_first_dirs_osx_layout(self):
        """
        Test macOS 'ls -l dir1 dir2 ...' layout where the first directories are empty (no 'total' lines)
        """
        data = self.ls_l_empty_first_dirs.replace('total 0\n', '')
        self.assertEqual(jc.parsers.ls.parse(data, quiet=True), self.ls_l_empty_first_dirs_json)

    def test_ls_l_all_empty_dirs(self):
        """
        Test 'ls -l dir1 dir2' where every directory is empty
        """
        self.assertEqual(jc.parsers.ls.parse('a:\ntotal 0\n\nb:\ntotal 0\n', quiet=True), [])

    def test_ls_empty_first_dir(self):
        """
        Test plain 'ls dir1 dir2' where the first directory is empty. A
        'total 0' line that is not followed by an 'ls -l' entry is a
        filename, and so is a line that looks like an 'ls -l' entry when
        not every line does.
        """
        data = 'a:\n\nb:\ntotal 0\nx\n'
        expected = [{'filename': 'total 0', 'parent': 'b'}, {'filename': 'x', 'parent': 'b'}]
        self.assertEqual(jc.parsers.ls.parse(data, quiet=True), expected)

        data = 'a:\n\nb:\n-rwsr-xr-x 1 root root 0 Nov 19 11:38 x\ny\n'
        expected = [{'filename': '-rwsr-xr-x 1 root root 0 Nov 19 11:38 x', 'parent': 'b'}, {'filename': 'y', 'parent': 'b'}]
        self.assertEqual(jc.parsers.ls.parse(data, quiet=True), expected)

    def test_ls_l_entry_like_empty_dirnames(self):
        """
        Test 'ls -l -- *' in the macOS layout (no 'total' line for an
        empty directory) where the names of empty directories look like
        'ls -l' entry lines. Their headers are not entries of the
        directory listed before them.
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_entry_like_empty_dirnames, quiet=True), self.ls_l_entry_like_empty_dirnames_json)

    def test_ls_l_entry_like_empty_dirnames_names(self):
        """
        Test that the filename before an empty directory header that
        looks like an 'ls -l' entry line is kept as printed
        """
        result = jc.parsers.ls.parse(self.ls_l_entry_like_empty_dirnames, raw=True, quiet=True)
        self.assertEqual([(r['parent'], r['filename']) for r in result], [('alpha', 'readme.txt'), ('notes', 'notes.txt')])

    def test_ls_l_entry_like_filename_first_line(self):
        """
        Test 'ls -l' on a file whose name ends in ':' followed by a
        directory. The first line is an entry, not a directory header.
        """
        data = '-rw-r--r--  1 root  wheel  0 Oct 21 07:24 notes:\n\nalpha:\n\nzeta:\ntotal 0\n-rw-r--r--  1 root  wheel  0 Oct 21 07:24 notes.txt\n'
        result = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual([(r.get('parent'), r['filename']) for r in result], [(None, 'notes:'), ('zeta', 'notes.txt')])

    def test_ls_l_seconds_date(self):
        """
        Test 'ls -l' with times that ls cannot convert to a date and prints as a number of seconds
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_seconds_date, quiet=True), self.ls_l_seconds_date_json)

    def test_ls_l_seconds_date_names(self):
        """
        Test that a date printed as a number of seconds does not take words from the filename
        """
        result = jc.parsers.ls.parse(self.ls_l_seconds_date, raw=True, quiet=True)
        self.assertEqual([(r['filename'], r.get('link_to'), r['date']) for r in result], [('a b report.txt', None, '9223372036854775807'), ('k', '/etc/passwd', '9223372036854775807'), ('null', None, '9223372036854775807'), ('old notes', None, '-9223372036854775808'), ('report.txt', None, 'Oct 1 12:00'), ('run.sh', None, '9223372036854775807')])

    def test_ls_l_seconds_date_long_iso(self):
        """
        Test 'ls -l --time-style=long-iso' where the date of the first entry is a number of seconds
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_l_seconds_date_long_iso, quiet=True), self.ls_l_seconds_date_long_iso_json)

    def test_ls_l_seconds_date_full_iso_device(self):
        """
        Test a character device entry of 'ls -l --time-style=full-iso' with a date printed as a number of seconds
        """
        result = jc.parsers.ls.parse('crw-r--r-- 1 root root 1, 3                -9223372036854775808 two  sp\n', quiet=True)
        self.assertEqual(result, [{'filename': 'two  sp', 'flags': 'crw-r--r--', 'links': 1, 'owner': 'root', 'group': 'root', 'major_number': 1, 'minor_number': 3, 'date': '-9223372036854775808', 'epoch': None, 'epoch_utc': None}])

    def test_ls_l_long_iso_year_not_four_digits(self):
        """
        Test 'ls -l --time-style=long-iso' where the first entry's year is not four digits
        """
        data = 'total 0\n-rw-r--r-- 1 u g 0 11476-08-14 10:00 a b\n-rw-r--r-- 1 u g 0 -002-12-31 10:00 c d\n-rw-r--r-- 1 u g 0 2024-01-01 10:00 e f\n'
        result = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual([(r['date'], r['filename']) for r in result], [('11476-08-14 10:00', 'a b'), ('-002-12-31 10:00', 'c d'), ('2024-01-01 10:00', 'e f')])

    def test_ls_macos_attribute_fields(self):
        """
        Test the fields for the lines `ls -lhe@` prints below an entry on macOS
        """
        data = (
            'total 0\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 both\n'
            '\tcom.example.color\t   4B \n'
            '\tcom.example.longer\t 1.5K \n'
            ' 0: group:everyone deny delete\n'
            ' 1: user:joe inherited allow read,write\n'
            '-rw-r--r--+ 1 joe  wheel     0B Dec 24 01:10 list\n'
            ' 0: group:everyone deny delete\n'
            '-rw-r--r--  1 joe  wheel     0B Dec 24 01:10 none\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 plain\n'
            '\tcom.example.plain\t1500 \n'
        )
        both, acl_only, none, plain = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual(both['filename'], 'both')
        self.assertEqual(both['extended_attributes'], [
            {'name': 'com.example.color', 'size': 4, 'size_bytes': 4},
            {'name': 'com.example.longer', 'size': 1, 'size_bytes': 1536}
        ])
        self.assertEqual(both['acl'], ['group:everyone deny delete', 'user:joe inherited allow read,write'])
        self.assertEqual(acl_only['acl'], ['group:everyone deny delete'])
        self.assertNotIn('extended_attributes', acl_only)
        self.assertNotIn('extended_attributes', none)
        self.assertNotIn('acl', none)
        self.assertEqual(plain['extended_attributes'], [{'name': 'com.example.plain', 'size': 1500}])

        raw = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual(raw[0]['extended_attributes'][1], {'name': 'com.example.longer', 'size': '1.5K'})

    def test_ls_macos_attribute_lines(self):
        """
        Test that the lines `ls -lRhe@` prints below an entry on macOS are not entries
        """
        data = (
            'total 0\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 acl file\n'
            '\tcom.example.color\t   4B \n'
            '\tcom.example.longer\t 1.2K \n'
            ' 0: group:everyone deny delete\n'
            ' 1: group:everyone allow read\n'
            '-rw-r--r--+ 1 joe  wheel     0B Dec 24 01:10 attr\n'
            ' 0: group:everyone deny delete\n'
            'drwxr-xr-x  3 joe  wheel    96B Dec 24 01:10 d\n'
            '\n'
            './d:\n'
            'total 0\n'
            '-rw-r--r--@ 1 joe  wheel     0B Dec 24 01:10 in\n'
            '\tcom.b\t   2B \n'
        )
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(r['filename'], r.get('parent')) for r in result], [('acl file', None), ('attr', None), ('d', None), ('in', './d')])

    def test_ls_macos_attribute_lines_no_total(self):
        """
        Test 'ls -le@ file1 file2', which prints no 'total' line
        """
        data = '-rw-r--r--@ 1 joe  wheel  0 Dec 24 01:10 a\n\tcom.example.a\t5 \n-rw-r--r--+ 1 joe  wheel  0 Dec 24 01:10 b\n 0: group:everyone deny delete\n'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['a', 'b'])

    def test_ls_macos_attribute_lines_newline_name(self):
        """
        Test that a filename with a newline is kept, and that a line that only looks like
        an attribute line stays in the name of an entry without attributes
        """
        data = 'total 0\n-rw-r--r--@ 1 joe  wheel  0 Dec 24 01:10 n\nl\n\tcom.example.a\t 2 \n-rw-r--r--  1 joe  wheel  0 Dec 24 01:10 a\n 0: b deny c\n\tx\t2 \n'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['n\nl', 'a\n 0: b deny c\n\tx\t2 '])

    def test_ls_l_darwin_file_flags(self):
        """
        Test the file flags column of 'ls -lO' on macOS
        """
        data = (
            'total 10\n'
            'drwxrwxr-x  61 root  admin  sunlnk                 1952 Dec 22 23:53 Applications\n'
            '-rwxr-xr-x@  1 root  wheel  restricted,compressed 84032 Nov  6 10:42 true\n'
            '-rw-r--r--   1 user  staff  -                         0 Dec 23 19:14 a file\n'
        )
        expected = [
            ('Applications', ['sunlnk'], 1952, 'Dec 22 23:53'),
            ('true', ['restricted', 'compressed'], 84032, 'Nov 6 10:42'),
            ('a file', [], 0, 'Dec 23 19:14')
        ]
        output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(e['filename'], e['file_flags'], e['size'], e['date']) for e in output], expected)

        output = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual([e['file_flags'] for e in output], ['sunlnk', 'restricted,compressed', '-'])

    def test_ls_l_darwin_single_device_number(self):
        """
        Test device entries of 'ls -l' on macOS, which prints the device number as one hex value (or 0)
        """
        data = (
            'crw-rw-rw-  1 root  wheel  0x3000002 Dec 23 19:14 /dev/null\n'
            'crw--w----  1 root  tty    0 Dec 23 19:14 /dev/console\n'
            'crw-rw-rw-  1 root  wheel  -  0x3000003 Dec 23 19:14 /dev/zero\n'
            'crw-rw-rw-  1 root  wheel    9,   1 Dec 23 19:14 /dev/example\n'
            'brw-rw----  1 root  disk     0,   0 Dec 23 19:14 /dev/example0\n'
        )
        expected = [
            ('/dev/null', 3, 2, 'Dec 23 19:14'),
            ('/dev/console', 0, 0, 'Dec 23 19:14'),
            ('/dev/zero', 3, 3, 'Dec 23 19:14'),
            ('/dev/example', 9, 1, 'Dec 23 19:14'),
            ('/dev/example0', 0, 0, 'Dec 23 19:14')
        ]
        output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(e['filename'], e['major_number'], e['minor_number'], e['date']) for e in output], expected)

    def test_ls_l_darwin_full_time(self):
        """
        Test the full date of 'ls -lT' on macOS and BSD
        """
        data = (
            'total 24\n'
            '-rw-r--r--@ 1 user  staff  9000 Dec 26 05:20:00 2020 a file\n'
            '-rw-r--r--  1 user  staff     1  6 Dec 05:20:00 2020 notes.txt\n'
            'lrwxr-xr-x  1 user  staff     6 Jan  5 15:04:05 2024 link -> a file\n'
            '-rw-r--r--  1 user  staff     0 Jan  1 00:00:00 2000   2020\n'
            '-rw-r--r--  1 user  staff  -  0 Feb 29 23:59:59 2024 flags\n'
            'crw-rw-rw-  1 root  wheel  0x3000002 Dec 23 19:14:01 2026 /dev/null\n'
        )
        expected = [
            ('a file', 'Dec 26 05:20:00 2020', 1608988800),
            ('notes.txt', '6 Dec 05:20:00 2020', 1607260800),
            ('link', 'Jan 5 15:04:05 2024', 1704495845),
            ('  2020', 'Jan 1 00:00:00 2000', 946713600),
            ('flags', 'Feb 29 23:59:59 2024', 1709279999),
            ('/dev/null', 'Dec 23 19:14:01 2026', 1798082041)
        ]
        output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(e['filename'], e['date'], e['epoch']) for e in output], expected)
        self.assertTrue(all(e['epoch_utc'] is None for e in output))

    def test_ls_l_day_first_dates(self):
        """
        Test dates with the day before the month (e.g. en_GB on macOS). They
        have no epoch, and are not passed to the slow timestamp conversion
        """
        data = (
            'total 24\n'
            '-rw-r--r--  1 user  staff  9000  6 Dec 05:20 a file\n'
            '-rw-r--r--  1 user  staff     1 26 Dec  2020 notes.txt\n'
            '-rw-r--r--  1 user  staff     0  1 Jan 00:00 2020\n'
        )
        expected = [
            ('a file', '6 Dec 05:20', None, None),
            ('notes.txt', '26 Dec 2020', None, None),
            ('2020', '1 Jan 00:00', None, None)
        ]
        with mock.patch('jc.utils.timestamp') as timestamp:
            output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(e['filename'], e['date'], e['epoch'], e['epoch_utc']) for e in output], expected)
        timestamp.assert_not_called()

    def test_ls_l_filename_like_year(self):
        """
        Test that a filename like a year is not read as part of the date
        """
        data = (
            '-rw-r--r-- 1 user staff 0 Dec 26 05:20 2020\n'
            '-rw-r--r-- 1 user staff 0 Dec 26  2020 2021\n'
        )
        output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(e['filename'], e['date']) for e in output], [('2020', 'Dec 26 05:20'), ('2021', 'Dec 26 2020')])
        self.assertNotIn('epoch', output[0])

    def test_ls_lhR_freebsd(self):
        """
        Test 'ls -lhR' on FreeBSD, which prints a space before the unit of
        the 'total' lines
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_freebsd_lhR, quiet=True), self.ls_freebsd_lhR_json)

    def test_ls_lh_busybox(self):
        """
        Test 'ls -lh' and 'ls -lhR' of BusyBox (e.g. on Alpine), which pads
        the value of the 'total' lines with spaces
        """
        self.assertEqual(jc.parsers.ls.parse(self.ls_busybox_lh, quiet=True), self.ls_busybox_lh_json)
        self.assertEqual(jc.parsers.ls.parse(self.ls_busybox_lhR, quiet=True), self.ls_busybox_lhR_json)

    def test_ls_l_size_bytes(self):
        """
        Test sizes with a unit, as printed with -h, --si and --block-size.
        There is no 'size_bytes' field for a size without a unit
        """
        sizes = [
            ('1.5K', 1, 1536), ('2.9M', 2, 3040870), ('5.0G', 5, 5368709120), ('1,5K', 15, 1536),
            ('0B', 0, 0), ('88B', 88, 88), ('1.6k', 1, 1600), ('3MiB', 3, 3145728), ('3000kB', 3000, 3000000),
            ('88', 88, None), ('3,010,560', 3010560, None)
        ]
        data = 'total 12\n' + ''.join(f'-rw-r--r-- 1 joe joe {size} Dec 24 12:00 a\n' for size, _, _ in sizes)
        output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(e['size'], e.get('size_bytes')) for e in output], [(size, size_bytes) for _, size, size_bytes in sizes])

    def test_ls_l_truncated_last_line(self):
        """
        Test 'ls -l' output whose last line is cut short mid-line without a
        trailing newline, e.g. a listing truncated by a dropped connection
        or a killed command. The intact entries are returned and the partial
        last line is skipped instead of raising an IndexError or returning
        an empty filename.
        """
        data = 'total 20\ndr-xr-xr-x.  17 root root  224 Aug 15 10:56 .\n-rw-r--r--. 1 root root  12'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['.'])
        self.assertEqual(result[0]['flags'], 'dr-xr-xr-x.')
        self.assertEqual(result[0]['size'], 224)

        data = 'total 20\ndr-xr-xr-x.  17 root root  224 Aug 15 10:56 .\ndr-xr-xr-x.  17 root root  224 Aug 15 10:5'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['.'])

    def test_ls_l_truncated_inside_permissions_and_header(self):
        """
        Test 'ls -l' and 'ls -lR' outputs cut inside the permissions or a
        following directory header without a trailing newline. The partial
        final line must be skipped, not appended to the previous filename.
        """
        data = (
            'total 0\n'
            '-rw-r--r--  1 alex  staff  5 Dec 20 10:00 one.txt\n'
            '-r'
        )
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['one.txt'])

        data = (
            '.:\n'
            'total 0\n'
            '-rw-r--r-- 1 user user 0 Dec 21 16:11 a\n'
            '\n'
            'sub:\n'
            'total 0\n'
            '-rw-r--r-- 1 user user 0 Dec 21 16:11 b\n'
            '\n'
            'su'
        )
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([(r.get('parent'), r['filename']) for r in result],
                         [('.', 'a'), ('sub', 'b')])

    def test_ls_l_truncated_inside_attribute_line(self):
        """
        Test 'ls -l@' output on macOS cut inside an extended attribute line
        """
        data = 'total 0\n-rw-r--r--@ 1 joe  staff  5 Dec 20 10:00 one.txt\n\tcom.apple.quar'
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['one.txt'])

    def test_ls_l_newline_removed_from_end(self):
        """
        Test complete 'ls -l' output without the newline at the end, as
        returned by programs that strip the output of a command. The last
        filename contains a newline and must be kept whole.
        """
        data = (
            'total 0\n'
            '-rw-r--r--. 1 user user 0 Dec 21 16:11 a\n'
            '-rw-r--r--. 1 user user 0 Dec 21 16:11 zz\n'
            'last'
        )
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['a', 'zz\nlast'])

    def test_ls_l_short_line_is_part_of_previous_filename(self):
        """
        Test 'ls -l' for a filename containing a newline followed by text
        that looks like the start of an entry line. That line is not the
        last line, so it belongs to the previous filename instead of being
        skipped or parsed as a new entry.
        """
        data = (
            'total 0\n'
            '-rw-r--r--. 1 user user 0 Dec 21 16:11 a\n'
            'drwxr-xr-x 1 z\n'
            '-rw-r--r--. 1 user user 0 Dec 21 16:11 b\n'
        )
        result = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['a\ndrwxr-xr-x 1 z', 'b'])
        self.assertEqual(result[0]['size'], 0)

    def test_ls_l_short_last_line_with_newline_is_part_of_filename(self):
        """
        Test 'ls -l' for a filename whose last line looks like the start of
        an entry line. Complete ls output ends with a newline, so the last
        line is part of the filename and is not treated as truncated.
        """
        data = (
            'total 0\n'
            '-rw-r--r--. 1 user user 0 Dec 21 16:11 a\n'
            'drwxr-xr-x 1 z\n'
        )
        result = jc.parsers.ls.parse(data, raw=True, quiet=True)
        self.assertEqual([r['filename'] for r in result], ['a\ndrwxr-xr-x 1 z'])


    def test_ls_l_missing_owner_or_group_column(self):
        """
        Test long listings without the owner or the group column (e.g. 'ls
        -g' or 'ls -o'), which raise a ParseError instead of shifting fields
        """
        for name, data in self.missing_column_listings.items():
            with self.subTest(name):
                with self.assertRaisesRegex(ParseError, 'owner and group columns'):
                    jc.parsers.ls.parse(data, quiet=True)

    def test_ls_l_inode_or_block_count_column(self):
        """
        Test long listings with inode numbers or block counts (e.g. 'ls -li' or
        'ls -ls'), which raise a ParseError instead of reading each line as a
        filename. Real output of macOS 27.2
        """
        listings = {
            '-li': (
                'total 13984\n'
                '1152921500312611924 -rwxr-xr-x  2 root  wheel   166816 Nov  6 10:22 [\n'
                '1152921500312611926 -r-xr-xr-x  1 root  wheel  1961872 Nov  6 10:22 bash\n'
            ),
            '-lsh': (
                'total 13984\n'
                '  48 -rwxr-xr-x  2 root  wheel   163K Nov  6 10:22 [\n'
                '2080 -r-xr-xr-x  1 root  wheel   1.9M Nov  6 10:22 bash\n'
            ),
            '-lis, files': (
                '1152921500312611928  48 -rwxr-xr-x  1 root  wheel  184336 Nov  6 10:22 /bin/cat\n'
                '1152921500312611962 112 -rwxr-xr-x  1 root  wheel  252512 Nov  6 10:22 /bin/ls\n'
            )
        }

        for name, data in listings.items():
            with self.subTest(name):
                with self.assertRaisesRegex(ParseError, 'inode numbers or block counts'):
                    jc.parsers.ls.parse(data, quiet=True)

    def test_ls_filename_like_inode_column(self):
        """
        Test that a filename of plain 'ls' can look like a line of 'ls -li'
        """
        data = '12 -rwxr-xr-x  1 root  wheel  5 Nov  6 10:22 a\nb\n'
        expected = [{'filename': name} for name in data.splitlines()]
        self.assertEqual(jc.parsers.ls.parse(data, quiet=True), expected)

    def test_ls_l_numbers_like_dates(self):
        """
        Test that owners, groups, and sizes that look like a day, a time, or a
        year (e.g. 'ls -ln') are not read as a missing owner or group column
        """
        lines = [
            ('-rw-r--r-- 1 28 12 12 Dec 28 19:27 a.txt', ('28', '12', 12, 'Dec 28 19:27')),
            ('-rw-r--r-- 1 2020 19:27 2026 Dec  4  2020 b.txt', ('2020', '19:27', 2026, 'Dec 4 2020')),
            ('-rw-r--r-- 1 joe Dec 28  4 Dec 19:27 c.txt', ('joe', 'Dec', 28, '4 Dec 19:27')),
            ('-rw-r--r-- 1 joe 2020 12 2026-12-28 19:27 d.txt', ('joe', '2020', 12, '2026-12-28 19:27')),
            ('crw-rw-rw- 1 28 12 1, 3 Jul 25 00:00 null', ('28', '12', None, 'Jul 25 00:00'))
        ]
        for line, expected in lines:
            with self.subTest(line):
                output = jc.parsers.ls.parse(line + '\n', quiet=True)
                self.assertEqual(tuple(output[0].get(key) for key in ('owner', 'group', 'size', 'date')), expected)

    def test_ls_lZ(self):
        """
        Test the security context column of 'ls -lZ' (coreutils 9.4 on Ubuntu 24.04, which
        has no SELinux, and an SELinux context), and an entry that can't be stat'ed
        """
        data = (
            'total 8\n'
            'crw-rw-rw- 1 root root ?   1, 3 Dec 27 02:13 null\n'
            '-rw-r--r-- 1 root root ? 2.9K Dec 30 19:23 passwd\n'
            '-rw-r--r--. 1 root root unconfined_u:object_r:user_home_t:s0:c1,c2 81 Dec 30 19:01 my file\n'
            '-????????? ? ? ? ? ?            ? ? x\n'
        )
        output = jc.parsers.ls.parse(data, quiet=True)
        fields = ('filename', 'group', 'security_context', 'size', 'major_number', 'date')
        self.assertEqual([tuple(e.get(key) for key in fields) for e in output], [
            ('null', 'root', None, None, 1, 'Dec 27 02:13'),
            ('passwd', 'root', None, 2, None, 'Dec 30 19:23'),
            ('my file', 'root', 'unconfined_u:object_r:user_home_t:s0:c1,c2', 81, None, 'Dec 30 19:01'),
            ('? x', None, None, None, None, None)
        ])
        self.assertTrue(all('security_context' in e for e in output))

        # without -Z
        data = 'total 0\n-????????? ? ? ? ?            ? ? x\n-rw-r--r-- 1 root root 81 Dec 30 19:01 a:b:c 1\n'
        output = jc.parsers.ls.parse(data, quiet=True)
        self.assertEqual([e['filename'] for e in output], ['? x', 'a:b:c 1'])
        self.assertFalse(any('security_context' in e for e in output))


if __name__ == '__main__':
    unittest.main()
