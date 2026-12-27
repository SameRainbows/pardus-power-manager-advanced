#!/usr/bin/env python3
from util import *
import os
import re
import sys
import subprocess
import json

GRUB_OSI_CFG = "/etc/default/grub.d/99-ppm.cfg"
LEGACY_GRUB_OSI_CONF = "/etc/default/grub.d/99-ppm.conf"
OSI_NAME_RE = re.compile(r"^[A-Za-z0-9 ._!+-]+$")

if len(sys.argv) < 2:
    sys.exit(0)

def write_settings(data):
    ctx = ""
    for section in data:
        if section == "osi":
            prefer = data["osi"].get("prefer", "")
            if prefer != "":
                if not isinstance(prefer, str) or not OSI_NAME_RE.fullmatch(prefer):
                    print("Invalid acpi_osi value", file=sys.stderr)
                    sys.exit(1)
                grub_cfg = "GRUB_CMDLINE_LINUX_DEFAULT=\"${GRUB_CMDLINE_LINUX_DEFAULT} acpi_osi=\\\"" + prefer + "\\\"\"\n"
                writefile(GRUB_OSI_CFG, grub_cfg)
            else:
                if os.path.isfile(GRUB_OSI_CFG):
                    os.unlink(GRUB_OSI_CFG)
            if os.path.isfile(LEGACY_GRUB_OSI_CONF):
                os.unlink(LEGACY_GRUB_OSI_CONF)
            subprocess.run(["grub-mkconfig", "-o", "/boot/grub/grub.cfg"])
            continue
        ctx += "[" + section + "]\n"
        for var in data[section]:
            ctx += str(var) + "=" + str(data[section][var]) +"\n"
        ctx += "\n"
    writefile("/etc/pardus/ppm.conf.d/99-ppm-settings.conf",ctx)


if sys.argv[1] == "save-config":
    write_settings(json.loads(sys.argv[2]))