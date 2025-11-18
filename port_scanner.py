import argparse
import re
import socket
import threading


def check_mac_address(mac: str) -> bool:
    """
    This function validates if a string is a valid MAC address.
    Parameters:
    mac (str): The string to validate.
    Returns:
    bool: True if the string is a valid MAC address, False otherwise.
    """
    mac_regex = '^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$|^([0-9A-Fa-f]{12})$'
    if re.match(mac_regex, mac):
        return True
    else:
        return False


def checkPort(hostname: str, PORT: str) -> bool:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(4)
        result = sock.connect((hostname, PORT))
        print(f"Port { PORT } is open")
        return True
    except socket.error as e:
        print(f"Port { PORT } is NOT open")
    finally:
        sock.close()
    return False


def checkRange(target: str, port_range: tuple):
    threads = []
    for port in range(*port_range):
        t = threading.Thread(target=checkPort, args=(target, port))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()


if __name__ == "__main__": 
    # HANDLE ARGUMENTS
    parser = argparse.ArgumentParser()
    parser.add_argument("--action", "-a", type=str, help="Action to perform -checkmac, checkport, checkrange-.")
    parser.add_argument("--ip", "-i", type=str, help="Target IP.")
    parser.add_argument("--mac", "-m", type=str, help="Target Mac Address.")
    parser.add_argument("--port", "-p", type=str, help="Target Port.")
    parser.add_argument("--portrange", "-pr", type=str, help="Port range: (start,end).")
    args = parser.parse_args()
    
    if args.action == "checkmac":
        print(check_mac_address(args.mac))
    if args.action == "checkport":
        checkPort(args.ip, args.port)
    if args.action == "checkrange":
        checkRange(args.ip, args.portrange)

