#!/usr/bin/env python3
"""
Basic GPIO Example for Raspberry Pi Zero W2
Demonstrates simple input/output operations using gpiozero library
"""

from gpiozero import LED, Button
from signal import pause
import time

def example_led_blink():
    """Simple LED blink example"""
    print("LED Blink Example")
    print("Connect LED to GPIO 17 (Pin 11) with 220Ω resistor")
    
    led = LED(17)  # GPIO 17, Pin 11
    
    try:
        for i in range(10):
            led.on()
            print(f"LED ON - Iteration {i+1}")
            time.sleep(0.5)
            led.off()
            print(f"LED OFF - Iteration {i+1}")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        led.off()
        print("LED turned off")


def example_button_led():
    """Button controlling LED example"""
    print("Button + LED Example")
    print("Connect button to GPIO 2 (Pin 3) and LED to GPIO 17 (Pin 11)")
    
    led = LED(17)  # GPIO 17, Pin 11
    button = Button(2, pull_up=True)  # GPIO 2, Pin 3, internal pull-up
    
    def button_pressed():
        print("Button pressed - LED ON")
        led.on()
    
    def button_released():
        print("Button released - LED OFF")
        led.off()
    
    button.when_pressed = button_pressed
    button.when_released = button_released
    
    print("Press button to control LED. Press Ctrl+C to exit.")
    try:
        pause()
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        led.off()


def example_pwm():
    """PWM (Pulse Width Modulation) example for dimming LED"""
    print("PWM Example - LED Dimming")
    print("Connect LED to GPIO 18 (Pin 12) with 220Ω resistor")
    
    from gpiozero import PWMLED
    
    led = PWMLED(18)  # GPIO 18, Pin 12 (PWM capable)
    
    try:
        print("Fading LED in and out...")
        while True:
            # Fade in
            for brightness in range(0, 101, 5):
                led.value = brightness / 100.0
                time.sleep(0.05)
            
            # Fade out
            for brightness in range(100, -1, -5):
                led.value = brightness / 100.0
                time.sleep(0.05)
    except KeyboardInterrupt:
        print("\nStopped by user")
    finally:
        led.off()


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        example = sys.argv[1]
        if example == "blink":
            example_led_blink()
        elif example == "button":
            example_button_led()
        elif example == "pwm":
            example_pwm()
        else:
            print("Usage: python3 basic_gpio.py [blink|button|pwm]")
    else:
        print("Basic GPIO Examples")
        print("Usage: python3 basic_gpio.py [blink|button|pwm]")
        print("\nExamples:")
        print("  python3 basic_gpio.py blink   - LED blink example")
        print("  python3 basic_gpio.py button  - Button + LED example")
        print("  python3 basic_gpio.py pwm     - PWM dimming example")

