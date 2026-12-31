# Network Details using subprocess library
import subprocess


# Network Details
def network_details(setting):
    # subprocess command for connected/current(interfaces) and available(networks)
    if setting == "current":
        command = ["netsh", "wlan", "show", "interfaces"]
    else:
        command = ["netsh", "wlan", "show", "networks", "mode=bssid"]

    result = subprocess.run(command, capture_output=True, text=True)

    # Just in case subprocess returns no networks found
    if result.returncode != 0:
        print("Couldn't get wifi details.")
        print(result.stdout or result.stderr)
        return

    # Optimized rephrasing some netsh labels
    rephrase_dict = {
        "Authentication": "Authentication",
        "Encryption": "Encryption",
        "Signal": "Signal Strength",
        "Band": "Band",
        "Channel": "Channel",
        "Connected Stations": "Connected Devices",
        "Channel Utilization": "Channel Busyness",
        "Cipher": "Encryption",
    }

    # To make it harder on myself, I've decided to order the networks and the 
    # Access points (BSSID) within the networks based on signal strength

    # Collecting the networks
    networks = []
    network = None
    access_point = None

    for line in result.stdout.splitlines():
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()

        # Each new network (SSID) is a dictionary within the "networks" list
        if key.startswith("SSID"):
            network = {"name": value or "(hidden)", "details": [], "access_points": []}
            networks.append(network)
            access_point = None
        elif network is None:
            continue

        # Each new access point (BSSID) is a dictionary within the "access_point" list
        elif key.startswith("BSSID") or key == "AP BSSID":
            access_point = {"address": value, "signal": 0, "details": []}
            network["access_points"].append(access_point)

        # Other useful network details
        elif key in rephrase_dict:
            text = f"{rephrase_dict[key]}: {value}"
            if access_point is None or key in ("Authentication", "Encryption", "Cipher"):
                network["details"].append(text)
            else:
                access_point["details"].append(text)
                if key == "Signal":
                    access_point["signal"] = int(value.rstrip("%"))

    # First sort each access point within a network by signal strength
    for network in networks:
        network["access_points"].sort(key=lambda ap: ap["signal"], reverse=True)

    # Then sort all networks by strongest access point signal strength
    networks.sort(
        key=lambda n: max((ap["signal"] for ap in n["access_points"]), default=0),
        reverse=True,
    )

    # Print. Trying to make it pretty
    for network in networks:
        print(f"\nNetwork: {network['name']}")
        for text in network["details"]:
            print(f"    {text}")

        for number, ap in enumerate(network["access_points"], start=1):
            print(f"\n  Access point {number}: {ap['address']}")
            for text in ap["details"]:
                print(f"    {text}")


# Prompt user network detail options
def menu():
    
    while True:
        print("\n________Network Detail Options________\n")
        print("1. Current Network")
        print("2. Available Networks")
        print("3. Go Back to Previous")
        print("4. Quit")
            
        choice = input("Select an option (1-4): ")

        if choice == "1":
            print("\n________Current Network Detail________")
            network_details("current")
        elif choice == "2":
            print("\n_______Available Network Detail_______")
            network_details("available")
        elif choice == "3":
            return
        elif choice == "4":
            raise SystemExit
        else:
            print("Not an option!")

# Note 1: Option 2 can show different networks between runs because netsh
# reads the list Windows saved from its latest scan. To prompt a new scan,
# open the wifi list in the bottom right corner.

# Note 2: Some access points don't report device counts. The count comes
# from BSS Load, an optional part of the router's beacon.