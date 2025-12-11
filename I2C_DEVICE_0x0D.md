# I2C Device at Address 0x0D

## What You're Seeing

You detected an I2C device at address **0x0D** (decimal 13). This is a valid I2C device!

## Common Devices at 0x0D

The most common device at address 0x0D is:

### ADXL345 Accelerometer
- **Address**: 0x0D (when SDO/ALT ADDRESS pin is HIGH)
- **Alternative address**: 0x53 (when SDO/ALT ADDRESS pin is LOW)
- **Purpose**: 3-axis accelerometer
- **Common use**: Motion detection, tilt sensing, vibration monitoring

## Identifying Your Device

### Method 1: Use the Device Identifier Script

```bash
# Make sure you're in the right environment
conda activate rasprobot-zero  # or use pip if not using conda

# Run the identifier
python utils/i2c_device_identifier.py scan 1

# Or read device registers to identify it
python utils/i2c_device_identifier.py read 1 0x0d
```

### Method 2: Read Device ID Register

For ADXL345, you can read the DEVID register:

```bash
python gpio_examples/i2c_example.py read 0x0d 0x00
```

- If it returns `0xE5` (229), it's confirmed as **ADXL345**
- If it returns a different value, it might be another device

### Method 3: Check Your Hardware

Look at your connected module:
- Does it say "ADXL345" or "Accelerometer"?
- What module/sensor did you connect?
- Check the module's documentation for I2C address

## Testing the Device

### Read from ADXL345 (if confirmed)

```python
from smbus2 import SMBus

bus = SMBus(1)
address = 0x0D

# Read DEVID register (should be 0xE5 for ADXL345)
devid = bus.read_byte_data(address, 0x00)
print(f"Device ID: 0x{devid:02X}")

# Read X-axis data (registers 0x32-0x33)
x_low = bus.read_byte_data(address, 0x32)
x_high = bus.read_byte_data(address, 0x33)
x_value = (x_high << 8) | x_low
# Convert to signed 16-bit
if x_value > 32767:
    x_value -= 65536

print(f"X-axis: {x_value}")

bus.close()
```

## Why Same Result on Different Buses?

If you're seeing the same device on different I2C buses, it could mean:

1. **Only one I2C bus is active**: Raspberry Pi typically has I2C bus 1 active by default
2. **Same device connected**: The device is physically connected to that bus
3. **Bus numbering**: On Raspberry Pi:
   - **I2C bus 0**: Usually not available
   - **I2C bus 1**: Primary I2C bus (GPIO 2/3, pins 3/5)
   - **I2C bus 2+**: May not exist or need to be enabled

## Checking I2C Bus Status

```bash
# List available I2C buses
ls -l /dev/i2c*

# Check which buses are available
# Usually you'll see /dev/i2c-1 on Raspberry Pi

# Scan bus 0 (if it exists)
sudo i2cdetect -y 0

# Scan bus 1 (primary bus)
sudo i2cdetect -y 1

# Scan bus 2 (if it exists)
sudo i2cdetect -y 2
```

## Next Steps

1. **Identify the device**: Use the identifier script or read device registers
2. **Check documentation**: Look up your module's datasheet
3. **Test communication**: Try reading/writing to the device
4. **Use in your project**: Once identified, you can use it in your code

## Common I2C Addresses Reference

| Address | Common Devices |
|---------|----------------|
| 0x0D | ADXL345 Accelerometer (SDO HIGH) |
| 0x18 | LIS3DH Accelerometer |
| 0x27 | PCF8574 GPIO Expander / LCD |
| 0x3C | SSD1306 OLED Display |
| 0x48 | ADS1115 ADC / TMP102 Temp |
| 0x68 | DS1307 RTC / MPU6050 IMU |
| 0x76 | BMP280 / BME280 Sensor |
| 0x77 | BMP280 / BME280 (Alt) |

## Troubleshooting

### Device not responding
- Check connections (SDA, SCL, GND, VCC)
- Verify I2C is enabled: `lsmod | grep i2c`
- Check pull-up resistors (usually 4.7kΩ on SDA/SCL)

### Wrong address
- Some devices have configurable addresses via jumpers/pins
- Check module documentation for address configuration

### Multiple devices
- Each device needs a unique address
- Use I2C multiplexers if you need multiple devices with same address

