from pymodbus.client import ModbusTcpClient
from enum import Enum

class ModbusRegisterType(Enum):
    ascii = 'ascii'
    uint16 = 'uint16'
    uint32 = 'uint32'
    int16 = 'int16'

# Connect to Solax inverter
client = ModbusTcpClient('192.168.1.220', port=502)
client.connect()

# Read holding registers
def read_data(client: ModbusTcpClient, address: int, count: int, type: ModbusRegisterType = ModbusRegisterType.ascii):
    result = client.read_holding_registers(address=address, count=count)
    
    if result.isError():
        print(f"Error reading HoldingRegister_/{hex(address)}: {result}")
        return None

    match type:
        case ModbusRegisterType.ascii:
            rtn = ''.join(chr((reg >> 8) & 0xFF) + chr(reg & 0xFF) for reg in result.registers)
        case ModbusRegisterType.uint16:
            rtn = result.registers
        case ModbusRegisterType.uint32:
            rtn = []
            for i in range(0, len(result.registers), 2):
                high = result.registers[i]
                low = result.registers[i + 1]
                combined = (high << 16) | low
                rtn.append(combined)
        case ModbusRegisterType.int16:
            rtn = [reg if reg < 0x8000 else reg - 0x10000 for reg in result.registers]

    
    print(f"HoldingRegister_/{hex(address)}/ content: {rtn}")
    return rtn
        

read_data(client, address=0x0000, count=7)  # Example: Read inverter status
read_data(client, address=0x0007, count=7)  # Example: Read inverter status
read_data(client, address=0x000E, count=7)  # Example: Read inverter status
read_data(client, address=0x000E, count=7)  # Example: Read inverter status


#for i in range(300):
#    result = client.read_holding_registers(address=i)
#    if not result.isError():
#        print(f"HoldingRegister_/{hex(i)}/ content: {result.registers}")
#
#for i in range(300):
#    result = client.read_input_registers(address=i)
#    if not result.isError():
#        print(f"InputRegister_/{hex(i)}/ content: {result.registers}")



client.close()