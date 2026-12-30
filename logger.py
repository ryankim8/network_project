import subprocess

# Network Connection Details
# Using subprocess library
def network_details():
    result = subprocess.run(["netsh", "wlan", "show", "networks", "mode=bssid"], capture_output=True, text=True)
    rephrase_dict = {
            "Authentication": "Authentication",
            "Encryption": "Encryption",
            "Signal": "Signal Strength",
            "Band": "Band",
            "Channel": "Channel",
            "Connected Stations": "Connected Devices",
            "Channel Utilization": "Channel Busyness",
            }

    for line in result.stdout.splitlines():
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()

        if key.startswith("SSID"):
            print(f"\nNetwork: {value or '(hidden)'}") 
        elif key.startswith("BSSID"):
            print(f"\n Access point: {value}")
        elif key in rephrase_dict:
            print(f"    {rephrase_dict[key]}: {value}")




# Prompt user for options
while True:
    print("1. Network Connection Details")
    print("2. Network Device Scanner")
    print("3. Network Port Scanner")
    print("4. DNS Query Logger")
    print("5. ARP Spoofing Detector")
    print("6. Quit")
    
    choice = input("Select an option (1-6): ")

    if choice == "1":
        network_details()
    elif choice == "2":
        print("Network Device Scanner being built")
    elif choice == "3":
        print("Network Port Scanner being built")
    elif choice == "4":
        print("DNS Query Logger being built")
    elif choice == "5":
        print("ARP Spoofing Detector being built")
    elif choice == "6":
        break
    else:
        print("Not an option!")
