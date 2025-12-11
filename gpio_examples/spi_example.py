#!/usr/bin/env python3
"""
SPI Communication Example for Raspberry Pi Zero W2
Demonstrates SPI communication with Arduino-compatible modules
"""

import spidev
import time

# SPI settings
SPI_BUS = 0  # SPI bus 0
SPI_DEVICE = 0  # CE0 (Chip Enable 0)
SPI_MAX_SPEED = 1000000  # 1 MHz (adjust based on device)

def init_spi(bus=SPI_BUS, device=SPI_DEVICE, max_speed=SPI_MAX_SPEED):
    """Initialize SPI connection"""
    spi = spidev.SpiDev()
    try:
        spi.open(bus, device)
        spi.max_speed_hz = max_speed
        spi.mode = 0  # SPI mode 0 (CPOL=0, CPHA=0)
        print(f"SPI initialized: Bus {bus}, Device {device}, Speed {max_speed} Hz")
        return spi
    except Exception as e:
        print(f"Error initializing SPI: {e}")
        print("Make sure SPI is enabled: sudo raspi-config")
        return None


def read_spi(spi, bytes_to_read=1):
    """Read data from SPI device"""
    try:
        # SPI read requires sending data (usually zeros or command bytes)
        data = spi.readbytes(bytes_to_read)
        return data
    except Exception as e:
        print(f"Error reading SPI: {e}")
        return None


def write_spi(spi, data):
    """Write data to SPI device"""
    try:
        if isinstance(data, int):
            data = [data]
        bytes_written = spi.writebytes(data)
        return bytes_written
    except Exception as e:
        print(f"Error writing SPI: {e}")
        return None


def transfer_spi(spi, data):
    """Transfer data (write and read simultaneously)"""
    try:
        if isinstance(data, int):
            data = [data]
        response = spi.xfer2(data)
        return response
    except Exception as e:
        print(f"Error transferring SPI: {e}")
        return None


def example_basic_read_write():
    """Basic SPI read/write example"""
    print("=" * 50)
    print("Basic SPI Read/Write Example")
    print("=" * 50)
    
    spi = init_spi()
    if spi is None:
        return
    
    try:
        # Example: Write data
        print("Writing data [0x01, 0x02, 0x03]...")
        write_spi(spi, [0x01, 0x02, 0x03])
        time.sleep(0.1)
        
        # Example: Read data
        print("Reading 3 bytes...")
        data = read_spi(spi, 3)
        if data:
            print(f"Read data: {[hex(b) for b in data]}")
        
        # Example: Transfer (write and read simultaneously)
        print("Transferring data [0xAA, 0xBB]...")
        response = transfer_spi(spi, [0xAA, 0xBB])
        if response:
            print(f"Response: {[hex(b) for b in response]}")
            
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        spi.close()
        print("SPI connection closed")


def example_continuous_read(duration=10):
    """Continuous SPI reading example"""
    print("=" * 50)
    print(f"Continuous SPI Read (Duration: {duration}s)")
    print("=" * 50)
    print("Press Ctrl+C to stop")
    
    spi = init_spi()
    if spi is None:
        return
    
    try:
        start_time = time.time()
        iteration = 0
        while time.time() - start_time < duration:
            # Send command and read response
            response = transfer_spi(spi, [0x00])  # Example: read command
            if response:
                print(f"Iteration {iteration}: {[hex(b) for b in response]}")
            time.sleep(0.5)
            iteration += 1
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        spi.close()
        print("SPI connection closed")


def example_mcp3008_adc():
    """Example for MCP3008 ADC (8-channel 10-bit ADC)"""
    print("=" * 50)
    print("MCP3008 ADC Example")
    print("=" * 50)
    
    spi = init_spi(max_speed=1000000)  # MCP3008 supports up to 3.6 MHz
    if spi is None:
        return
    
    def read_adc_channel(channel):
        """Read ADC channel (0-7)"""
        # MCP3008 command format:
        # Start bit, Single/Diff, Channel selection
        cmd = 0x01  # Start bit
        cmd |= (0x08 | channel) << 4  # Single-ended, channel
        
        # Send command and read response
        response = transfer_spi(spi, [cmd, 0x00, 0x00])
        
        if response:
            # Extract 10-bit value from response
            adc_value = ((response[0] & 0x03) << 8) | response[1]
            return adc_value
        return None
    
    try:
        print("Reading all 8 ADC channels...")
        for channel in range(8):
            value = read_adc_channel(channel)
            if value is not None:
                voltage = (value / 1023.0) * 3.3  # Assuming 3.3V reference
                print(f"Channel {channel}: {value} (Voltage: {voltage:.2f}V)")
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        spi.close()
        print("SPI connection closed")


if __name__ == "__main__":
    import sys
    
    print("SPI Communication Examples")
    print("=" * 50)
    print("Pin connections:")
    print("  MOSI (Master Out): GPIO 10, Pin 19")
    print("  MISO (Master In): GPIO 9, Pin 21")
    print("  SCLK (Clock): GPIO 11, Pin 23")
    print("  CE0 (Chip Enable 0): GPIO 8, Pin 24")
    print("  CE1 (Chip Enable 1): GPIO 7, Pin 26")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "basic":
            example_basic_read_write()
        elif command == "continuous":
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            example_continuous_read(duration)
        elif command == "adc":
            example_mcp3008_adc()
        else:
            print("Unknown command")
    else:
        print("Usage examples:")
        print("  python3 spi_example.py basic              - Basic read/write")
        print("  python3 spi_example.py continuous [time]  - Continuous read")
        print("  python3 spi_example.py adc                - MCP3008 ADC example")
        print("\nNote: Install spidev if not available:")
        print("  pip3 install spidev")

