# Inside the Traffic — Workshop Resources

Welcome to **Inside the Traffic**, a hands-on introduction to network traffic analysis and cybersecurity.

This repository contains the code and instructions used during the workshop. You can use it to repeat the demonstrations on your own computer.

## What you'll learn

- Capture and inspect network packets using Wireshark
- Understand ICMP and TCP traffic
- Observe the TCP three-way handshake
- Understand the difference between HTTP and HTTPS
- Investigate why unencrypted HTTP login data can be exposed
- Create and inspect network packets using Python and Scapy

## Repository contents

| File | Purpose |
|---|---|
| `lab_server.py` | Local HTTP login demonstration |
| `scapy_demo.py` | Create and inspect a packet using Scapy |
| `requirements.txt` | Python dependencies |
| `instructions/macOS.md` | Setup instructions for Mac |
| `instructions/windows.md` | Setup instructions for Windows |

## Requirements

- Python 3
- Wireshark
- A terminal or command prompt
- Internet connection for the external curl demonstration

## 1. Install Wireshark

Download Wireshark from:

https://www.wireshark.org/download.html

Follow the installation instructions for your operating system.

Windows users should install Npcap when prompted.

## 2. Explore ICMP traffic

Open Wireshark and select your loopback interface for a local ping test.

macOS:
```bash
ping -c 4 127.0.0.1
```

Windows:
```bash
ping -n 4 127.0.0.1
```

Use this Wireshark display filter:

```text
icmp
```

## 3. Explore TCP traffic

Start capturing on your active Wi-Fi interface.

Run:

```bash
curl -v --http1.1 https://example.com
```

In Wireshark, use:

```text
tcp.port == 443
```

To isolate initial TCP SYN packets:

```text
tcp.flags.syn == 1 && tcp.flags.ack == 0
```

Try identifying the SYN, SYN-ACK and ACK packets.

## 4. HTTP Password Investigation

This is a controlled demonstration using a local server on your own computer.

Clone or download this repository, then run:

```bash
python3 -m venv .venv
```

Activate the environment.

macOS:
```bash
source .venv/bin/activate
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the local server:

```bash
python lab_server.py
```

Open this address in your browser:

http://127.0.0.1:8000

Start Wireshark capturing on your loopback interface:

- macOS: `lo0`
- Windows: `Npcap Loopback Adapter`

Submit the demonstration credentials:

- Username: `demo_user`
- Password: `traffic123`

Apply this Wireshark display filter:

```text
tcp.port == 8000
```

Find the POST request and select:

**Right-click → Follow → TCP Stream**

Observe the form data transmitted over HTTP.

### Important

This demonstration intentionally uses unencrypted HTTP and fake credentials to explain why HTTPS matters.

Only use the supplied fake credentials. Do not enter real passwords or capture other people's private traffic.

## 5. Scapy Packet Demonstration

Run:

```bash
python scapy_demo.py
```

The program constructs and displays a packet. It does not transmit the packet.

## Useful Wireshark filters

| Filter | Purpose |
|---|---|
| `icmp` | ICMP traffic |
| `tcp` | TCP traffic |
| `tcp.port == 443` | TCP traffic using port 443 |
| `tcp.port == 8000` | Local login demonstration |
| `dns` | DNS traffic |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Initial TCP SYN packets |

## A note on safety

All practical exercises are intended for your own machine and authorized lab environments. Do not monitor other people's private traffic or scan networks without permission.

Happy packet hunting!

**Inside the Traffic — Cybersecurity Workshop**
