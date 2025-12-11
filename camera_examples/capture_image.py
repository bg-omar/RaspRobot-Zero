#!/usr/bin/env python3
"""
Raspberry Pi Camera - Image Capture Example
Captures single images using picamera2 library
"""

from picamera2 import Picamera2
import time
import os

def capture_single_image(filename="image.jpg", resolution=(1920, 1080)):
    """Capture a single image"""
    print(f"Capturing image: {filename}")
    print(f"Resolution: {resolution[0]}x{resolution[1]}")
    
    # Initialize camera
    picam2 = Picamera2()
    
    try:
        # Configure camera
        config = picam2.create_still_configuration(main={"size": resolution})
        picam2.configure(config)
        
        # Start camera
        picam2.start()
        print("Camera started, waiting for stabilization...")
        time.sleep(2)  # Allow camera to stabilize
        
        # Capture image
        print("Capturing...")
        picam2.capture_file(filename)
        print(f"Image saved: {filename}")
        
        # Get file size
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"File size: {size / 1024:.2f} KB")
        
    except Exception as e:
        print(f"Error capturing image: {e}")
        print("Make sure:")
        print("  1. Camera is connected properly")
        print("  2. Camera interface is enabled: sudo raspi-config")
        print("  3. Permissions are correct")
    finally:
        picam2.stop()
        print("Camera stopped")


def capture_multiple_images(count=5, prefix="image", delay=1):
    """Capture multiple images"""
    print(f"Capturing {count} images...")
    
    picam2 = Picamera2()
    
    try:
        config = picam2.create_still_configuration()
        picam2.configure(config)
        picam2.start()
        time.sleep(2)
        
        for i in range(count):
            filename = f"{prefix}_{i+1:03d}.jpg"
            print(f"Capturing image {i+1}/{count}: {filename}")
            picam2.capture_file(filename)
            time.sleep(delay)
        
        print(f"Captured {count} images")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        picam2.stop()


def capture_with_settings(filename="image.jpg", resolution=(1920, 1080), 
                         brightness=0, contrast=1.0, saturation=1.0):
    """Capture image with custom settings"""
    print(f"Capturing with custom settings: {filename}")
    
    picam2 = Picamera2()
    
    try:
        config = picam2.create_still_configuration(main={"size": resolution})
        picam2.configure(config)
        picam2.start()
        time.sleep(2)
        
        # Adjust camera controls
        controls = picam2.camera_controls
        if 'Brightness' in controls:
            picam2.set_controls({"Brightness": brightness})
        if 'Contrast' in controls:
            picam2.set_controls({"Contrast": contrast})
        if 'Saturation' in controls:
            picam2.set_controls({"Saturation": saturation})
        
        print(f"Settings: Brightness={brightness}, Contrast={contrast}, Saturation={saturation}")
        
        picam2.capture_file(filename)
        print(f"Image saved: {filename}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        picam2.stop()


def list_camera_info():
    """List camera information and capabilities"""
    print("=" * 50)
    print("Camera Information")
    print("=" * 50)
    
    picam2 = Picamera2()
    
    try:
        # Get camera info
        camera_info = picam2.camera_properties
        print("Camera Properties:")
        for key, value in camera_info.items():
            print(f"  {key}: {value}")
        
        print("\nAvailable Controls:")
        controls = picam2.camera_controls
        for control in controls:
            print(f"  {control}")
        
        print("\nSupported Resolutions:")
        # Try to get sensor modes
        try:
            sensor_modes = picam2.sensor_modes
            for i, mode in enumerate(sensor_modes):
                print(f"  Mode {i}: {mode}")
        except:
            print("  (Unable to retrieve sensor modes)")
            
    except Exception as e:
        print(f"Error getting camera info: {e}")


if __name__ == "__main__":
    import sys
    
    print("Raspberry Pi Camera - Image Capture")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "single":
            filename = sys.argv[2] if len(sys.argv) > 2 else "image.jpg"
            capture_single_image(filename)
        elif command == "multiple":
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 5
            prefix = sys.argv[3] if len(sys.argv) > 3 else "image"
            capture_multiple_images(count, prefix)
        elif command == "info":
            list_camera_info()
        elif command == "custom":
            filename = sys.argv[2] if len(sys.argv) > 2 else "image.jpg"
            try:
                brightness = int(sys.argv[3]) if len(sys.argv) > 3 else 0
                contrast = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
                saturation = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
                capture_with_settings(filename, brightness=brightness, contrast=contrast, saturation=saturation)
            except (ValueError, IndexError) as e:
                print(f"Error parsing arguments: {e}")
                print("Usage: python3 capture_image.py custom [filename] [brightness] [contrast] [saturation]")
                print("Example: python3 capture_image.py custom test.jpg 10 1.5 1.2")
        else:
            print("Unknown command")
    else:
        print("Usage examples:")
        print("  python3 capture_image.py single [filename]     - Capture single image")
        print("  python3 capture_image.py multiple [count] [prefix] - Capture multiple images")
        print("  python3 capture_image.py info                  - Show camera information")
        print("  python3 capture_image.py custom [filename] [brightness] [contrast] [saturation] - Custom settings")
        print("\nDefault: Capturing single image...")
        capture_single_image()

