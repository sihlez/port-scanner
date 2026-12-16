# Simple Port Scanner - Checks if common ports are open on a host
import socket

def check_port(host, port):
    """Try to connect to one port, return True if open."""
    s = socket.socket()
    s.settimeout(2)
    try:
        s.connect((host, port))
        return True
    except:
        return False
    finally:
        s.close()

host = input("Enter a website (like google.com): ")
common_ports = [21, 22, 80, 443, 53, 8080]

for port in common_ports:
    status = "OPEN" if check_port(host, port) else "CLOSED"
    print(f"Port {port} is {status}")
