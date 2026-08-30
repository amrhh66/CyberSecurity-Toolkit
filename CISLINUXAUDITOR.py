import argparse
import os
from pathlib import Path
import re
import subprocess
import sys

def check_root_privileges():    
    if os.geteuid() != 0:
        print("[!] Error: This script must be run as root (sudo).")
        sys.exit(1)
    else:
        pass

CIS_CHECKS = [
    {
        "id": "1.1.1.1",
        "name": "Disable Mounting of cramfs Filesystems",
        "type": "command",
        "target": "modprobe -n -v cramfs",
        "expected": "install /bin/true",
        "remediation": "echo 'install cramfs /bin/true' >> /etc/modprobe.d/cramfs.conf"
    },
    {
        "id": "1.5.4",
        "name": "Disable Core Dumps",
        "type": "command",
        "target": "sysctl fs.suid_dumpable",
        "expected": "fs.suid_dumpable = 0",
        "remediation": "sysctl -w fs.suid_dumpable=0"
    },
    {
        "id": "5.2.12",
        "name": "Ensure SSH PermitRootLogin is Disabled",
        "type": "file",
        "target": "/etc/ssh/sshd_config",
        "expected": "PermitRootLogin no",
        "remediation": "Edit /etc/ssh/sshd_config and set 'PermitRootLogin no'"
    },
    {
        "id": "5.4.1.1",
        "name": "Ensure Password Maximum Age is Configured",
        "type": "file",
        "target": "/etc/login.defs",
        "expected": "PASS_MAX_DAYS 90",
        "remediation": "Edit /etc/login.defs and set PASS_MAX_DAYS to 90 or less"
    },
    {
        "id": "6.1.2",
        "name": "Ensure /etc/shadow Permissions are Configured",
        "type": "file",
        "target": "/etc/shadow",
        "expected": "permissions: 600 or stricter",
        "remediation": "chmod 600 /etc/shadow"
    }
]

total_checks = 0
passed_checks = 0
failed_checks = 0
audit_results = []

check_root_privileges()

for benchmark in CIS_CHECKS:
    total_checks += 1
    check_id = benchmark["id"]
    name = benchmark["name"]
    check_type = benchmark["type"]
    target = benchmark["target"]
    expected = benchmark["expected"]

    if check_type == "command":
        result = subprocess.run(
            target, 
            shell=True, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True
        )
        output_value = result.stdout.strip()
        if expected in output_value:
            passed_checks += 1
            audit_results.append(name + " : " + check_id + " Verified!")
        else:
            failed_checks += 1
            audit_results.append(name + " : " + check_id + " Unverified!")

    elif check_type == "file":
        if target == "/etc/shadow":
            if os.path.exists(target):
                file_stat = os.stat(target)
                file_perms = oct(file_stat.st_mode & 0o777)
                if file_perms in ["0o600", "0o0", "0o000", "0o400"]:
                    passed_checks += 1
                    audit_results.append(name + " : " + check_id + " Verified!")
                else:
                    failed_checks += 1
                    audit_results.append(name + " : " + check_id + " Unverified!")
            else:
                failed_checks += 1
                audit_results.append(name + " : " + check_id + " Unverified!")
        else:
            if os.path.exists(target):
                with open(target, "r") as f:
                    file_content = f.read()
                    matched = False
                    for line in file_content.splitlines():
                        line = line.strip()
                        if line.startswith("#"):
                            continue
                        parts = line.split()
                        if target == "/etc/login.defs":
                            if len(parts) >= 2 and parts[0] == "PASS_MAX_DAYS" and int(parts[1]) <= 90:
                                matched = True
                                break
                        else:
                            if expected in line:
                                matched = True
                                break
                    if matched:
                        passed_checks += 1
                        audit_results.append(name + " : " + check_id + " Verified!")
                    else:
                        failed_checks += 1
                        audit_results.append(name + " : " + check_id + " Unverified!")
            else:
                failed_checks += 1
                audit_results.append(name + " : " + check_id + " Unverified!")

if total_checks > 0:
    compliance_score = (passed_checks / total_checks) * 100
else:
    compliance_score = 0.0

print("\n" + "="*50)
print(" LINUX HARDENING AUDIT REPORT")
print("="*50)
print(f"Total Checks Run : {total_checks}")
print(f"Passed           : {passed_checks}")
print(f"Failed           : {failed_checks}")
print(f"Compliance Score : {compliance_score:.1f}%")
print("="*50)

print("\n--- Detailed Results ---")
for result in audit_results:
    print(result)

print("\n--- Remediation Steps for Failures ---")
for check in CIS_CHECKS:
    for res in audit_results:
        if check["id"] in res and "Unverified!" in res:
            print(f"\n[!] Fix for {check['id']} ({check['name']}):")
            print(f"    Run: {check['remediation']}")

print("="*50)