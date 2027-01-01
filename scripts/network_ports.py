import scripts.network_devices as network_devices
import ipaddress
# Scans devices for open ports




def get_devices():
    # Port scanning specific devices, using functions from network_devices.py
    #my_ip = network_devices.get_ip()
    devices = network_devices.find_devices()
    print("\n____________Scanning Done!_____________\n")
    lines = [f"{'#':<4}{'Name':<30}{'Maker':<25}{'IP':<17}{'MAC':<19}"]
    for number, ip in enumerate(sorted(devices, key=ipaddress.ip_address), start=1):
        mac = devices[ip]
        maker = network_devices.get_maker(mac)
        name = network_devices.get_name(ip)
        lines.append(f"{number:<4}{name[:28]:<30}{maker[:23]:<25}{ip:<17}{mac:<19}")
    return lines

def device_menu():
    print("\n___________Scanning Network____________\n")
    devices = get_devices()
    device_table = "\n".join(devices)
    num_devices = len(devices) - 1
    while True:
        print("\n___________Device List____________\n")
        print(device_table)
        print(f"{num_devices + 1}. Go Back to Previous")
        print(f"{num_devices + 2}. Quit")

        choice = input("Selection an option (1 - {num_devices + 2}): ")

        if not choice.isdecimal():
            print("Not an option!")
            continue
        choice = int(choice)

        if 1 <= choice <= num_devices:
            print("Picked a device")
        elif choice == num_devices + 1:
            return
        elif choice == num_devices + 2:
            raise SystemExit
        else:
            print("Not an option!")


# Fix 1: Might be some printing bugs with the device list output so check that
# Next 1: When device chosen, run port scan on that device
# Next 2: When "Scan all devices" chosen, run "next 1" on all devices?



def menu():
    while True:
        print("\n________Port Scanner Options________\n")
        print("1. Scan specific device")
        print("2. Scan all devices")
        print("3. Go Back to Previous")
        print("4. Quit")

        choice = input("Select an option (1-4): ")

        if choice == "1":
            device_menu()
        elif choice == "2":
            print("Chose 2")
        elif choice == "3":
            return
        elif choice == "4":
            raise SystemExit
        else:
            print("Not an option!")
