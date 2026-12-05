
# macOS Setup

## Requirements
- Python 3
- Wireshark
- Terminal

## Check Python
```bash
python3 --version
```

## Install Wireshark
Download from https://www.wireshark.org/download.html

## Install project dependencies
From the repository folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the login lab
```bash
python lab_server.py
```

Open http://127.0.0.1:8000

## Run the Scapy demo
```bash
python scapy_demo.py
```

## Wireshark interfaces
- For localhost traffic: lo0
- For external website traffic: your active Wi-Fi interface
