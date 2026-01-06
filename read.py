"""
Solax Inverter Hold Register Reader
Reads holding registers from Solax inverter
"""

import requests
import json
from datetime import datetime

def read_hold_register(ip: str, password: str, reg_addr: int, timeout: float = 10.0) -> dict:
    """
    Read a holding register from Solax inverter
    
    Args:
        ip: IP address of the Solax inverter
        password: Password for the inverter
        reg_addr: Register address to read
        timeout: Request timeout in seconds
    
    Returns:
        dict: Response containing register value or error
    """
    url = f"http://{ip}"

    print(f"Reading register {reg_addr} from {ip}...")
    
    data = {
        'optType': 'ReadHoldReg',
        'pwd': password,
        'regAddr': reg_addr
    }
    
    try:
        response = requests.post(url, data=data, timeout=timeout)
        print(f"HTTP Status Code: {response.status_code}")
        print(f"Response Text: {response.text}")

        if response.status_code == 200:
            json_data = response.json()
            return json_data
        else:
            return {
                'error': f'HTTP {response.status_code}',
                'details': response.text
            }
            
    except requests.exceptions.Timeout:
        return {'error': 'Request timeout'}
    except requests.exceptions.ConnectionError:
        return {'error': 'Connection failed'}
    except Exception as e:
        return {'error': str(e)}

def read_multiple_registers(ip: str, password: str, reg_addresses: list, timeout: float = 10.0) -> dict:
    """
    Read multiple holding registers from Solax inverter
    
    Args:
        ip: IP address of the Solax inverter
        password: Password for the inverter
        reg_addresses: List of register addresses to read
        timeout: Request timeout in seconds
    
    Returns:
        dict: Dictionary mapping register addresses to their values
    """
    results = {}
    
    for reg_addr in reg_addresses:
        result = read_hold_register(ip, password, reg_addr, timeout)
        results[f'reg_{reg_addr}'] = result
    
    return results

if __name__ == "__main__":
    credentials = json.load(open('inverterCredentials.json'))
    inverter_ip = credentials[0].get('ip')
    if inverter_ip == None:
        print("Please set the inverter IP address in inverterCredentials.json")
        exit(1)
    
    inverter_password = credentials[0].get('password')
    if inverter_password == None:
        print("Please set the inverter password in inverterCredentials.json")
        exit(1)

    # Example: Read register 0
    print("Reading holding register 0...")
    tic = datetime.now()
    data = read_hold_register(inverter_ip, inverter_password, 1)
    toc = datetime.now()
    
    print(f"\nTime taken: {toc - tic}")
    print("\nRegister Data:")
    print(json.dumps(data, indent=4))
    
    # Example: Read multiple registers
    #print("\n" + "="*60)
    #print("Reading multiple registers (0-5)...")
    #multi_data = read_multiple_registers(inverter_ip, inverter_password, list(range(0, 6)))
    #print("\nMultiple Register Data:")
    #print(json.dumps(multi_data, indent=4))



