import socket
from typing import List


# Only these targets are allowed for this assignment
AUTHORIZED_TARGETS = ["localhost", "127.0.0.1", "scanme.nmap.org"]


def is_authorized_target(target: str) -> bool:
    """
    Checks if the target is one of the authorized targets.
    """

    return target.lower() in AUTHORIZED_TARGETS


def scan_port(target: str, port: int, timeout: float = 1.0) -> bool:
    """
    Attempts to connect to a specific port on the target host.

    Returns True if the port is open.
    Returns False if the port is closed or unreachable.
    """

    try:
        # Create an IPv4 TCP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as scanner_socket:
            # Set timeout so the scanner does not hang too long
            scanner_socket.settimeout(timeout)

            # connect_ex returns 0 if the connection succeeds
            result = scanner_socket.connect_ex((target, port))

            return result == 0

    except socket.gaierror:
        print("Error: Hostname could not be resolved.")
        return False

    except socket.error as error:
        print(f"Socket error on port {port}: {error}")
        return False

    except Exception as error:
        print(f"Unexpected error on port {port}: {error}")
        return False


def scan_ports(target: str, ports: List[int]) -> List[int]:
    """
    Scans a list of ports on the target host.

    Returns a list of open ports.
    """

    open_ports = []

    print(f"\nScanning target: {target}")
    print(f"Ports being scanned: {ports}")
    print("-" * 40)

    for port in ports:
        if scan_port(target, port):
            print(f"Port {port} is open")
            open_ports.append(port)
        else:
            print(f"Port {port} is closed")

    return open_ports


def get_valid_port(prompt: str) -> int:
    """
    Gets a valid port number from the user.
    Valid ports range from 1 to 65535.
    """

    while True:
        try:
            port = int(input(prompt))

            if 1 <= port <= 65535:
                return port

            print("Please enter a port between 1 and 65535.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_port_range() -> List[int]:
    """
    Gets a starting and ending port from the user
    and creates a list of ports in that range.
    """

    start_port = get_valid_port("Enter starting port: ")
    end_port = get_valid_port("Enter ending port: ")

    if start_port > end_port:
        print("Error: Starting port cannot be greater than ending port.")
        return []

    return list(range(start_port, end_port + 1))


def get_selected_ports() -> List[int]:
    """
    Gets selected ports from the user.

    Example input:
    21,22,80,443
    """

    while True:
        port_input = input("Enter selected ports separated by commas: ").strip()

        if not port_input:
            print("Error: Port list cannot be empty.")
            continue

        try:
            ports = []

            # Split the input by commas and validate each port
            for item in port_input.split(","):
                port = int(item.strip())

                if 1 <= port <= 65535:
                    ports.append(port)
                else:
                    print("Error: Ports must be between 1 and 65535.")
                    break
            else:
                # Remove duplicates and sort the ports
                return sorted(set(ports))

        except ValueError:
            print("Invalid input. Please enter numbers separated by commas.")


def main():
    """
    Main program function.
    Gets user input, validates it, and starts the port scan.
    """

    print("Python Port Scanner")
    print("Only scan systems you are authorized to test.")
    print("Authorized targets: localhost, 127.0.0.1, scanme.nmap.org")
    print("-" * 40)

    target = input("Enter target host: ").strip().lower()

    if not target:
        print("Error: Target host cannot be empty.")
        return

    # Check if the target is allowed before scanning
    if not is_authorized_target(target):
        print("Error: Unauthorized target.")
        print("With this scanner, you may only scan:")
        print("- localhost")
        print("- 127.0.0.1")
        print("- scanme.nmap.org")
        return

    print("\nChoose scan type:")
    print("1. Scan a port range")
    print("2. Scan selected ports")

    choice = input("Enter your choice, 1 or 2: ").strip()

    if choice == "1":
        ports = get_port_range()

    elif choice == "2":
        ports = get_selected_ports()

    else:
        print("Error: Invalid choice. Please choose 1 or 2.")
        return

    if not ports:
        print("No valid ports to scan.")
        return

    try:
        open_ports = scan_ports(target, ports)

        print("\nScan complete.")
        print("-" * 40)

        if open_ports:
            print("Open ports found:")
            for port in open_ports:
                print(f"- Port {port}")
        else:
            print("No open ports found.")

    except KeyboardInterrupt:
        print("\nScan stopped by user.")

    except Exception as error:
        print(f"Unexpected program error: {error}")


if __name__ == "__main__":
    main()