import socket
import psutil
import ipaddress
from scapy.all import arping, conf
from concurrent.futures import ThreadPoolExecutor

# Get IP & subnet mask then arp ping with scapy

# Get current device's IP
def get_ip():
    # Create an IPv4 UDP socket and set destination to google (8.8.8.8)
    # Pointing to an outside address ensures machine uses Wifi IP
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip

# Get subnet mask of IP
def get_mask(ip):
    for addresses in psutil.net_if_addrs().values():
        for address in addresses:
            if address.address == ip:
                return address.netmask

# Get hostname for an IP
def get_name(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except OSError:
        return "unknown"

# Lookup hostnames at once using threads
def get_names(ips):
    with ThreadPoolExecutor(max_workers=30) as pool:
        return dict(zip(ips, pool.map(get_name, ips)))

# Get maker of device with MAC address
# _get_manuf returns mac if maker is not in database by default
def get_maker(mac):
    if mac[1].lower() in "26ae":
        return "private or random MAC"
    maker = conf.manufdb._get_manuf(mac)
    if maker.lower() == mac.lower():
        return "unknown"
    return maker

# Scans network with ARP and returns each device's IP and MAC
def find_devices():
    # IP, mask, and all network IPs
    my_ip = get_ip()
    mask = get_mask(my_ip)
    network = ipaddress.ip_network(f"{my_ip}/{mask}", strict=False)

    # Running scapy arping 3 times to ensure most, if not all, devices are pinged
    devices = {}
    for attempt in range(3):
        answered, _ = arping(str(network), timeout=1, verbose=0)
        for _, reply in answered:
            devices[reply.psrc] = reply.src
        print("Scan", attempt + 1, "done")
    return devices

# Calls find_devices() and prints table of all devices
def network_devices():
    devices = find_devices()
    print("\nDevices found:", len(devices), "\n")
    print(f"{'#':<4}{'IP':<17}{'MAC':<19}{'Name':<30}Maker")

    ips = sorted(devices, key=ipaddress.ip_address)
    names = get_names(ips)

    for number, ip in enumerate(ips, start=1):
        mac = devices[ip]
        maker = get_maker(mac)
        name = names[ip]
        print(f"{number:<4}{ip:<17}{mac:<19}{name[:28]:<30}{maker}")

# Menu
def menu():

    while True:
        print("\n________Network Devices Options________\n")
        print("1. Run Network Devices")
        print("2. Go Back to Main")
        print("3. Quit")
            
        choice = input("Select an option (1-3): ")

        if choice == "1":
            print("\n___________Scanning Network____________\n")
            network_devices()
        elif choice == "2":
            return
        elif choice == "3":
            raise SystemExit
        else:
            print("Not an option!")


# Note 1: The script is quite slow mainly because of get_name(), specifically gethostbyaddr()
# and calling it on each ip/device. I can try to make it faster using threadpoolexecutor
# *** Implemented Thread Pool Executor

# Note 2: Thought about another feature I could add which was pinging some of the basic/default
# ports of each device and seeing if there is a response, which would allow an educated guess
# as to what device it is, like 9100 (printer) or 53 (router) but it took way too long
# *** Implemented in network_ports

# Note 3: Arping 3 times makes sure that devices aren't missed. Some devices like phones
# can sleep their Wifi to save battery so 1 request may miss it. It's also possible that
# devices may be temporarily busy or the broadcast is lost. 