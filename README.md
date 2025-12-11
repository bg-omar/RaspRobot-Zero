# RaspRobot-Zero Setup Guide

Complete setup guide for Raspberry Pi Zero W2 for GPIO control and camera integration.

## Hardware Requirements

- Raspberry Pi Zero W2
- Raspberry Pi OS (Lite recommended) or Ubuntu Lite Server
- Raspberry Pi Camera Module (v1 or v2)
- MicroSD Card (8GB+, 16GB+ recommended)
- Power supply (5V, 2.5A recommended)
- GPIO modules (Arduino-compatible sensors/actuators)

## Operating System

**Recommended: Raspberry Pi OS Lite (64-bit)**
- Better GPIO and camera support
- Native Raspberry Pi optimizations
- See `OS_SELECTION_GUIDE.md` for details

**Alternative: Ubuntu Lite Server**
- Works but may require additional setup
- See Ubuntu-specific notes in this guide

## Initial Setup

### Option A: Using Conda (Recommended)

Conda provides better dependency management and isolation. To use conda:

```bash
# Install Miniconda (if not already installed)
# Download from: https://github.com/conda-forge/miniforge/releases
# For Raspberry Pi: Miniforge3-Linux-aarch64.sh

# Create conda environment from environment.yml
conda env create -f environment.yml

# Activate the environment
conda activate rasprobot-zero

# Run setup script (will ask if you want auto-activation on login)
chmod +x setup_conda.sh
./setup_conda.sh
```

Or manually:

```bash
# Install system dependencies
sudo apt update && sudo apt upgrade -y
sudo apt install -y git build-essential libgpiod-dev i2c-tools ffmpeg
# Note: libgpiod2 may not be available on all Ubuntu versions - libgpiod-dev is sufficient

# Create and activate conda environment
conda env create -f environment.yml
conda activate rasprobot-zero

# Add user to groups
sudo usermod -a -G gpio,dialout $USER
# Log out and back in for changes to take effect

# Optional: Enable auto-activation of conda environment on login
# The setup script will ask, or run manually:
# ./enable_auto_activate.sh enable
```

### Option B: Using pip/venv

### 1. Enable GPIO and Camera Interfaces

**On Raspberry Pi OS:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Enable interfaces using raspi-config (RECOMMENDED)
sudo raspi-config
# Navigate to: Interface Options
# Enable: I2C, SPI, Camera, Serial Port

# Or enable manually
sudo modprobe i2c-dev
sudo modprobe spi-dev
echo "i2c-dev" | sudo tee -a /etc/modules
echo "spi-dev" | sudo tee -a /etc/modules
```

**On Ubuntu:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install -y python3-pip python3-dev python3-venv git build-essential

# Enable interfaces manually (raspi-config not available)
sudo modprobe i2c-dev
sudo modprobe spi-dev
echo "i2c-dev" | sudo tee -a /etc/modules
echo "spi-dev" | sudo tee -a /etc/modules
```

### 2. Install Python GPIO Libraries

```bash
# Install system dependencies
sudo apt install -y libgpiod-dev libgpiod2 python3-libgpiod

# Install Python packages
pip3 install --user -r requirements.txt
# Or install individually:
# pip3 install --user RPi.GPIO gpiozero pigpio smbus2 spidev pyserial picamera2
```

### 3. Enable GPIO Access (Ubuntu-specific)

Ubuntu doesn't use the same GPIO system as Raspberry Pi OS. You have two options:

#### Option A: Using libgpiod (Recommended for Ubuntu)
```bash
sudo apt install -y libgpiod-dev python3-libgpiod
# Note: libgpiod2 package may not be available - libgpiod-dev is sufficient
```

#### Option B: Using RPi.GPIO (May require additional setup)
```bash
# Add user to gpio group
sudo usermod -a -G gpio $USER
# Log out and back in for changes to take effect
```

### 4. Camera Setup

```bash
# Install libcamera system packages (REQUIRED for picamera2)
sudo apt install -y libcamera-dev python3-libcamera libcamera-apps

# Install Python picamera2 library
pip3 install --user picamera2
# Or with conda: pip install picamera2

# For Ubuntu, you may need to enable camera in device tree
# Check if camera is detected
ls /dev/video*

# Test camera
libcamera-hello --list-cameras
```

## GPIO Pin Reference

### Power Pins
- **Pin 1, 17**: 3.3V
- **Pin 2, 4**: 5V
- **Pin 6, 9, 14, 20, 25, 30, 34, 39**: Ground

### Communication Interfaces

#### I2C (for sensors, displays)
- **Pin 3**: GPIO 2 (SDA)
- **Pin 5**: GPIO 3 (SCL)

#### SPI (for high-speed modules)
- **Pin 19**: GPIO 10 (MOSI)
- **Pin 21**: GPIO 9 (MISO)
- **Pin 23**: GPIO 11 (SCLK)
- **Pin 24**: GPIO 8 (CE0)
- **Pin 26**: GPIO 7 (CE1)

#### UART (Serial communication)
- **Pin 8**: GPIO 14 (TXD)
- **Pin 10**: GPIO 15 (RXD)

### General Purpose GPIO
- GPIO 4, 5, 6, 12, 13, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27

## Project Structure

```
RaspRobot-Zero/
├── README.md                 # This file
├── requirements.txt          # Python dependencies (for pip)
├── environment.yml           # Conda environment file
├── setup.sh                  # Setup script (pip/venv)
├── setup_conda.sh            # Setup script (conda)
├── enable_auto_activate.sh    # Enable/disable auto-activation
├── gpio_examples/            # GPIO example scripts
│   ├── i2c_example.py       # I2C communication example
│   ├── spi_example.py       # SPI communication example
│   ├── uart_example.py      # UART/serial communication example
│   └── basic_gpio.py        # Basic GPIO input/output
├── camera_examples/          # Camera example scripts
│   ├── capture_image.py     # Capture single image
│   ├── capture_video.py     # Record video
│   └── camera_stream.py     # Live camera stream
└── utils/                    # Utility functions
    └── gpio_helper.py        # GPIO helper functions
```

## Usage Examples

### Basic GPIO Control
```python
from gpiozero import LED, Button
from signal import pause

led = LED(17)
button = Button(2)

button.when_pressed = led.on
button.when_released = led.off

pause()
```

### I2C Communication
```python
from smbus2 import SMBus

bus = SMBus(1)  # I2C bus 1
address = 0x48  # Device address

# Read byte
data = bus.read_byte(address)
```

### Camera Capture
```python
from picamera2 import Picamera2

picam2 = Picamera2()
picam2.start()
picam2.capture_file("image.jpg")
picam2.stop()
```

## Troubleshooting

### GPIO Not Working
- Check if user is in `gpio` group: `groups`
- Try running with `sudo` (not recommended for production)
- Verify pin numbers match your hardware

### Camera Not Detected
- Check camera connection
- Verify camera is enabled: `vcgencmd get_camera`
- Check permissions: `ls -l /dev/video*`

### I2C/SPI Issues
- Verify interfaces are enabled: `lsmod | grep i2c`
- Check device permissions: `ls -l /dev/i2c*`
- Install missing drivers: `sudo apt install i2c-tools`

## Additional Resources

- [Raspberry Pi GPIO Documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)
- [Picamera2 Documentation](https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf)
- [GPIO Zero Documentation](https://gpiozero.readthedocs.io/)

