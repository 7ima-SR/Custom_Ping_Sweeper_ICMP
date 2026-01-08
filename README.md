# 📡 ICMP Ping Sweeper Tool

A powerful **Python-based ICMP Ping Sweeper** built using **Scapy**, designed to scan network ranges and discover live hosts via ICMP Echo Requests.

![Built With](https://img.shields.io/badge/Built%20With-Python-blue?style=flat-square)
![Library](https://img.shields.io/badge/Library-Scapy-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)
![Author](https://img.shields.io/badge/Author-Hima-red?style=flat-square)

---

## 🚀 Features

- 🌐 Network scanning using CIDR notation  
- 📡 ICMP Echo Request (Ping) discovery  
- ⚡ Fast and lightweight scanning  
- 🎨 ASCII banner with `pyfiglet`  
- 🎨 Colored terminal output using `termcolor`  
- 🔇 Suppresses Scapy MAC address warnings  
- 🛡️ Robust error handling using `try / except`

---

## 📦 Requirements

- Python **3.7+**
- Root privileges (required for ICMP packets)

### Install dependencies

```bash
pip install scapy termcolor pyfiglet
```
- ⚠️ On Linux systems, run the tool with sudo

---

## 🧠 Usage

```bash
sudo python3 icmpSweeper.py <NETWORK>
```

---

## ✅ Arguments

| Argument  | Description                                | Example         |
|----------|--------------------------------------------|-----------------|
| `network` | Target network in CIDR notation (Required) | 192.168.1.0/24  |

---

## 🔍 Example

```bash
sudo python3 icmpSweeper.py 192.168.1.0/24
```

---


## 🖼️ Example Output

```bash
 ___ ____ __  __ ____    ______        _______ _____ ____  _____ ____  
|_ _/ ___|  \/  |  _ \  / ___\ \      / / ____| ____|  _ \| ____|  _ \ 
 | | |   | |\/| | |_) | \___ \\ \ /\ / /|  _| |  _| | |_) |  _| | |_) |
 | | |___| |  | |  __/   ___) |\ V  V / | |___| |___|  __/| |___|  _ < 
|___\____|_|  |_|_|     |____/  \_/\_/  |_____|_____|_|   |_____|_| \_\

[*] Starting ICMP Ping Sweep on 192.168.1.0/24

[+] 192.168.1.1 is UP
[-] 192.168.1.2 is DOWN
[+] 192.168.1.6 is UP

[*] Scan completed.
```

---

## ⚙️ How It Works

- Parses the target network using ipaddress

- Sends ICMP Echo Requests with Scapy

- Waits for replies using a timeout

- Marks hosts as UP or DOWN

- Suppresses MAC address warnings

+ Handles runtime errors safely

---

## ⚠️ Disclaimer

- This tool is for educational and authorized security testing only. Do not scan networks without proper permission.

---

## 📜 License

- This project is licensed under the MIT License.

## 📧 Contact

- Made with ❤️ by 7ima-SR

- 🌐 Website: https://ibrahim-elsaied.netlify.app/