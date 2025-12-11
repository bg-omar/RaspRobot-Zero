# Installing Python Packages on Ubuntu

## Quick Fix for Missing Python Packages

If you get `ModuleNotFoundError` for packages like `smbus2`, `gpiozero`, etc., you need to install them as **Python packages**, not system packages.

## Using Conda (Recommended)

### Activate the Project Environment

```bash
# Activate the rasprobot-zero environment
conda activate rasprobot-zero

# Now run your scripts
python gpio_examples/i2c_example.py scan
```

### Install Packages in Current Conda Environment

```bash
# If you're in base environment and want to install there
pip install smbus2

# Or install all requirements
pip install -r requirements.txt

# Or use conda (if package is available)
conda install -c conda-forge smbus2
```

### Create/Update Conda Environment

```bash
# Create environment from environment.yml (includes all packages)
conda env create -f environment.yml

# Or update existing environment
conda env update -f environment.yml --prune
```

## Using pip (Without Conda)

### Install for Current User

```bash
# Install single package
pip3 install --user smbus2

# Install all requirements
pip3 install --user -r requirements.txt
```

### Install in Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## Common Packages Needed

### For I2C Communication
```bash
pip install smbus2
# Or: conda install -c conda-forge smbus2
```

### For SPI Communication
```bash
pip install spidev
```

### For GPIO Control
```bash
pip install gpiozero RPi.GPIO
# Or: conda install -c conda-forge gpiozero
```

### For Camera
```bash
# IMPORTANT: libcamera is a SYSTEM package, not a Python package!
# First install system dependencies:
sudo apt install -y libcamera-dev python3-libcamera libcamera-apps

# Then install Python library:
pip install picamera2
```

### For Serial/UART
```bash
pip install pyserial
```

## Ubuntu-Specific System Dependencies

Before installing Python packages, make sure system dependencies are installed:

```bash
# Update package list
sudo apt update

# Install system dependencies
sudo apt install -y \
    python3-pip \
    python3-dev \
    build-essential \
    libgpiod-dev \
    python3-libgpiod \
    i2c-tools

# Enable I2C (if not already enabled)
sudo modprobe i2c-dev
echo "i2c-dev" | sudo tee -a /etc/modules

# Add user to groups
sudo usermod -a -G i2c,spi,gpio,dialout $USER
# Log out and back in for changes to take effect
```

## Troubleshooting

### "pip: command not found"

```bash
# Install pip
sudo apt install -y python3-pip
```

### "Permission denied" when installing

```bash
# Use --user flag to install for current user
pip3 install --user package_name

# Or use sudo (not recommended)
sudo pip3 install package_name
```

### "Package not found" in conda

Some packages may not be available in conda repositories. Use pip instead:

```bash
conda activate rasprobot-zero
pip install package_name
```

### I2C Permission Errors

```bash
# Add user to i2c group
sudo usermod -a -G i2c $USER

# Check current groups
groups

# Log out and back in, or use:
newgrp i2c
```

## Quick Reference

| Package   |  Purpose              |  Install Command        |
|-----------|-----------------------|-------------------------|
| smbus2    | I2C communication     | `pip install smbus2`    |
| spidev    | SPI communication     | `pip install spidev`    |
| gpiozero  | GPIO control          | `pip install gpiozero`  |
| RPi.GPIO  | GPIO control (legacy) | `pip install RPi.GPIO`  |
| pyserial  | Serial/UART           | `pip install pyserial`  |
| picamera2 | Camera control        | `pip install picamera2` |
| numpy     | Numerical operations  | `pip install numpy`     |
| flask     | Web server            | `pip install flask`     |

pip install smbus2 spidev gpiozero RPi.GPIO  pyserial picamera2  numpy flask 
## Verify Installation

```bash
# Test if package is installed
python -c "import smbus2; print('smbus2 installed')"

# Or check all packages
pip list
# Or with conda:
conda list
```