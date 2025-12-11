#!/usr/bin/env python3
"""
I2C Device Identifier
Helps identify I2C devices by their address and common device IDs
"""

from smbus2 import SMBus
import sys

# Common I2C device addresses and their typical devices
COMMON_DEVICES = {
    0x03: "Reserved/Unknown",
    0x08: "PCA9546/9548 I2C Multiplexer",
    0x0D: "ADXL345 Accelerometer (Alternative address)",
    0x18: "LIS3DH Accelerometer",
    0x19: "LSM303DLHC Accelerometer/Magnetometer",
    0x1D: "ADXL345 Accelerometer",
    0x1E: "HMC5883L Magnetometer",
    0x20: "MCP23017 GPIO Expander",
    0x21: "MCP23017 GPIO Expander (Alternative)",
    0x23: "BH1750 Light Sensor",
    0x27: "PCF8574 GPIO Expander / LCD Backpack",
    0x29: "TSL2561 Light Sensor",
    0x3C: "SSD1306 OLED Display (128x64)",
    0x3D: "SSD1306 OLED Display (Alternative address)",
    0x40: "PCA9685 PWM Driver",
    0x48: "ADS1115 ADC / TMP102 Temperature Sensor",
    0x49: "ADS1115 ADC (Alternative) / TMP102 (Alternative)",
    0x4A: "ADS1115 ADC (Alternative)",
    0x4B: "ADS1115 ADC (Alternative)",
    0x50: "EEPROM (24C32/24C64)",
    0x51: "EEPROM (Alternative)",
    0x52: "EEPROM (Alternative)",
    0x53: "EEPROM (Alternative)",
    0x53: "ADXL345 Accelerometer (Alternative)",
    0x54: "EEPROM (Alternative)",
    0x55: "EEPROM (Alternative)",
    0x56: "EEPROM (Alternative)",
    0x57: "EEPROM (Alternative)",
    0x68: "DS1307 RTC / MPU6050 IMU",
    0x69: "MPU6050 IMU (Alternative address)",
    0x76: "BMP280 Pressure Sensor / BME280",
    0x77: "BMP280 Pressure Sensor (Alternative) / BME280 (Alternative)",
}

def scan_bus(bus_number=1):
    """Scan I2C bus and identify devices"""
    print(f"Scanning I2C bus {bus_number}...")
    print("=" * 60)
    
    devices_found = []
    
    try:
        bus = SMBus(bus_number)
        
        print("     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f")
        print("00:", end="")
        
        for address in range(0x08, 0x78):
            if address % 16 == 0:
                print(f"\n{address:02x}:", end="")
            
            try:
                bus.read_byte(address)
                devices_found.append(address)
                device_name = COMMON_DEVICES.get(address, "Unknown device")
                print(f" {address:02x}", end="")
            except:
                print(" --", end="")
        
        print("\n")
        bus.close()
        
        # Display device information
        if devices_found:
            print(f"Found {len(devices_found)} device(s):")
            print("-" * 60)
            for addr in devices_found:
                device_name = COMMON_DEVICES.get(addr, "Unknown device")
                print(f"  Address 0x{addr:02X} ({addr:3d}): {device_name}")
                
                # Try to read device ID/registers for identification
                try:
                    identify_device(bus_number, addr)
                except:
                    pass
        else:
            print("No I2C devices found")
            
    except Exception as e:
        print(f"Error scanning bus: {e}")
        print("Make sure:")
        print("  1. I2C is enabled: sudo modprobe i2c-dev")
        print("  2. User is in i2c group: sudo usermod -a -G i2c $USER")
        print("  3. Bus number is correct (usually 1 on Raspberry Pi)")

def identify_device(bus_number, address):
    """Try to identify device by reading common registers"""
    try:
        bus = SMBus(bus_number)
        
        # Try reading common identification registers
        # Many devices have WHO_AM_I or similar registers
        
        if address == 0x0D:
            print(f"    Possible devices at 0x{address:02X}:")
            print("      - ADXL345 Accelerometer (if SDO/ALT ADDRESS pin is HIGH)")
            print("      - Other accelerometer/gyro")
            try:
                # Try to read ADXL345 DEVID register (0x00)
                devid = bus.read_byte_data(address, 0x00)
                if devid == 0xE5:
                    print(f"      ✓ Confirmed: ADXL345 (DEVID=0x{devid:02X})")
            except:
                pass
        
        elif address == 0x68:
            print(f"    Possible devices at 0x{address:02X}:")
            print("      - DS1307 RTC")
            print("      - MPU6050 IMU")
            try:
                # Try to read MPU6050 WHO_AM_I register (0x75)
                whoami = bus.read_byte_data(address, 0x75)
                if whoami == 0x68:
                    print(f"      ✓ Confirmed: MPU6050 (WHO_AM_I=0x{whoami:02X})")
            except:
                pass
        
        elif address == 0x76 or address == 0x77:
            print(f"    Possible devices at 0x{address:02X}:")
            print("      - BMP280 Pressure Sensor")
            print("      - BME280 Temperature/Humidity/Pressure")
            try:
                # Try to read chip ID register (0xD0)
                chip_id = bus.read_byte_data(address, 0xD0)
                if chip_id == 0x58:
                    print(f"      ✓ Confirmed: BMP280 (Chip ID=0x{chip_id:02X})")
                elif chip_id == 0x60:
                    print(f"      ✓ Confirmed: BME280 (Chip ID=0x{chip_id:02X})")
            except:
                pass
        
        bus.close()
    except Exception as e:
        pass  # Silently fail if we can't identify

def read_device_info(bus_number, address):
    """Read basic information from device"""
    try:
        bus = SMBus(bus_number)
        print(f"\nReading device at 0x{address:02X}:")
        print("-" * 60)
        
        # Try to read first few registers
        for reg in range(0, 8):
            try:
                value = bus.read_byte_data(address, reg)
                print(f"  Register 0x{reg:02X}: 0x{value:02X} ({value:3d}) {bin(value)}")
            except:
                print(f"  Register 0x{reg:02X}: [Read failed]")
        
        bus.close()
    except Exception as e:
        print(f"Error reading device: {e}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "scan":
            bus = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            scan_bus(bus)
        elif sys.argv[1] == "read":
            bus = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            address = int(sys.argv[3], 16) if len(sys.argv) > 3 else 0x0D
            read_device_info(bus, address)
        else:
            print("Usage:")
            print("  python i2c_device_identifier.py scan [bus]  - Scan I2C bus")
            print("  python i2c_device_identifier.py read [bus] [address] - Read device registers")
            print("\nExample:")
            print("  python i2c_device_identifier.py scan 1")
            print("  python i2c_device_identifier.py read 1 0x0d")
    else:
        # Default: scan bus 1
        scan_bus(1)
        print("\nUsage:")
        print("  python i2c_device_identifier.py scan [bus]")
        print("  python i2c_device_identifier.py read [bus] [address]")

