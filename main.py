# Prompt user for options
import network_details

while True:
    print("1. Network Connection Details")
    print("2. Network Device Scanner")
    print("3. Network Port Scanner")
    print("4. DNS Query Logger")
    print("5. ARP Spoofing Detector")
    print("6. Quit")

    choice = input("Select an option (1-6): ")

    if choice == "1":
        network_details.menu()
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
    print("\n_____________Yay!_____________\n")
