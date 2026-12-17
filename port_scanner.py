import socket

def scan_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((target, port))
    sock.close()
    return result == 0

def scan_range(target, start_port, end_port):
    print(f"\nScanning {target} from port {start_port} to {end_port}...\n")
    open_ports = []

    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            print(f"[OPEN] Port {port}")
            open_ports.append(port)

    print(f"\nScan complete. {len(open_ports)} open port(s) found.")
    return open_ports

print("=== Python Port Scanner ===")
target = input("Enter target IP (use 127.0.0.1 for your own PC): ")
start_port = int(input("Enter start port (e.g. 1): "))
end_port = int(input("Enter end port (e.g. 1024): "))

scan_range(target, start_port, end_port)