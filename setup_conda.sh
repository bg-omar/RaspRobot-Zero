#!/bin/bash
# Conda setup script for RaspRobot-Zero project
# Run this script on your Raspberry Pi Zero W2 with Raspberry Pi OS or Ubuntu

echo "=========================================="
echo "RaspRobot-Zero Conda Setup Script"
echo "=========================================="

# Check if conda is installed
if ! command -v conda &> /dev/null; then
    echo "Conda not found. Installing Miniconda..."
    
    # Download Miniconda for Linux ARM64 (Raspberry Pi)
    cd /tmp
    wget https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-aarch64.sh
    chmod +x Miniforge3-Linux-aarch64.sh
    ./Miniforge3-Linux-aarch64.sh -b -p $HOME/miniforge3
    
    # Initialize conda
    $HOME/miniforge3/bin/conda init bash
    source $HOME/.bashrc
    
    echo "Conda installed. Please restart your terminal or run: source ~/.bashrc"
    exit 0
fi

# Update system packages
echo "Updating system packages..."
sudo apt update
sudo apt upgrade -y

# Install system dependencies
echo "Installing system dependencies..."
sudo apt install -y \
    git \
    build-essential \
    libgpiod-dev \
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

# Create conda environment
echo "Creating conda environment from environment.yml..."
conda env create -f environment.yml

# Activate environment
echo "Activating conda environment..."
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate rasprobot-zero

# Add user to necessary groups
echo "Adding user to gpio and dialout groups..."
sudo usermod -a -G gpio,dialout $USER

# Make scripts executable
echo "Making scripts executable..."
chmod +x gpio_examples/*.py
chmod +x camera_examples/*.py
chmod +x utils/*.py

# Ask if user wants auto-activation on login
echo ""
echo "=========================================="
read -p "Do you want to auto-activate 'rasprobot-zero' environment on login? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Check if already added to avoid duplicates
    if ! grep -q "conda activate rasprobot-zero" ~/.bashrc; then
        echo "Adding auto-activation to ~/.bashrc..."
        echo "" >> ~/.bashrc
        echo "# Auto-activate rasprobot-zero conda environment" >> ~/.bashrc
        echo "conda activate rasprobot-zero 2>/dev/null || true" >> ~/.bashrc
        echo "✓ Auto-activation enabled"
    else
        echo "Auto-activation already configured in ~/.bashrc"
    fi
else
    echo "Auto-activation skipped. You can enable it later with:"
    echo "  echo 'conda activate rasprobot-zero' >> ~/.bashrc"
fi

echo ""
echo "=========================================="
echo "Conda setup complete!"
echo "=========================================="
echo ""
if grep -q "conda activate rasprobot-zero" ~/.bashrc; then
    echo "✓ Environment will auto-activate on login"
    echo "  To disable, remove the line from ~/.bashrc"
else
    echo "To activate the environment manually, run:"
    echo "  conda activate rasprobot-zero"
fi
echo ""
echo "Next steps:"
echo "1. Log out and log back in for group changes and auto-activation to take effect"
echo "2. Enable interfaces: sudo raspi-config (if available)"
if ! grep -q "conda activate rasprobot-zero" ~/.bashrc; then
    echo "3. Activate environment: conda activate rasprobot-zero"
fi
echo "4. Test I2C: python gpio_examples/i2c_example.py scan"
echo "5. Test camera: python camera_examples/capture_image.py test"
echo ""

