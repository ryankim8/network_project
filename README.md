# Network project

Small network project over winter break to learn about this stuff. Not finished yet...

## Features
1. Network Details
2. Network Device Scanner
3. Network Port Scanner
4. DNS Query Logger
5. ARP Spoofing Detector

## Network Details

Options for current network and available networks. Shows:
- Network name (SSID), auth protocol, encryption protocol
- Network access points (BSSID), Band (GHz), Channel, and Signal Strength
- _*Some access points may show number of connected devices and channel busyness (depends on router's BSS Load settings)_

## Network Devices

Scans the current network for devices using arping (Scapy)
- Scans 3 times to make sure most, if not all, devices are found
- Number of devices, IP, MAC, Name, and Maker of device
- _*Can be slow because arping 3 times + getting name of each device (May speed it up using threadpoolexecutor)_

## Network Ports

Scanning devices on network for open ports. Options for specific devices or all devices.
- Checking ~30 common/default ports per device with the corresponding label (EX: Port 53 (DNS))
- ThreadPoolExecutor implemented so you don't have to wait ages for the script to try each port
