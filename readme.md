# Network Configuration Automation Framework

A production-ready automation suite for Cisco IOS devices, utilizing Python-based Infrastructure as Code (IaC) principles to streamline network lifecycle management, configuration deployment, and health monitoring.

---

## Overview

This project provides a modular framework for managing network infrastructure at scale. By decoupling technical configurations from execution logic, it allows for consistent environment replication, rapid security patching, and automated diagnostic reporting.

### Core Capabilities

*   **Automated Configuration Deployment**: Utilize Netmiko for secure, multipoint configuration pushes via SSH.
*   **Infrastructure as Code (IaC)**: Devices and credentials are managed through structured YAML inventory files.
*   **Continuous Health Monitoring**: Shell-based connectivity and latency verification with automated logging.
*   **Security Baseline Enforcement**: Standardized templates for SSHv2, port security, and AAA-lite configurations.

---

## Logical Architecture

The framework is divided into three functional layers:

1.  **Orchestration Layer**: Python and Bash scripts that execute tasks and handle errors.
2.  **Configuration Layer**: Text templates containing Cisco IOS CLI commands.
3.  **Data Layer**: YAML files containing hardware-specific metadata (IP addresses, credentials).

---

## Getting Started

### Prerequisites

*   Python 3.8 or higher.
*   Reliable SSH access to target network devices.
*   Bash-compatible terminal (Linux, macOS, or Git Bash for Windows).

### Installation

Clone the repository and install the required Python dependencies:

```bash
pip install -r requirements.txt
```

### Configuration and Inventory

1.  Update the `inventory.yaml` file with your device specific details.
2.  Populate `configs/base_config.txt` with the intended CLI commands.

---

## Operational Guide

### Deployment Execution

The deployment script establishes SSH sessions with all devices listed in the inventory and applies the base configuration.

```bash
python scripts/deploy_config.py
```

**Example Deployment Output:**
```text
[*] Connecting to core-switch-01 (192.168.1.10)...
[+] Connected to core-switch-01. Sending configurations...
[!] Output from core-switch-01:
config term
Enter configuration commands, one per line. End with CNTL/Z.
switch(config)# hostname core-switch-01
switch(config)# interface GigabitEthernet0/1
switch(config-if)# description Uplink to Core
switch(config-if)# end

[+] Successfully configured core-switch-01.

Process complete. Press Enter to exit...
```

### Network Monitoring

The health monitoring script performs ICMP latency tests and generates a localized report for connectivity status.

```bash
bash scripts/monitor_health.sh
```

**Example Monitoring Output:**
```text
[*] Checking connectivity to 192.168.1.10... UP (Latency: 1.25ms)
[*] Checking connectivity to 192.168.1.11... UP (Latency: 1.42ms)
[*] Checking connectivity to 8.8.8.8... UP (Latency: 12.1ms)
Report saved to health_report.txt

Process complete. Press Enter to exit...
```

---

## Security Best Practices

This framework encourages a security-first approach to network management:

*   **Transport Security**: All configuration pushes are performed over SSHv2.
*   **Credential Management**: It is recommended to use environment variables or a dedicated vault for production credentials rather than hard-coding in YAML.
*   **Access Control**: Includes templates for disabling unprotected services (HTTP/Telnet) and implementing Layer 2 port security.

---

## Technology Stack

*   **Language**: Python 3.x
*   **Automation Library**: Netmiko
*   **Data Format**: YAML
*   **Scripting**: POSIX Bash
*   **Target OS**: Cisco IOS / IOS-XE

---

*Network Configuration Automation Framework - Professional Implementation Guide.*