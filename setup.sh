#!/bin/bash
# Setup script for RaspRobot-Zero project
# Run this script on your Raspberry Pi Zero W2 with Raspberry Pi OS or Ubuntu

echo "=========================================="
echo "RaspRobot-Zero Setup Script"
echo "=========================================="

# Update system
echo "Updating system packages..."
sudo apt update
sudo apt upgrade -y

# Install system dependencies
echo "Installing system dependencies..."
sudo apt install -y \
    python3-pip \
    python3-dev \
    python3-venv \
    git \
    build-essential \
    libgpiod-dev \
    python3-libgpiod \
    i2c-tools \
    ffmpeg \
    libcamera-dev \
    python3-libcamera \
    libcamera-apps

# Try to install libgpiod2 (may not be available on all Ubuntu versions)
echo "Attempting to install libgpiod2 (optional)..."
if apt-cache show libgpiod2 &>/dev/null; then
    sudo apt install -y libgpiod2 || echo "Warning: libgpiod2 not available, skipping..."
else
    echo "Note: libgpiod2 not found in repositories, skipping (libgpiod-dev should be sufficient)"
fi

# Enable interfaces (if raspi-config is available)
if command -v raspi-config &> /dev/null; then
    echo "Enabling interfaces with raspi-config..."
    echo "Please manually enable: I2C, SPI, Camera, Serial Port"
    echo "Run: sudo raspi-config"
else
    echo "raspi-config not found. You may need to enable interfaces manually."
fi

# Add user to necessary groups
echo "Adding user to gpio and dialout groups..."
sudo usermod -a -G gpio,dialout $USER

# Install Python packages
echo "Installing Python packages..."
pip3 install --user -r requirements.txt

# Make scripts executable
echo "Making scripts executable..."
chmod +x gpio_examples/*.py
chmod +x camera_examples/*.py
chmod +x utils/*.py

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Log out and log back in for group changes to take effect"
echo "2. Enable interfaces: sudo raspi-config"
echo "3. Test I2C: python3 gpio_examples/i2c_example.py scan"
echo "4. Test camera: python3 camera_examples/capture_image.py test"
echo ""
echo "For Ubuntu-specific GPIO setup, you may need to:"
echo "  - Use libgpiod instead of RPi.GPIO"
echo "  - Check device tree overlays"
echo ""

