# Network-Connection-Checker
A tool written in Python that checks whether the network is connected.

## Introduction
This simple Python script verifies network connectivity by sending a PING request to Google's public DNS server (8.8.8.8). It provides a quick and reliable way to check if your device has access to the internet, with no additional dependencies required.

## How It Works
The core logic of this tool is to send a PING packet to Google's public DNS server at 8.8.8.8 — a globally accessible server with high stability and availability. 
- If the server responds within the preset timeout period, the network is determined to be connected.
- If no response is received within the timeout period, the network is judged to be disconnected.

## Prerequisites
- Python 3.x installed on your system (compatible with Windows, macOS, and Linux)

## Run the Script
```bash
python network_checker.py
```

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.