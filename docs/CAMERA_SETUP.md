# Camera Setup Guide for Ubuntu

## Quick Fix for "ModuleNotFoundError: No module named 'libcamera'"

`libcamera` is a **system library**, not a Python package. You must install it via `apt`, not `pip`.

## Installation Steps

### Step 1: Install System Dependencies

```bash
# Update package list
sudo apt update

# Install libcamera packages
sudo apt install -y libcamera-dev python3-libcamera libcamera-apps
```

### Step 2: Install Python Library

**If using conda:**
```bash
conda activate rasprobot-zero
pip install picamera2
```

**If using pip:**
```bash
pip3 install --user picamera2
# Or: pip install picamera2
```

## Verify Installation

### Test Camera Detection

```bash
# List available cameras
libcamera-hello --list-cameras

# Take a test photo
libcamera-jpeg -o test.jpg

# Or use Python
python -c "from picamera2 import Picamera2; print('Camera library working')"
```

### Test with Python Script

```bash
# Make sure environment is activated (if using conda)
conda activate rasprobot-zero

# Test camera capture
python camera_examples/capture_image.py single test.jpg
```

## Troubleshooting

### "libcamera: No cameras available"

**Possible causes:**
1. Camera not physically connected
2. Camera not enabled in firmware
3. Wrong camera module (some modules need different drivers)

**Solutions:**
```bash
# Check if camera is detected
ls -l /dev/video*

# Check camera info
vcgencmd get_camera

# Enable camera in config (if needed)
sudo nano /boot/firmware/config.txt
# Add: start_x=1
# Then reboot: sudo reboot
```

### "Permission denied" errors

```bash
# Add user to video group
sudo usermod -a -G video $USER

# Log out and back in for changes to take effect
```

### Package not found errors

If `libcamera-dev` is not available:

```bash
# Check available packages
apt-cache search libcamera

# On some Ubuntu versions, try:
sudo apt install -y python3-libcamera libcamera-tools
```

### picamera2 import errors after installing libcamera

```bash
# Reinstall picamera2
pip uninstall picamera2
pip install picamera2

# Or with conda:
conda activate rasprobot-zero
pip install --force-reinstall picamera2
```

## Camera Module Compatibility

### Supported Modules
- Raspberry Pi Camera Module v1
- Raspberry Pi Camera Module v2
- Raspberry Pi Camera Module v3
- Raspberry Pi HQ Camera

### Not Supported
- USB webcams (use different libraries like `opencv-python`)
- Some third-party camera modules

## Alternative: Using OpenCV for USB Cameras

If you're using a USB camera instead of Raspberry Pi Camera Module:

```bash
# Install OpenCV
pip install opencv-python

# Use OpenCV instead of picamera2
python -c "import cv2; cap = cv2.VideoCapture(0); print('USB camera working')"
```

## Testing Camera Functions

### Capture Image
```bash
python camera_examples/capture_image.py single test.jpg
```

### Record Video
```bash
python camera_examples/capture_video.py record test_video.h264 10
```

### Check Camera Info
```bash
python camera_examples/capture_image.py info
```

## System Requirements

- Ubuntu 20.04+ or Raspberry Pi OS (Bullseye+)
- Raspberry Pi Camera Module connected
- Camera interface enabled in firmware
- User in `video` group (for permissions)

## Additional Resources

- [libcamera Documentation](https://www.raspberrypi.com/documentation/computers/camera_software.html)
- [picamera2 Documentation](https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf)

