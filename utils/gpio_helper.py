#!/usr/bin/env python3
"""
GPIO Helper Functions
Utility functions for GPIO operations on Raspberry Pi Zero W2
"""

from gpiozero import LED, Button, PWMLED, DigitalInputDevice, DigitalOutputDevice
from smbus2 import SMBus
import time

class GPIOHelper:
    """Helper class for GPIO operations"""
    
    # Pin mapping reference
    PIN_MAP = {
        # Power
        "3V3_1": 1, "3V3_2": 17,
        "5V_1": 2, "5V_2": 4,
        "GND": [6, 9, 14, 20, 25, 30, 34, 39],
        
        # I2C
        "SDA": 2,  # GPIO 2, Pin 3
        "SCL": 3,  # GPIO 3, Pin 5
        
        # SPI
        "MOSI": 10,  # GPIO 10, Pin 19
        "MISO": 9,   # GPIO 9, Pin 21
        "SCLK": 11,  # GPIO 11, Pin 23
        "CE0": 8,    # GPIO 8, Pin 24
        "CE1": 7,    # GPIO 7, Pin 26
        
        # UART
        "TXD": 14,  # GPIO 14, Pin 8
        "RXD": 15,  # GPIO 15, Pin 10
        
        # PWM
        "PWM0": 12,  # GPIO 12, Pin 32
        "PWM1": 13,  # GPIO 13, Pin 33
    }
    
    @staticmethod
    def create_led(pin, active_high=True):
        """Create an LED object"""
        return LED(pin, active_high=active_high)
    
    @staticmethod
    def create_button(pin, pull_up=True):
        """Create a button object"""
        return Button(pin, pull_up=pull_up)
    
    @staticmethod
    def create_pwm_led(pin):
        """Create a PWM LED object"""
        return PWMLED(pin)
    
    @staticmethod
    def create_i2c_bus(bus_number=1):
        """Create an I2C bus object"""
        try:
            return SMBus(bus_number)
        except Exception as e:
            print(f"Error creating I2C bus: {e}")
            return None
    
    @staticmethod
    def scan_i2c(bus_number=1):
        """Scan I2C bus for devices"""
        devices = []
        try:
            bus = SMBus(bus_number)
            for address in range(0x03, 0x78):
                try:
                    bus.read_byte(address)
                    devices.append(hex(address))
                except:
                    pass
            bus.close()
        except Exception as e:
            print(f"Error scanning I2C: {e}")
        return devices
    
    @staticmethod
    def blink_led(pin, times=5, on_time=0.5, off_time=0.5):
        """Blink an LED"""
        led = LED(pin)
        try:
            for _ in range(times):
                led.on()
                time.sleep(on_time)
                led.off()
                time.sleep(off_time)
        finally:
            led.off()
            led.close()
    
    @staticmethod
    def fade_led(pin, duration=2, steps=50):
        """Fade an LED in and out"""
        led = PWMLED(pin)
        try:
            step_delay = duration / (steps * 2)
            # Fade in
            for i in range(steps):
                led.value = i / steps
                time.sleep(step_delay)
            # Fade out
            for i in range(steps, 0, -1):
                led.value = i / steps
                time.sleep(step_delay)
        finally:
            led.off()
            led.close()
    
    @staticmethod
    def wait_for_button(pin, timeout=None):
        """Wait for button press"""
        button = Button(pin)
        try:
            if timeout:
                start_time = time.time()
                while not button.is_pressed:
                    if time.time() - start_time > timeout:
                        return False
                    time.sleep(0.1)
            else:
                button.wait_for_press()
            return True
        finally:
            button.close()
    
    @staticmethod
    def read_i2c_register(bus, address, register):
        """Read a register from I2C device"""
        try:
            return bus.read_byte_data(address, register)
        except Exception as e:
            print(f"Error reading I2C register: {e}")
            return None
    
    @staticmethod
    def write_i2c_register(bus, address, register, value):
        """Write to a register on I2C device"""
        try:
            bus.write_byte_data(address, register, value)
            return True
        except Exception as e:
            print(f"Error writing I2C register: {e}")
            return False


def get_pin_info(pin_name):
    """Get information about a pin"""
    helper = GPIOHelper()
    if pin_name in helper.PIN_MAP:
        pin_info = helper.PIN_MAP[pin_name]
        if isinstance(pin_info, list):
            return f"{pin_name}: {pin_info} (multiple GND pins)"
        else:
            return f"{pin_name}: GPIO {pin_info}"
    else:
        return f"Pin {pin_name} not found in pin map"


if __name__ == "__main__":
    print("GPIO Helper Functions")
    print("=" * 50)
    print("\nPin Reference:")
    helper = GPIOHelper()
    for pin_name, pin_info in helper.PIN_MAP.items():
        if not isinstance(pin_info, list):
            print(f"  {pin_name}: GPIO {pin_info}")
    
    print("\nExample usage:")
    print("  from utils.gpio_helper import GPIOHelper")
    print("  helper = GPIOHelper()")
    print("  led = helper.create_led(17)")
    print("  led.on()")

