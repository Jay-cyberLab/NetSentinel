
# 🛡️ NetSentinel

### Network Reconnaissance Assistant

NetSentinel is a Python-based network reconnaissance tool
that uses Nmap to perform basic network scanning and
service discovery.

Built for learning network security, Python automation,
and authorized cybersecurity assessments.

---

## 🚀 Features

- Professional terminal interface
- Authorization confirmation
- IP address validation
- Quick network scanning
- Service and version detection
- Custom port scanning
- Nmap integration using Python subprocess
- DNS resolution for domain names and hostnames
- IPv4 address and hostname validation
- Resolved IP confirmation before scanning
- Seven Nmap scanning options
- Real-time scan status display
- Scan result display using Rich
- Timestamped text report generation
- Original target and resolved IP included in reports
- Error handling for failed scans and timeouts

## 🛠️ Technologies Used

- Python 3
- Nmap
- Kali Linux
- Git & GitHub

## 📁 Project Structure
NetSentinel/
│
├── src/
│   ├── __init__.py
│   ├── netsentinel.py
│   ├── scanner.py
│   ├── validator.py
│   ├── reporter.py
│   └── interface.py
├── docs/
│   ├── Nmap_Beginner_Manual.md
│   └── Nmap_Beginner_Manual.pdf│
├── reports/
├── screenshots/
├── README.md
├── requirements.txt
└── .gitignore

## ⚙️ Installation

### 1. Clone the repository

git clone YOUR_REPOSITORY_URL

### 2. Enter the project directory

cd NetSentinel

### 3. Install Nmap

sudo apt update
sudo apt install nmap -y

### 4. Run NetSentinel

python3 -m src.netsentinel

## 💻 Usage

1. Launch NetSentinel.
2. Confirm authorization.
3. Enter the target IP address.
4. Select a scan option.
5. Review the scan results.


### Available Scanning Options

NetSentinel currently supports the following Nmap scanning modes:

| Option | Scan Type | Nmap Command | Description |
|---|---|---|---|
| 1 | Quick Scan | `nmap -F` | Fast scan of common ports |
| 2 | Service and Version Detection | `nmap -sV` | Identify services and software versions |
| 3 | Custom Port Scan | `nmap -p` | Scan user-specified ports |
| 4 | TCP Connect Scan | `nmap -sT` | Scan ports using TCP connections |
| 5 | SYN Scan | `nmap -sS` | Perform SYN-based TCP scanning |
| 6 | Aggressive Detection | `nmap -A` | OS detection, version detection, scripts and traceroute |
| 7 | All TCP Ports Scan | `nmap -p-` | Scan TCP ports 1–65535 |

Option 8 is used to exit NetSentinel.


## Learning Resources

Want to learn Nmap?

We have included a beginner-friendly manual
covering network scanning, ports, protocols,
scan techniques, service detection and more.

- [Nmap Beginner Manual (PDF)](docs/Nmap_Beginner_Manual.pdf)
- [Nmap Beginner Manual (Markdown)](docs/Nmap_Beginner_Manual.md)

## 🏗️ Project Architecture

NetSentinel follows a modular Python architecture
to keep different responsibilities separated.

| Module | Responsibility |
|---|---|
| netsentinel.py | Main application entry point |
| interface.py | Terminal UI and user interaction |
| scanner.py | Nmap command execution |
| validator.py | IP and port validation |
| reporter.py | Scan report generation |

This structure improves code readability,
maintainability, and future development.

## 🔒 Disclaimer

NetSentinel is intended for educational purposes
and authorized security assessments only.

Only scan systems you own or have explicit permission
to assess.

The developer is not responsible for misuse of this tool.

## 👨‍💻 Author

Developed as a personal cybersecurity project.

## 📌 Project Status

Version: 1.0

Status: Under Development
