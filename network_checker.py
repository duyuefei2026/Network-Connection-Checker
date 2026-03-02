# Author: duyuefei2026
# License: MIT License

import socket
import sys

# Check network connectivity using the socket library
def check_network_socket():
    target_ip = "8.8.8.8"
    port = 53
    timeout = 5
    # Create socket object (AF_INET=IPv4, SOCK_STREAM=TCP)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        try:
            # Attempt to connect to the target IP and port
            s.connect((target_ip, port))
            return True
        except (socket.timeout, ConnectionRefusedError):
            # Explicit network disconnection errors: timeout/connection refused
            return False
        except Exception as e:
            # Other unexpected exceptions
            print(f"Network check error: {type(e).__name__}: {e}")
            sys.exit(1)

if __name__ == "__main__":
    print("Checking network connection...")
    if check_network_socket():
        print("Network is connected!")
    else:
        print("Network is not connected!")
