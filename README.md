# CyberSecurity Toolkit

A collection of custom Python scripts and automation utilities for cybersecurity tasks, system auditing, and network exploration.

## Included Scripts

* **CISLINUXAUDITOR.py**: An automated compliance auditing tool that checks Linux systems against CIS Benchmarks (kernel modules, system controls, SSH config, password aging policies, and critical file permissions).
* **CRYPTO.py**: A utility script implementing cryptographic functions or analysis operations.
* **DNSRESOLVER.py**: A DNS lookup and resolution utility.
* **METADATA.py**: A script for extracting and analyzing file or document metadata.
* **PACKETSNIFFER.py**: A network monitoring tool designed to capture and inspect packet traffic.
* **PASSWORDCRACKER.py**: A script demonstrating password hashing and dictionary-based evaluation concepts.
* **PORTSCANNER.py**: A network port scanning utility to map open ports and active services on a target.

## Usage

Clone the repository and run any script using Python 3 with root/administrator privileges where required (especially for auditing and packet sniffing):

```bash
python3 <script_name>.py
