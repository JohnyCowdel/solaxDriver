"""
Test different data formats for Solax ReadHoldReg
"""

import requests
import json

credentials = json.load(open('inverterCredentials.json'))
inverter_ip = credentials[0].get('ip')
inverter_password = credentials[0].get('password')

url = f"http://{inverter_ip}"

print("Testing different data formats for ReadHoldReg...\n")

# Test 1: Form data (current approach)
print("=" * 60)
print("Test 1: Form data (like ReadRealTimeData)")
data1 = {
    'optType': 'ReadHoldReg',
    'pwd': inverter_password,
    'regAddr': 0
}
try:
    response = requests.post(url, data=data1, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
except Exception as e:
    print(f"Error: {e}")

# Test 2: JSON body
print("\n" + "=" * 60)
print("Test 2: JSON body")
data2 = {
    'optType': 'ReadHoldReg',
    'pwd': inverter_password,
    'regAddr': 0
}
try:
    response = requests.post(url, json=data2, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
except Exception as e:
    print(f"Error: {e}")

# Test 3: Different parameter names
print("\n" + "=" * 60)
print("Test 3: Try 'regAdd' instead of 'regAddr'")
data3 = {
    'optType': 'ReadHoldReg',
    'pwd': inverter_password,
    'regAdd': 0
}
try:
    response = requests.post(url, data=data3, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
except Exception as e:
    print(f"Error: {e}")

# Test 4: Check what ReadRealTimeData actually sends
print("\n" + "=" * 60)
print("Test 4: Verify ReadRealTimeData works (baseline)")
data4 = {
    'optType': 'ReadRealTimeData',
    'pwd': inverter_password
}
try:
    response = requests.post(url, data=data4, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response keys: {list(response.json().keys()) if response.status_code == 200 else 'N/A'}")
except Exception as e:
    print(f"Error: {e}")

# Test 5: Try with string register address
print("\n" + "=" * 60)
print("Test 5: Register address as string")
data5 = {
    'optType': 'ReadHoldReg',
    'pwd': inverter_password,
    'regAddr': '0'
}
try:
    response = requests.post(url, data=data5, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
except Exception as e:
    print(f"Error: {e}")
