# Raspberry Pi OS Selection Guide

## Recommended for Raspberry Pi Zero W2

### Best Choice: **Raspberry Pi OS Lite (64-bit)**

**Why:**
- ✅ **Headless/server optimized** - Perfect for GPIO and camera projects
- ✅ **Small footprint** - Only 487 MB download, 2.8 GB storage
- ✅ **64-bit** - Better performance and compatibility
- ✅ **Latest features** - Debian Trixie (13), Kernel 6.12
- ✅ **Full GPIO support** - Native Raspberry Pi GPIO libraries
- ✅ **Camera support** - Built-in libcamera and picamera2 support
- ✅ **Compatible** - Officially supports Zero 2 W

**Download:** Raspberry Pi OS Lite (64-bit) - 487 MB

### Alternative: **Raspberry Pi OS Lite (Legacy, 64-bit)**

**When to use:**
- If you need more stability (Debian Bookworm is well-tested)
- If you encounter compatibility issues with the latest version
- If you prefer a more mature, stable base

**Download:** Raspberry Pi OS (Legacy) Lite (64-bit) - 427 MB

## Comparison Table

| Version | Size | Desktop | Best For |
|---------|------|---------|----------|
| **Raspberry Pi OS Lite (64-bit)** | 487 MB | No | **Headless projects (RECOMMENDED)** |
| Raspberry Pi OS (64-bit) | 1,266 MB | Yes | Desktop use with GPIO |
| Raspberry Pi OS Full (64-bit) | 1,924 MB | Yes | Full desktop experience |
| Raspberry Pi OS Lite (Legacy, 64-bit) | 427 MB | No | Stable headless projects |

## Installation Steps

### 1. Download and Flash

**Using Raspberry Pi Imager (Recommended):**
1. Download [Raspberry Pi Imager](https://www.raspberrypi.com/software/)
2. Insert microSD card
3. Open Imager
4. Choose "Raspberry Pi OS (other)" → "Raspberry Pi OS Lite (64-bit)"
5. Click gear icon to configure:
   - Enable SSH
   - Set username/password
   - Configure WiFi (if needed)
   - Set locale
6. Write to SD card

**Manual Download:**
- Download: Raspberry Pi OS Lite (64-bit)
- Flash using: `dd`, `balenaEtcher`, or similar tool

### 2. First Boot Setup

```bash
# SSH into your Pi (or use keyboard/monitor)
ssh pi@raspberrypi.local  # or your configured username

# Update system
sudo apt update && sudo apt upgrade -y

# Enable interfaces
sudo raspi-config
# Navigate to: Interface Options
# Enable: I2C, SPI, Camera, Serial Port
```

### 3. Install Project Dependencies

```bash
# Clone or copy this project
cd ~
# (Copy RaspRobot-Zero project files here)

# Run setup script
chmod +x setup.sh
./setup.sh

# Or with conda
chmod +x setup_conda.sh
./setup_conda.sh
```

## Why Raspberry Pi OS Instead of Ubuntu?

### Advantages of Raspberry Pi OS:
- ✅ **Native GPIO support** - RPi.GPIO works out of the box
- ✅ **Camera support** - libcamera pre-installed and configured
- ✅ **Better hardware support** - Optimized for Raspberry Pi hardware
- ✅ **raspi-config** - Easy interface configuration tool
- ✅ **Smaller footprint** - Lite version is very lightweight
- ✅ **Better documentation** - Extensive Raspberry Pi-specific docs

### When to Use Ubuntu:
- If you need specific Ubuntu packages
- If you're familiar with Ubuntu/Debian ecosystem
- If you need Ubuntu-specific features

## System Requirements

- **MicroSD Card**: 8GB minimum (16GB+ recommended)
- **Power Supply**: 5V, 2.5A recommended for Zero 2 W
- **Network**: Ethernet or WiFi (for updates)

## Post-Installation Checklist

After installing Raspberry Pi OS Lite:

- [ ] System updated: `sudo apt update && sudo apt upgrade -y`
- [ ] Interfaces enabled: `sudo raspi-config` (I2C, SPI, Camera)
- [ ] SSH enabled (if needed)
- [ ] User added to groups: `sudo usermod -a -G gpio,i2c,spi,video $USER`
- [ ] Project dependencies installed: `./setup.sh` or `./setup_conda.sh`
- [ ] Camera tested: `libcamera-hello --list-cameras`
- [ ] I2C tested: `sudo i2cdetect -y 1`
- [ ] GPIO tested: `python3 gpio_examples/basic_gpio.py blink`

## Quick Start Commands

```bash
# Enable all interfaces at once
sudo raspi-config
# Interface Options → Enable: I2C, SPI, Camera, Serial Port

# Or manually enable
sudo modprobe i2c-dev
sudo modprobe spi-dev
echo "i2c-dev" | sudo tee -a /etc/modules
echo "spi-dev" | sudo tee -a /etc/modules

# Add user to groups
sudo usermod -a -G gpio,i2c,spi,video,dialout $USER
# Log out and back in

# Test I2C
sudo i2cdetect -y 1

# Test camera
libcamera-hello --list-cameras
```

## Troubleshooting

### Camera not detected
```bash
# Check camera connection
ls -l /dev/video*

# Enable camera in raspi-config
sudo raspi-config
# Interface Options → Camera → Enable

# Reboot
sudo reboot
```

### GPIO not working
```bash
# Check user groups
groups  # Should show: gpio

# Test GPIO
python3 -c "import RPi.GPIO as GPIO; print('GPIO working')"
```

### I2C/SPI not working
```bash
# Check if modules are loaded
lsmod | grep i2c
lsmod | grep spi

# Enable in raspi-config
sudo raspi-config
```

## Next Steps

After installing Raspberry Pi OS Lite:

1. Follow the **QUICKSTART.md** guide
2. Run the setup script: `./setup.sh` or `./setup_conda.sh`
3. Test GPIO: `python3 gpio_examples/basic_gpio.py blink`
4. Test camera: `python3 camera_examples/capture_image.py single test.jpg`
5. Test I2C: `python3 gpio_examples/i2c_example.py scan`

## Resources

- [Raspberry Pi OS Downloads](https://www.raspberrypi.com/software/operating-systems/)
- [Raspberry Pi Imager](https://www.raspberrypi.com/software/)
- [Raspberry Pi Documentation](https://www.raspberrypi.com/documentation/)

