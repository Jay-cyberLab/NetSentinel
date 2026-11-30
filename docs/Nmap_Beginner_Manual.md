# Nmap Beginner Manual

**A practical, plain-language guide to network discovery and port scanning**  
**Companion resource for the NetSentinel project**  
Version 1.0 | Updated 30 November 2026

---

## 1. What is Nmap?

Nmap stands for **Network Mapper**. It is a free, open-source tool used for network discovery and security auditing. It can help an administrator or authorized security tester discover which hosts are reachable, which ports appear open, what services are running, and (when the evidence allows) which operating system a host may be using.

Nmap sends network probes and interprets the replies. It does not have magical access to a target: firewalls, routing, packet loss, service configuration, and the location from which the scan is run can all affect the results.

### Why do people use it?

- **Asset inventory:** find devices and services on an approved network.
- **Exposure checks:** identify services that should not be reachable.
- **Troubleshooting:** check whether a host or port responds from a particular network location.
- **Security assessments:** collect information about services and versions for a scoped, authorized assessment.
- **Change verification:** compare results before and after a network or firewall change.

Nmap is a measurement and discovery tool. An open port is not, by itself, proof of a vulnerability.

## 2. Important network basics

### IP addresses and hostnames

An IP address identifies a network interface, for example `192.168.1.10`. A hostname such as `server.example.test` can be resolved through DNS to one or more IP addresses. A name may resolve differently over time or from different networks.

### Ports and services

A port is a numbered communication endpoint used by network software. TCP and UDP each have their own port space. A service may use a conventional port, but it can also be configured to use a different one. Therefore, a port number is a clue, not proof of which application is running.

| Port | Common service | Typical use |
|---:|---|---|
| 22/TCP | SSH | Secure remote administration |
| 25/TCP | SMTP | Mail transfer |
| 53/TCP and UDP | DNS | Domain name service |
| 80/TCP | HTTP | Web traffic |
| 123/UDP | NTP | Time synchronization |
| 443/TCP | HTTPS | Encrypted web traffic |
| 445/TCP | SMB | Windows file and printer sharing |
| 3306/TCP | MySQL | Database service |
| 3389/TCP | RDP | Remote desktop |

These are common conventions. Confirm the actual service with version detection and with the service owner.

### TCP and UDP

- **TCP** is connection-oriented. A TCP connection normally begins with a three-step handshake: SYN, SYN/ACK, ACK.
- **UDP** is connectionless. It does not use that TCP handshake, and many UDP services do not reply to arbitrary probes. UDP scans can therefore take longer and can produce ambiguous results.

## 3. Use Nmap responsibly

Only scan systems that you own or for which you have explicit permission. Before a scan, define:

1. **Scope:** exact hostnames, IP addresses, or network ranges that are approved.
2. **Purpose:** what question the scan should answer.
3. **Timing:** when scanning is allowed, especially on production systems.
4. **Intensity:** which scan types, ports, scripts, and rate are permitted.
5. **Limits:** excluded systems, maximum scan rate, and who to contact if something goes wrong.

Do not assume that a system is fair game because it is reachable or publicly accessible. Nmap scans can create logs, alerts, load, or service disruption. Aggressive options and some scripts are more intrusive than basic discovery.

For learning, use your own computer, a deliberately vulnerable local lab, or a training environment whose rules explicitly allow scanning. The examples in this manual use the local loopback address `127.0.0.1`.

## 4. Install and check Nmap

On Kali Linux, Nmap is commonly available through the package manager:

```bash
sudo apt update
sudo apt install nmap
nmap --version
```

To see the built-in help:

```bash
nmap -h
man nmap
```

Package versions and options can vary. Consult the official Nmap documentation for the version installed on your system.

## 5. Basic command structure

The general pattern is:

```bash
nmap [scan-options] [port-options] <target>
```

A target can be an IP address or a hostname. For example, a basic scan of your own machine is:

```bash
nmap 127.0.0.1
```

By default, Nmap scans a selection of commonly used TCP ports. It first performs host discovery unless an option changes that behavior.

### Host discovery only

```bash
nmap -sn 127.0.0.1
```

`-sn` asks Nmap to discover whether the host appears reachable without doing a port scan. Discovery probes may be blocked, so a host that does not respond is not necessarily powered off.

### Skip host discovery

```bash
nmap -Pn 127.0.0.1
```

`-Pn` tells Nmap to skip the usual host discovery stage and attempt the requested scan against the target. It does not mean that the target is guaranteed to be online.

## 6. Common scan types

Choose a scan type based on the goal, the protocol, the permissions available, and the approved scope.

### TCP SYN scan: `-sS`

```bash
nmap -sS 127.0.0.1
```

Nmap sends TCP SYN probes and interprets the replies without completing a normal TCP connection for each open port. This is often called a half-open scan. It generally needs raw-packet privileges on Linux. It is detectable; the word "stealth" does not mean invisible.

### TCP Connect scan: `-sT`

```bash
nmap -sT 127.0.0.1
```

This uses the operating system's normal connection call and completes TCP connections. It is useful when raw-packet privileges are unavailable. A completed connection may be more visible to the target application or its logs.

### UDP scan: `-sU`

```bash
nmap -sU -p 53,123 127.0.0.1
```

This checks selected UDP ports. The example selects DNS and NTP ports on the local machine. UDP scans can be slower, and a result of `open|filtered` means Nmap could not distinguish an open service from filtering based on the available responses.

### ACK scan: `-sA`

```bash
nmap -sA -p 22,80,443 127.0.0.1
```

An ACK scan is primarily used to help understand firewall filtering behavior. It does **not** identify ports as open in the same way as a SYN or connect scan. Its results should be interpreted as reachability/filtering information.

## 7. Choosing ports

Port selection and scan type are separate choices.

| Option | Meaning |
|---|---|
| `-p 22` | Scan TCP port 22 |
| `-p 22,80,443` | Scan the listed ports |
| `-p 1-1024` | Scan TCP ports 1 through 1024 |
| `-p-` | Scan TCP ports 1 through 65535 |
| `-F` | Fast scan: scan a smaller set of common ports |
| `--top-ports 100` | Scan the 100 most common ports in Nmap's port-frequency data |

Examples:

```bash
nmap -p 22,80,443 127.0.0.1
nmap -p- 127.0.0.1
nmap -sT -p- 127.0.0.1
```

`-p-` is an all-TCP-ports selection when used by itself as shown. It is not an instruction to scan every UDP port. A complete port range can take substantially longer than a fast scan.

## 8. Service and operating system detection

### Service and version detection: `-sV`

```bash
nmap -sV 127.0.0.1
```

Nmap sends additional probes to open or potentially open ports to identify the service and, when possible, its product and version. Results are fingerprints and best-effort identifications; they are not a guarantee that a software version has been identified perfectly.

### Operating system detection: `-O`

```bash
sudo nmap -O 127.0.0.1
```

Nmap compares network-response characteristics with known fingerprints and reports an OS guess when it has enough evidence. Results can be uncertain, particularly when few ports respond or network devices alter traffic.

### Aggressive detection: `-A`

```bash
nmap -A 127.0.0.1
```

`-A` enables several features together: OS detection, version detection, default NSE script scanning, and traceroute. It does **not** mean "scan all ports". It can generate more traffic and run scripts that may be intrusive, so use it only when the scope permits it.

## 9. Nmap Scripting Engine (NSE)

The Nmap Scripting Engine extends Nmap with scripts for tasks such as discovery, service checks, and certain vulnerability checks. Scripts are grouped into categories. Some are designed to be safe and lightweight; others are intrusive, exploit-related, or may cause service impact.

The default script option is:

```bash
nmap -sC 127.0.0.1
```

Use NSE scripts only after reading what the selected scripts do and confirming that they are permitted by the engagement scope. Do not treat a script category or a reported finding as proof that a system is exploitable. This beginner manual intentionally avoids exploit and brute-force instructions.

## 10. Understanding scan results

Nmap's port states describe what Nmap can infer from the vantage point and probes used. They are not permanent properties of a port.

| State | Beginner-friendly meaning |
|---|---|
| `open` | An application appears to be accepting connections or packets on the port. |
| `closed` | The host responded, but no application appears to be listening on that port. |
| `filtered` | A firewall or network filter prevents Nmap from deciding whether the port is open or closed. |
| `unfiltered` | The port is reachable, but this scan type cannot determine open versus closed. |
| `open|filtered` | Nmap cannot distinguish an open port from a filtered one. |
| `closed|filtered` | Nmap cannot distinguish a closed port from a filtered one. |

A sample result line might look like this:

```text
PORT    STATE  SERVICE
22/tcp  open   ssh
80/tcp  closed http
443/tcp filtered https
```

This is illustrative output, not the result of a real scan. The service name is generally a conventional mapping until additional probes identify the running application.

### Questions to ask when reading output

- Which target and IP address were actually scanned?
- Which protocol is shown: TCP or UDP?
- Which ports are open, closed, or filtered?
- Was version detection enabled?
- Did Nmap report a limitation, warning, or incomplete scan?
- Was the scan run from a network location that represents the access path you care about?

## 11. Save scan output

Nmap can save results in different formats:

```bash
nmap -oN scan.txt 127.0.0.1
nmap -oX scan.xml 127.0.0.1
nmap -oA scan_results 127.0.0.1
```

- `-oN` saves normal human-readable output.
- `-oX` saves XML, useful for tools that process scan results.
- `-oA` saves output in several major formats using the given filename prefix.

Store reports securely. Scan output can reveal internal hostnames, addresses, software versions, and network structure.

## 12. Common problems

| Symptom | Possible explanation / next check |
|---|---|
| `nmap: command not found` | Install Nmap or check that it is in `PATH`. |
| SYN scan reports a privilege problem | SYN scans generally need raw-packet privileges. Check the local permissions and approved execution method. |
| Host appears down | Discovery probes may be blocked. Confirm the target and scope before considering `-Pn`. |
| Many ports show `filtered` | A firewall, route, or packet filter may be blocking probes or replies. |
| UDP scan is slow | UDP often produces no response; rate limiting and timeouts can extend scan duration. |
| Service name looks unexpected | Services can run on non-standard ports. Consider authorized version detection. |
| DNS gives an unexpected IP | DNS can return multiple or changing records. Verify the resolved address before scanning. |

Do not respond to errors by blindly increasing scan intensity. Re-check the target, authorization, route, firewall behavior, and the exact question the scan needs to answer.

## 13. How NetSentinel uses Nmap

NetSentinel is a Python learning project that builds Nmap command arguments, validates input, resolves hostnames to IPv4, asks the user to confirm the resolved address, runs Nmap, displays results, and can save a text report.

The current project menu maps to these scan modes:

| NetSentinel option | Nmap arguments | Purpose |
|---|---|---|
| Quick Scan | `-F` | Smaller selection of common TCP ports |
| Service Detection | `-sV` | Identify services and versions on the selected/default ports |
| Custom Port Scan | `-p <ports>` | Scan the ports entered by the user |
| TCP Connect Scan | `-sT` | TCP connect-based port scan |
| SYN Scan | `-sS` | TCP SYN port scan |
| Aggressive Detection | `-A` | OS, version, default scripts, and traceroute |
| All TCP Ports Scan | `-p-` | Select TCP ports 1 through 65535 |

For modes that do not specify `-sS` or `-sT`, Nmap's default TCP scan method depends on available privileges and target conditions. NetSentinel's current DNS resolver selects an IPv4 result and displays it for confirmation; it does not yet offer a chooser for multiple DNS answers. The application is a wrapper around selected Nmap features, not a replacement for the full Nmap tool.

## 14. A sensible beginner learning path

1. Learn IP addresses, TCP, UDP, and ports.
2. Practice host discovery on your own machine or lab.
3. Compare `-sT` and `-sS` in an authorized lab.
4. Learn to select a small port range before using `-p-`.
5. Add `-sV` and learn to interpret service fingerprints carefully.
6. Study `-O` and NSE only after understanding the extra traffic and impact.
7. Save reports and compare them after making a configuration change.

The best scan is not the most aggressive scan. It is the least intrusive scan that answers the authorized question reliably.

## 15. Official learning resources

Use the official Nmap documentation as the source of truth for detailed options and version-specific behavior:

- Nmap project and downloads: <https://nmap.org/>
- Official Nmap Reference Guide: <https://nmap.org/book/man.html>
- Port scanning overview: <https://nmap.org/book/port-scanning.html>
- Port scanning techniques: <https://nmap.org/book/man-port-scanning-techniques.html>
- Port states and basics: <https://nmap.org/book/man-port-scanning-basics.html>
- Service/version detection: <https://nmap.org/book/man-version-detection.html>
- OS detection: <https://nmap.org/book/man-os-detection.html>
- Host discovery: <https://nmap.org/book/man-host-discovery.html>
- Nmap Scripting Engine: <https://nmap.org/book/nse.html>
- NSE usage and categories: <https://nmap.org/book/nse-usage.html>

**Disclaimer:** This manual is educational. Nmap behavior depends on its version, operating system, privileges, network path, target response, and selected options. Always follow applicable laws, organizational policies, and written authorization.
