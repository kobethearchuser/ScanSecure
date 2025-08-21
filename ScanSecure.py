import socket
import concurrent.futures

def scan_port(ip_address, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)  # Add a timeout to prevent hanging
        result = sock.connect_ex((ip_address, port))
        if result == 0:
            return f"Port {port} is OPEN"
        else:
            return f"Port {port} is CLOSED or FILTERED"
    except socket.error as e:
        return f"Error scanning port {port}: {e}"
    finally:
        sock.close()

def main():
    try:
        target_ip = input("Enter target IP address: ")
        # Validate IPv4 format
        socket.inet_aton(target_ip)

        start_port = int(input("Enter start port: "))
        end_port = int(input("Enter end port: "))

        if not (0 <= start_port <= 65535 and 0 <= end_port <= 65535 and start_port <= end_port):
            raise ValueError("Invalid port range.")

        print(f"Starting port scan on {target_ip} from {start_port} to {end_port}...")

        with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
            futures = [executor.submit(scan_port, target_ip, port) for port in range(start_port, end_port + 1)]

            results = []
            for future in concurrent.futures.as_completed(futures):
                results.append(future.result())

            # Sort results by port number
            for line in sorted(results, key=lambda x: int(x.split()[1])):
                print(line)

    except ValueError as ve:
        print(f"Input error: {ve}")
    except socket.error:
        print("Invalid IP address format")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
