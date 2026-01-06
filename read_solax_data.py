"""
Solax Inverter Data Reader
Sends POST requests to read real-time data from Solax inverter
"""

import requests
import json
from datetime import datetime

def read_solax_data(ip: str, password: str, timeout: float = 10.0) -> dict:
    """
    Read real-time data from Solax inverter using POST request
    
    Args:
        ip: IP address of the Solax inverter
        password: Password for the inverter
    
    Returns:
        dict: JSON response from the inverter
        returns dongle_sn, version, inverter_sn on success
    """
    url = f"http://{ip}"
    
    # POST data with optType and password
    data = {
        'optType': 'ReadRealTimeData',
        'pwd': password
    }
    
    try:
        response = requests.post(url, data=data, timeout=timeout)
        
        if response.status_code == 200:
            json_data = response.json()
            dongle_sn = json_data.get('sn')
            version = json_data.get('ver')
            inverter_sn = json_data.get('Information')[2]

            if not dongle_sn or not version or not inverter_sn:
                return None

            rtn_data = { 'dongle_sn': dongle_sn,
                        'version': version,
                        'inverter_sn': inverter_sn}
            return rtn_data
        else:
            return None
            
    except:
        pass

if __name__ == "__main__":
    credentials = json.load(open('inverterCredentials.json'))
    inverter_ip = credentials[0].get('ip')
    if( inverter_ip == None):
        print("Please set the inverter IP address in inverterCredentials.json")
        exit(1)
    inverter_password = credentials[0].get('password')
    if( inverter_password == None):
        print("Please set the inverter password in inverterCredentials.json")
        exit(1)

    tic = datetime.now()
    data = read_solax_data(inverter_ip, inverter_password)
    toc = datetime.now()
    print(f"\nTime taken to read data: {toc - tic}")

    print("\nInverter Data:")
    if data:
        print(json.dumps(data, indent=4))
