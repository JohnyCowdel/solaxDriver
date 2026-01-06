"""
Solax Inverter Discovery Tool
Scans local network to find Solax inverters automatically
"""

import json
from read_solax_data import read_solax_data
import socket
import requests
from requests.auth import HTTPBasicAuth
import ipaddress
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Optional
import getpass

def get_local_ip() -> str:
    """Get the local IP address of this machine"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # Doesn't need to be reachable
        s.connect(('10.255.255.255', 1))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

def get_network_range(ip: str) -> str:
    """Get the network range from local IP (assumes /24 subnet)"""
    parts = ip.split('.')
    return f"{parts[0]}.{parts[1]}.{parts[2]}.0/24"

def check_solax_device(ip: str, timeout: float = 2.0, username: str = None, password: str = None) -> Optional[Dict[str, str]]:
    """
    Check if an IP address is a Solax inverter by testing common endpoints
    and validating Solax-specific response structure
    """
    print(f"Scanning IP: {ip}")
    rtn = read_solax_data(ip, password, timeout=timeout)  
    if rtn:
        rtn['ip'] = ip
    
    return rtn


def scan_network(network_range: str, max_workers: int = 254, username: str = None, password: str = None) -> List[Dict[str, str]]:
    """
    Scan the network for Solax inverters
    """
    found_devices = []
    network = ipaddress.ip_network(network_range, strict=False)
    
    print(f"Scanning network: {network_range}")
    print(f"Total IPs to scan: {network.num_addresses}")
    print("This may take a few minutes...\n")

    ips_to_scan = [str(ip) for ip in network.hosts()]

    #for ip in ips_to_scan:
    #    result = check_solax_device(str(ip), timeout=1.2, username=username, password=password)
    #    completed += 1
    #    print(f"Progress: {completed}/{network.num_addresses} IPs scanned...")
    #    if result:
    #        found_devices.append(result)
    #        print(f"\n✓ Found Solax inverter at {ip}: {result}")
    
    # Create list of IPs to scan
    
    
    # Scan in parallel
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(check_solax_device, ip, 5.0, username, password): ip for ip in ips_to_scan}
        
        for future in as_completed(futures):
            
            result = future.result()
            if result:
                found_devices.append(result)
                print(f"\n✓ {result}")
    
    return found_devices

def solax_scanner():
    """
    Main function to run the Solax inverter network scanner
    """

    print("=" * 60)
    print("Solax Inverter Network Scanner")
    print("=" * 60)
    print()
    
    credentials = json.load(open('inverterCredentials.json'))
    inverter_ip = credentials[0].get('ip')
    innverter_username = credentials[0].get('username', 'admin')
    inverter_password = credentials[0].get('password')

    if inverter_password is None:
        print("Inverter password not found in credentials file.")
        return
    
    if inverter_ip != None:
        # Test specific IP directly
        print(f"\nTesting specific IP: {inverter_ip}")
        print("=" * 60)
        result = check_solax_device(inverter_ip, timeout=5, username=innverter_username, password=inverter_password)
        
        if result:
            print(f"Inverter found at {inverter_ip}:")
            print(f"Inverter Details: {result}")
            return inverter_ip
            
        else:
            print("\n✗ Could not connect to Solax inverter at this IP.")
            print("Trying network scan instead...\n")

    # Get local network info
    local_ip = get_local_ip()
    network_range = get_network_range(local_ip)
    
    
    print(f"Your local IP: {local_ip}")
    print(f"Scanning network: {network_range}")

    # Scan the network
    found_devices = scan_network(network_range, username=innverter_username, password=inverter_password)
    
    # Display results
    print("\n" + "=" * 60)
    if found_devices:
        print(f"Found {len(found_devices)} Solax device(s):")
        print("=" * 60)
        for device in found_devices:
            print(f"\nIP Address: {device['ip']}")
            print(f"Inverter Details: {device}")
            current = json.load(open('inverterCredentials.json'))
            current[0]['ip'] = device['ip']
            current[0]['password'] = inverter_password
            current[0]['username'] = innverter_username
            current[0]['details'] = device
            json.dump(current, open(f"inverterCredentials.json", 'w'))
    else:
        print("No Solax inverters found on the network.")
        print("\nTroubleshooting tips:")
        print("- Ensure the inverter is powered on and connected to the network")
        print("- Check if you're on the same network as the inverter")
        print("- Try scanning a different network range")
        print("- Verify the password is correct if authentication is required")
        print("- The inverter might use a non-standard port")
    
    print("=" * 60)



if __name__ == "__main__":
    solax_scanner()
