#!/usr/bin/env python3
"""
I2C Communication Example for Raspberry Pi Zero W2
Demonstrates I2C communication with Arduino-compatible modules
"""

import time
from smbus2 import SMBus, i2c_msg

# I2C bus number (usually 1 on Raspberry Pi)
I2C_BUS = 1

def scan_i2c_devices():
    """Scan for I2C devices on the bus"""
    print("Scanning I2C bus for devices...")
    devices = []
    
    try:
        with SMBus(I2C_BUS) as bus:
            for address in range(0x03, 0x78):
                try:
                    bus.read_byte(address)
                    devices.append(hex(address))
                    print(f"Device found at address: {hex(address)}")
                except:
                    pass
    except Exception as e:
        print(f"Error scanning I2C bus: {e}")
        print("Make sure I2C is enabled: sudo raspi-config")
    
    if not devices:
        print("No I2C devices found")
    return devices


def read_byte(device_address, register=None):
    """Read a single byte from I2C device"""
    try:
        with SMBus(I2C_BUS) as bus:
            if register is not None:
                return bus.read_byte_data(device_address, register)
            else:
                return bus.read_byte(device_address)
    except Exception as e:
        print(f"Error reading byte: {e}")
        return None


def write_byte(device_address, register, value):
    """Write a single byte to I2C device"""
    try:
        with SMBus(I2C_BUS) as bus:
            bus.write_byte_data(device_address, register, value)
            return True
    except Exception as e:
        print(f"Error writing byte: {e}")
        return False


def read_word(device_address, register):
    """Read a 16-bit word from I2C device"""
    try:
        with SMBus(I2C_BUS) as bus:
            # Read 2 bytes (low byte, high byte)
            data = bus.read_i2c_block_data(device_address, register, 2)
            # Combine bytes (assuming little-endian)
            return data[0] | (data[1] << 8)
    except Exception as e:
        print(f"Error reading word: {e}")
        return None


def example_scan():
    """Example: Scan for I2C devices"""
    print("=" * 50)
    print("I2C Device Scanner")
    print("=" * 50)
    devices = scan_i2c_devices()
    
    # Display device information
    if devices:
        print("\nDevice Information:")
        print("-" * 50)
        device_info = {
            0x0D: "ADXL345 Accelerometer (SDO HIGH) or other sensor",
            0x18: "LIS3DH Accelerometer",
            0x27: "PCF8574 GPIO Expander / LCD Backpack",
            0x3C: "SSD1306 OLED Display",
            0x48: "ADS1115 ADC / TMP102 Temperature",
            0x68: "DS1307 RTC / MPU6050 IMU",
            0x76: "BMP280 / BME280 Pressure/Temperature",
            0x77: "BMP280 / BME280 (Alternative address)",
        }
        for addr_hex in devices:
            addr = int(addr_hex, 16)
            info = device_info.get(addr, "Unknown device")
            print(f"  0x{addr_hex}: {info}")
    
    return devices


def example_read_write(device_address=0x48):
    """Example: Read and write operations"""
    print("=" * 50)
    print(f"I2C Read/Write Example (Device: {hex(device_address)})")
    print("=" * 50)
    
    # Example: Write to register 0x00
    print(f"Writing 0x42 to register 0x00...")
    if write_byte(device_address, 0x00, 0x42):
        print("Write successful")
    
    time.sleep(0.1)
    
    # Example: Read from register 0x00
    print(f"Reading from register 0x00...")
    value = read_byte(device_address, 0x00)
    if value is not None:
        print(f"Read value: {value} (0x{value:02X})")


def example_continuous_read(device_address=0x48, register=0x00, duration=10):
    """Example: Continuous reading from I2C device"""
    print("=" * 50)
    print(f"Continuous I2C Read (Device: {hex(device_address)}, Duration: {duration}s)")
    print("=" * 50)
    print("Press Ctrl+C to stop")
    
    try:
        start_time = time.time()
        while time.time() - start_time < duration:
            value = read_byte(device_address, register)
            if value is not None:
                print(f"Value: {value} (0x{value:02X})")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopped by user")


# Common I2C device addresses
COMMON_DEVICES = {
    "MPU6050": 0x68,
    "BMP280": 0x76,
    "BME280": 0x76,
    "OLED_128x64": 0x3C,
    "LCD_16x2": 0x27,
    "ADS1115": 0x48,
    "TMP102": 0x48,
    "DS1307": 0x68,
    "ADXL345": 0x0D,  # Alternative address (SDO HIGH)
    "ADXL345_ALT": 0x53,  # Alternative address (SDO LOW)
    "LIS3DH": 0x18,
    "HMC5883L": 0x1E,
}


if __name__ == "__main__":
    import sys
    
    print("I2C Communication Examples")
    print("=" * 50)
    print("Pin connections:")
    print("  SDA (Data): GPIO 2, Pin 3")
    print("  SCL (Clock): GPIO 3, Pin 5")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "scan":
            example_scan()
        elif command == "read":
            address = int(sys.argv[2], 16) if len(sys.argv) > 2 else 0x48
            register = int(sys.argv[3], 16) if len(sys.argv) > 3 else 0x00
            value = read_byte(address, register)
            if value is not None:
                print(f"Value at {hex(address)} register {hex(register)}: {value} (0x{value:02X})")
        elif command == "write":
            address = int(sys.argv[2], 16) if len(sys.argv) > 2 else 0x48
            register = int(sys.argv[3], 16) if len(sys.argv) > 3 else 0x00
            value = int(sys.argv[4], 16) if len(sys.argv) > 4 else 0x42
            write_byte(address, register, value)
        elif command == "continuous":
            address = int(sys.argv[2], 16) if len(sys.argv) > 2 else 0x48
            duration = int(sys.argv[3]) if len(sys.argv) > 3 else 10
            example_continuous_read(address, duration=duration)
        else:
            print("Unknown command")
    else:
        # Default: scan for devices
        example_scan()
        print("\nUsage examples:")
        print("  python3 i2c_example.py scan                    - Scan for I2C devices")
        print("  python3 i2c_example.py read [address] [reg]   - Read byte")
        print("  python3 i2c_example.py write [address] [reg] [value] - Write byte")
        print("  python3 i2c_example.py continuous [address] [duration] - Continuous read")
        print("\nCommon device addresses:")
        for name, addr in COMMON_DEVICES.items():
            print(f"  {name}: {hex(addr)}")

