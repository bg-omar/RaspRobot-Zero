# Troubleshooting Guide

## Package Installation Issues

### "ModuleNotFoundError: No module named 'smbus2'"

This error occurs because `smbus2` is a **Python package**, not a system package. You cannot install it with `apt`.

**Solution for Conda users:**

```bash
# Option 1: Activate the rasprobot-zero environment (recommended)
conda activate rasprobot-zero
python gpio_examples/i2c_example.py scan

# Option 2: Install smbus2 in current conda environment
pip install smbus2
# Or with conda (if available)
conda install -c conda-forge smbus2

# Option 3: Install all requirements in current environment
pip install -r requirements.txt
```

**Solution for pip users:**

```bash
# Install smbus2 for current user
pip3 install --user smbus2

# Or install all requirements
pip3 install --user -r requirements.txt
```

**Ubuntu-specific note:** On Ubuntu, you may also need to ensure I2C is enabled:

```bash
# Check if I2C is enabled
lsmod | grep i2c

# Enable I2C if not already enabled
sudo modprobe i2c-dev
echo "i2c-dev" | sudo tee -a /etc/modules

# Add user to i2c group
sudo usermod -a -G i2c $USER
# Log out and back in for changes to take effect
```

### "Unable to locate package libgpiod2"

This error occurs because `libgpiod2` may not be available in all Ubuntu repositories. This is **not a problem** - `libgpiod-dev` is sufficient for GPIO operations.

**Solution:**
```bash
# Install only the required packages
sudo apt install -y libgpiod-dev python3-libgpiod

# The libgpiod2 package is optional and not required
```

The setup scripts have been updated to handle this automatically. If you see a warning about `libgpiod2`, you can safely ignore it.

### Alternative: Install libgpiod2 from source (if needed)

If you specifically need `libgpiod2`, you can try:

```bash
# Check available versions
apt-cache search libgpiod

# Or install from source
sudo apt install -y build-essential pkg-config
git clone https://github.com/brgl/libgpiod.git
cd libgpiod
./autogen.sh
./configure
make
sudo make install
```

However, this is **not necessary** for normal GPIO operations.

## GPIO Not Working

### Check if GPIO is accessible

```bash
# Check if user is in gpio group
groups

# Check GPIO device
ls -l /dev/gpiochip*

# Test with gpiozero (works on Ubuntu)
python3 -c "from gpiozero import LED; print('GPIO libraries working')"
```

### Ubuntu-specific GPIO setup

Ubuntu uses `libgpiod` instead of the traditional RPi.GPIO. The `gpiozero` library works well on Ubuntu:

```python
from gpiozero import LED, Button
led = LED(17)
led.on()
```

## Camera Not Detected

### "ModuleNotFoundError: No module named 'libcamera'"

This error occurs because `libcamera` is a **system library**, not a Python package. You cannot install it with `pip`.

**Solution:**

```bash
# Install libcamera system packages
sudo apt update
sudo apt install -y libcamera-dev python3-libcamera libcamera-apps

# If using conda, the Python bindings should work after system install
# If not, you may need to install picamera2 in the conda environment
conda activate rasprobot-zero
pip install picamera2
```

**Note:** On Ubuntu, `libcamera` is the modern camera stack. The `picamera2` Python library depends on the system `libcamera` library.

### Check camera connection

```bash
# List video devices
ls -l /dev/video*

# Check camera info
vcgencmd get_camera

# Test camera with libcamera
libcamera-hello --list-cameras
```

### Enable camera on Ubuntu

```bash
# May need to enable in device tree
sudo nano /boot/firmware/config.txt
# Add: start_x=1

# Or check if camera module is loaded
lsmod | grep bcm2835

# Check if camera is detected
libcamera-hello --list-cameras
```

## I2C/SPI Permission Errors

```bash
# Add user to groups
sudo usermod -a -G i2c,spi,gpio,dialout $USER

# Log out and back in
# Or use: newgrp i2c
```

## Conda Environment Issues

### Environment not activating

```bash
# Reinitialize conda
conda init bash
source ~/.bashrc

# Or manually activate
source $HOME/miniforge3/etc/profile.d/conda.sh
conda activate rasprobot-zero
```

### Packages not installing

Some packages may need to be installed via pip instead of conda:

```bash
conda activate rasprobot-zero
pip install package_name
```

## Common Error Messages

### "Permission denied" on GPIO

```bash
# Add to gpio group
sudo usermod -a -G gpio $USER
# Log out and back in
```

### "Module not found" errors

```bash
# Make sure environment is activated
conda activate rasprobot-zero

# Or install missing package
pip install missing_package_name
```

### "Camera not found"

1. Check physical connection
2. Verify camera is enabled in firmware
3. Check permissions: `ls -l /dev/video*`
4. Try: `sudo modprobe bcm2835-v4l2` (if available)

## Getting Help

- Check the main README.md for detailed setup instructions
- Review QUICKSTART.md for quick setup steps
- Verify all connections match pinout diagrams
- Ensure interfaces are enabled (I2C, SPI, Camera)
- Check user permissions and groups

