# Network-Connection-Checker
A tool written in Python that checks whether the network is connected.

## Introduction
This simple Python script verifies network connectivity by establishing a TCP connection to Google's public DNS server (8.8.8.8) on port 53. It provides a quick and reliable way to check if your device has access to the internet, with no additional dependencies required.

## How It Works
The core logic of this tool is to create a TCP socket connection to Google's public DNS server at 8.8.8.8 on port 53 — the standard port for DNS services, which is always open on Google's DNS servers. 
- If the connection is successfully established within the preset timeout period, the network is determined to be connected.
- If the connection fails (timeout or connection refused), the network is judged to be disconnected.

## Prerequisites
- Python 3.x installed on your system (compatible with Windows, macOS, and Linux)

## Run the Script
```bash
python network_checker.py
```

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.