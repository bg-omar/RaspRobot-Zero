#!/usr/bin/env python3
"""
UART/Serial Communication Example for Raspberry Pi Zero W2
Demonstrates serial communication with Arduino modules
"""

import serial
import time

# UART settings
UART_PORT = '/dev/ttyS0'  # Hardware UART (GPIO 14/15)
# Alternative: '/dev/ttyAMA0' or '/dev/serial0'
BAUD_RATE = 9600  # Common baud rates: 9600, 115200, etc.

def init_uart(port=UART_PORT, baudrate=BAUD_RATE, timeout=1):
    """Initialize UART connection"""
    try:
        uart = serial.Serial(
            port=port,
            baudrate=baudrate,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=timeout
        )
        print(f"UART initialized: {port} at {baudrate} baud")
        return uart
    except Exception as e:
        print(f"Error initializing UART: {e}")
        print("Make sure:")
        print("  1. Serial port is enabled: sudo raspi-config")
        print("  2. User has permission: sudo usermod -a -G dialout $USER")
        print("  3. Port is correct (check with: ls -l /dev/tty*)")
        return None


def send_data(uart, data):
    """Send data over UART"""
    try:
        if isinstance(data, str):
            data = data.encode('utf-8')
        bytes_written = uart.write(data)
        uart.flush()  # Ensure data is sent
        return bytes_written
    except Exception as e:
        print(f"Error sending data: {e}")
        return None


def receive_data(uart, bytes_to_read=None):
    """Receive data from UART"""
    try:
        if bytes_to_read:
            data = uart.read(bytes_to_read)
        else:
            data = uart.read(uart.in_waiting)
        return data
    except Exception as e:
        print(f"Error receiving data: {e}")
        return None


def example_basic_communication():
    """Basic UART send/receive example"""
    print("=" * 50)
    print("Basic UART Communication Example")
    print("=" * 50)
    
    uart = init_uart()
    if uart is None:
        return
    
    try:
        # Send data
        message = "Hello Arduino!\n"
        print(f"Sending: {message.strip()}")
        send_data(uart, message)
        time.sleep(0.1)
        
        # Wait for response
        time.sleep(0.5)
        if uart.in_waiting > 0:
            response = receive_data(uart)
            if response:
                print(f"Received: {response.decode('utf-8', errors='ignore').strip()}")
        else:
            print("No data received")
            
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        uart.close()
        print("UART connection closed")


def example_continuous_communication(duration=10):
    """Continuous UART communication example"""
    print("=" * 50)
    print(f"Continuous UART Communication (Duration: {duration}s)")
    print("=" * 50)
    print("Press Ctrl+C to stop")
    
    uart = init_uart()
    if uart is None:
        return
    
    try:
        start_time = time.time()
        counter = 0
        
        while time.time() - start_time < duration:
            # Send data
            message = f"Counter: {counter}\n"
            send_data(uart, message)
            print(f"Sent: {message.strip()}")
            
            # Wait and read response
            time.sleep(0.5)
            if uart.in_waiting > 0:
                response = receive_data(uart)
                if response:
                    print(f"Received: {response.decode('utf-8', errors='ignore').strip()}")
            
            counter += 1
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        uart.close()
        print("UART connection closed")


def example_arduino_communication():
    """Example for communicating with Arduino"""
    print("=" * 50)
    print("Arduino Communication Example")
    print("=" * 50)
    print("This example assumes Arduino is sending sensor data")
    
    uart = init_uart(baudrate=115200)  # Common Arduino baud rate
    if uart is None:
        return
    
    try:
        print("Listening for Arduino data...")
        print("Press Ctrl+C to stop")
        
        while True:
            if uart.in_waiting > 0:
                # Read line (assuming Arduino sends newline-terminated data)
                line = uart.readline()
                if line:
                    try:
                        data = line.decode('utf-8').strip()
                        print(f"Arduino data: {data}")
                    except:
                        print(f"Raw data: {line}")
            
            # Send command to Arduino (example)
            # Uncomment to send commands:
            # send_data(uart, "READ_SENSOR\n")
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        uart.close()
        print("UART connection closed")


def example_echo_test():
    """Echo test - send data and receive it back"""
    print("=" * 50)
    print("UART Echo Test")
    print("=" * 50)
    print("Connect TX to RX for loopback test")
    
    uart = init_uart()
    if uart is None:
        return
    
    try:
        test_messages = [
            "Hello World!",
            "Test 123",
            "UART Working"
        ]
        
        for message in test_messages:
            print(f"Sending: {message}")
            send_data(uart, message + "\n")
            time.sleep(0.5)
            
            if uart.in_waiting > 0:
                response = receive_data(uart)
                if response:
                    received = response.decode('utf-8', errors='ignore').strip()
                    print(f"Received: {received}")
                    if message in received:
                        print("✓ Echo test passed!")
                    else:
                        print("✗ Echo test failed!")
            else:
                print("No response received")
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        uart.close()
        print("UART connection closed")


if __name__ == "__main__":
    import sys
    
    print("UART/Serial Communication Examples")
    print("=" * 50)
    print("Pin connections:")
    print("  TX (Transmit): GPIO 14, Pin 8")
    print("  RX (Receive): GPIO 15, Pin 10")
    print("  Ground: Any GND pin")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "basic":
            example_basic_communication()
        elif command == "continuous":
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            example_continuous_communication(duration)
        elif command == "arduino":
            example_arduino_communication()
        elif command == "echo":
            example_echo_test()
        else:
            print("Unknown command")
    else:
        print("Usage examples:")
        print("  python3 uart_example.py basic              - Basic send/receive")
        print("  python3 uart_example.py continuous [time]  - Continuous communication")
        print("  python3 uart_example.py arduino            - Arduino communication")
        print("  python3 uart_example.py echo               - Echo/loopback test")
        print("\nNote: Install pyserial if not available:")
        print("  pip3 install pyserial")

