import scripts.network_devices as network_devices
import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor
# Scans devices for open ports

PORTS = { # Default/common ports to check
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 135: "Windows RPC", 139: "NetBIOS",
    143: "IMAP", 443: "HTTPS", 445: "SMB file sharing",
    515: "LPD printing", 548: "Apple file sharing", 554: "RTSP camera",
    631: "IPP printing", 1883: "MQTT smart home", 3306: "MySQL",
    3389: "Remote Desktop", 5000: "UPnP or web app", 5432: "PostgreSQL",
    5900: "VNC remote control", 8000: "Alternate web", 8008: "Chromecast",
    8080: "Alternate web", 8443: "Alternate HTTPS", 9100: "Printer",
    32400: "Plex", 62078: "iPhone sync",
}

# Port scanning specific devices, using functions from network_devices.py
def get_devices():
    devices = network_devices.find_devices()
    ips = sorted(devices, key=ipaddress.ip_address)
    names = network_devices.get_names(ips)

    lines = [f"{'#':<4}{'Name':<30}{'Maker':<25}{'IP':<17}{'MAC':<19}"]
    for number, ip in enumerate(ips, start=1):
        mac = devices[ip]
        maker = network_devices.get_maker(mac)
        name = names[ip]
        lines.append(f"{number:<4}{name[:28]:<30}{maker[:23]:<25}{ip:<17}{mac:<19}")
    return lines

# Given an IP and port, try to connect to the port, return bool
def check_port(ip, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        # 0 means it connected and port is open
        return s.connect_ex((ip, port)) == 0

# Scan the device for open ports based on the PORTS dict
# ThreadPoolExecutor is helpful here because no need to wait for each port to respond
# and instead can check all ports at once with multiple threads
def scan_ports(name, ip):
    short_name = name[:12] + "..." if len(name) > 12 else name
    print(f"\n*Scanning {short_name} for open ports...")
    found_ports = 0
    with ThreadPoolExecutor(max_workers=30) as pool:
        # Creating 30 workers for checking 29 ports simultaneously
        results = pool.map(lambda port: check_port(ip, port), PORTS)
        # pool.map hands each port in PORTS to check_port()
        # Results gives bool, zipped/paired with corresponding port from PORTS
        for (port, service), is_open in zip(PORTS.items(), results):
            if is_open:
                print(f"     Port {port} open ({service})")
                found_ports += 1
    if found_ports == 0:
        print("     Ports blocks or no open ports found")

# Option for scanning ports of all the devices on the network
def scan_all():
    print("\n___________Scanning Network____________\n")
    devices = get_devices()
    print(f"\n__________Scanning {len(devices) - 1} devices___________")
    for line in devices[1:]:   # skip the header
        details = line.split()
        scan_ports(details[1], details[-2])
    print()

# The menu/options given after scanned ports is ran. Bc with a long device list, can
# get very cluttered.
def after_scan_menu():
    while True:
        print("\n1. Go back to Device List")
        print("2. Go back to Port Scanner Options")
        print("3. Go back to Main")
        print("4. Exit")

        choice = input("Select an option (1-4): ")

        if choice == "1":
            return
        elif choice == "2":
            return "options"
        elif choice == "3":
            return "main"
        elif choice == "4":
            raise SystemExit
        else:
            print("Not an option!")

# Menu/options listing all devices for the option where you can check ports of a specific device
def device_menu():
    print("\n___________Scanning Network____________\n")
    devices = get_devices()
    device_table = "\n".join(devices)
    num_devices = len(devices) - 1
    while True:
        print("\n___________Device List____________\n")
        print(device_table)
        print(f"*{num_devices + 1}. Go Back to Port Scanner Options")
        print(f"**{num_devices + 2}. Quit")

        choice = input(f"Select an option (1 - {num_devices + 2}): ")
        if not choice.isdecimal():
            print("Not an option!")
            continue
        choice = int(choice)

        if 1 <= choice <= num_devices:
            device_details = devices[choice].split()
            device_ip = device_details[-2] # Instead of 3 bc maker value can have spaces
            device_name = device_details[1]
            scan_ports(device_name, device_ip)
            destination = after_scan_menu()
            if destination == "options":
                return
            elif destination == "main":
                return "main"
        elif choice == num_devices + 1:
            return
        elif choice == num_devices + 2:
            raise SystemExit
        else:
            print("Not an option!")

# Menu/options
def menu():
    while True:
        print("\n________Port Scanner Options________\n")
        print("1. Scan specific device")
        print("2. Scan all devices")
        print("3. Go Back to Main")
        print("4. Quit")

        choice = input("Select an option (1-4): ")

        if choice == "1":
            if device_menu() == "main":
                return
        elif choice == "2":
            scan_all()
        elif choice == "3":
            return
        elif choice == "4":
            raise SystemExit
        else:
            print("Not an option!")

# Very likely that devices like PCS or laptops have the windows firewall, blocking
# most connections by default, script will return no open ports found