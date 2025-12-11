# Quick Start Guide

## Prerequisites

- Raspberry Pi Zero W2 with **Raspberry Pi OS Lite (64-bit)** or Ubuntu Lite Server
  - **Recommended:** Raspberry Pi OS Lite for better GPIO/camera support
  - See `OS_SELECTION_GUIDE.md` for OS selection help
- Raspberry Pi Camera Module connected
- Internet connection for package installation

## Step 1: Initial Setup

### Option A: Using Conda (Recommended)

```bash
# Clone or copy this project to your Pi
cd ~
# (Copy project files here)

# Install Miniconda if not already installed
# Download: https://github.com/conda-forge/miniforge/releases
# For Raspberry Pi: Miniforge3-Linux-aarch64.sh

# Make conda setup script executable
chmod +x setup_conda.sh

# Run conda setup script
./setup_conda.sh

# Activate conda environment (or it will auto-activate if enabled during setup)
conda activate rasprobot-zero

# The setup script will ask if you want auto-activation on login
# You can also enable/disable it later:
# ./enable_auto_activate.sh enable   # Enable auto-activation
# ./enable_auto_activate.sh disable  # Disable auto-activation
# ./enable_auto_activate.sh status   # Check status
```

### Option B: Using pip/venv

```bash
# Clone or copy this project to your Pi
cd ~
# (Copy project files here)

# Make setup script executable
chmod +x setup.sh

# Run setup script
./setup.sh
```

### Manual Setup (if scripts don't work):

**With Conda:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install system dependencies
sudo apt install -y git build-essential libgpiod-dev i2c-tools ffmpeg
# Note: libgpiod2 may not be available on all Ubuntu versions - libgpiod-dev is sufficient

# Create conda environment
conda env create -f environment.yml

# Activate environment
conda activate rasprobot-zero

# Add user to groups
sudo usermod -a -G gpio,dialout $USER
# Log out and back in for changes to take effect
```

**With pip:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3-pip python3-dev git build-essential \
    libgpiod-dev python3-libgpiod i2c-tools
# Note: libgpiod2 may not be available on all Ubuntu versions - libgpiod-dev is sufficient

# Install Python packages
pip3 install --user -r requirements.txt

# Add user to groups
sudo usermod -a -G gpio,dialout $USER
# Log out and back in for changes to take effect
```

## Step 2: Enable Interfaces (Ubuntu-specific)

Ubuntu Lite Server may require different steps than Raspberry Pi OS:

### Enable I2C:
```bash
# Check if I2C is enabled 
# If not, enable it
lsmod | grep i2c

sudo modprobe i2c-dev
echo "i2c-dev" | sudo tee -a /etc/modules
```

### Enable SPI:
```bash
# Check if SPI is enabled
# If not, enable it
lsmod | grep spi

sudo modprobe spi-dev
echo "spi-dev" | sudo tee -a /etc/modules
```

### Enable Camera:
```bash
# Install libcamera system packages (REQUIRED)
sudo apt install -y libcamera-dev python3-libcamera libcamera-apps

# Check camera
ls /dev/video*

# Test camera detection
libcamera-hello --list-cameras

# May need to enable in device tree or config.txt
# Check: /boot/firmware/config.txt or /boot/config.txt
```

## Step 3: Test GPIO

### Test I2C:
```bash
# If using conda, make sure environment is activated
conda activate rasprobot-zero

# If you get "ModuleNotFoundError: No module named 'smbus2'", install it:
# pip install smbus2
# Or install all requirements: pip install -r requirements.txt

# Scan for I2C devices
python gpio_examples/i2c_example.py scan
# Or: python3 gpio_examples/i2c_example.py scan

# Or use i2cdetect
sudo i2cdetect -y 1
```

### Test Basic GPIO:
```bash
# LED blink (connect LED to GPIO 17)
python gpio_examples/basic_gpio.py blink
# Or: python3 gpio_examples/basic_gpio.py blink
```

### Test SPI:
```bash
# Basic SPI test
python gpio_examples/spi_example.py basic
```

### Test UART:
```bash
# Basic UART test (may need to disable console on serial)
python gpio_examples/uart_example.py basic
```

## Step 4: Test Camera

### Capture a test image:
```bash
python camera_examples/capture_image.py single test.jpg
# Or: python3 camera_examples/capture_image.py single test.jpg
```

### Check camera info:
```bash
python camera_examples/capture_image.py info
```

### Record a video:
```bash
python camera_examples/capture_video.py record test_video.h264 10
```

## Common Issues

### GPIO Not Working on Ubuntu

Ubuntu uses different GPIO drivers than Raspberry Pi OS. Try:

1. **Use libgpiod instead of RPi.GPIO:**
   ```python
   import gpiod
   chip = gpiod.Chip('gpiochip0')
   line = chip.get_line(17)
   line.request(consumer='test', type=gpiod.LINE_REQ_DIR_OUT)
   line.set_value(1)
   ```

2. **Check permissions:**
   ```bash
   groups  # Should show 'gpio'
   ls -l /dev/gpiochip*
   ```

3. **Use gpiozero (works better on Ubuntu):**
   ```python
   from gpiozero import LED
   led = LED(17)
   led.on()
   ```

### Camera Not Detected

1. Check physical connection
2. Verify camera is enabled in firmware
3. Check permissions: `ls -l /dev/video*`
4. Try: `sudo modprobe bcm2835-v4l2` (if available)

### I2C/SPI Permission Errors

```bash
# Add user to groups
sudo usermod -a -G i2c,spi $USER
# Log out and back in
```

## Example Projects

### 1. LED Control with Button
```python
from gpiozero import LED, Button
from signal import pause

led = LED(17)
button = Button(2)

button.when_pressed = led.on
button.when_released = led.off

pause()
```

### 2. I2C Sensor Reading
```python
from smbus2 import SMBus

bus = SMBus(1)
address = 0x48  # Your sensor address

data = bus.read_byte_data(address, 0x00)
print(f"Sensor value: {data}")
```

### 3. Camera Timelapse
```bash
python3 camera_examples/capture_video.py timelapse output_dir 5 20
```

## Next Steps

- Read the full README.md for detailed documentation
- Explore example scripts in `gpio_examples/` and `camera_examples/`
- Check `utils/gpio_helper.py` for utility functions
- Refer to pinout diagrams (gpio.png, raspberry-pi-zero-pinout.png)

## Getting Help

- Check troubleshooting section in README.md
- Verify all connections match pinout diagrams
- Ensure interfaces are enabled
- Check user permissions and groups