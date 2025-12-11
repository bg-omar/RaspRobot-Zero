# Running Cron Jobs with Conda Environment

This guide shows how to set up cron jobs that use the `rasprobot-zero` conda environment.

## Method 1: Using `conda run` (Recommended)

The easiest way is to use `conda run` which doesn't require activation:

```bash
# Edit crontab
crontab -e

# Example: Run a script every hour
0 * * * * /home/pi/miniforge3/bin/conda run -n rasprobot-zero python /path/to/your/script.py

# Example: Run a script every day at 2 AM
0 2 * * * /home/pi/miniforge3/bin/conda run -n rasprobot-zero python /path/to/your/script.py

# Example: Run GPIO example every 5 minutes
*/5 * * * * /home/pi/miniforge3/bin/conda run -n rasprobot-zero python /home/pi/RaspRobot-Zero/gpio_examples/basic_gpio.py blink
```

## Method 2: Using Shell Script with Activation

Create a wrapper script that activates conda and runs your command:

```bash
#!/bin/bash
# /home/pi/run_with_conda.sh

source /home/pi/miniforge3/etc/profile.d/conda.sh
conda activate rasprobot-zero
cd /home/pi/RaspRobot-Zero
python gpio_examples/basic_gpio.py blink
```

Make it executable:
```bash
chmod +x /home/pi/run_with_conda.sh
```

Then in crontab:
```bash
crontab -e

# Run every hour
0 * * * * /home/pi/run_with_conda.sh
```

## Method 3: Full Path Activation in Cron

```bash
crontab -e

# Set environment variables and activate
0 * * * * source /home/pi/miniforge3/etc/profile.d/conda.sh && conda activate rasprobot-zero && python /path/to/script.py
```

## Finding Your Conda Path

To find your conda installation path:

```bash
# Get conda base path
conda info --base

# Or check where conda is installed
which conda
```

Common paths:
- `/home/pi/miniforge3` (if installed with Miniforge)
- `/home/pi/anaconda3` (if installed with Anaconda)
- `/home/pi/miniconda3` (if installed with Miniconda)

## Example: Restart Script with Conda

If you want to restart a service/script that uses conda:

```bash
#!/bin/bash
# /home/pi/restart_rasprobot.sh

# Kill existing process (adjust process name as needed)
pkill -f "rasprobot_script.py"

# Wait a moment
sleep 2

# Start with conda
source /home/pi/miniforge3/etc/profile.d/conda.sh
conda activate rasprobot-zero
cd /home/pi/RaspRobot-Zero
nohup python your_script.py > /home/pi/rasprobot.log 2>&1 &
```

Then in crontab:
```bash
crontab -e

# Restart every day at 3 AM
0 3 * * * /home/pi/restart_rasprobot.sh
```

## Example: GPIO Script on Schedule

```bash
crontab -e

# Run GPIO example every 10 minutes
*/10 * * * * /home/pi/miniforge3/bin/conda run -n rasprobot-zero python /home/pi/RaspRobot-Zero/gpio_examples/basic_gpio.py blink

# Run I2C scan every hour
0 * * * * /home/pi/miniforge3/bin/conda run -n rasprobot-zero python /home/pi/RaspRobot-Zero/gpio_examples/i2c_example.py scan
```

## Example: Camera Timelapse

```bash
crontab -e

# Capture image every hour
0 * * * * /home/pi/miniforge3/bin/conda run -n rasprobot-zero python /home/pi/RaspRobot-Zero/camera_examples/capture_image.py single /home/pi/images/hourly_$(date +\%Y\%m\%d_\%H\%M\%S).jpg
```

## Important Notes

1. **Use absolute paths**: Cron doesn't use your shell environment, so always use full paths
2. **Redirect output**: Add logging to see errors:
   ```bash
   * * * * * /path/to/command >> /home/pi/cron.log 2>&1
   ```
3. **Environment variables**: Cron has minimal environment. Set PATH if needed:
   ```bash
   PATH=/usr/bin:/bin:/home/pi/miniforge3/bin
   ```
4. **Test first**: Test your command manually before adding to cron
5. **Check logs**: View cron logs with:
   ```bash
   grep CRON /var/log/syslog
   # Or on Ubuntu:
   journalctl -u cron
   ```

## Quick Reference: Crontab Format

```
* * * * * command
│ │ │ │ │
│ │ │ │ └─── Day of week (0-7, Sunday = 0 or 7)
│ │ │ └───── Month (1-12)
│ │ └─────── Day of month (1-31)
│ └───────── Hour (0-23)
└─────────── Minute (0-59)
```

Examples:
- `*/5 * * * *` - Every 5 minutes
- `0 * * * *` - Every hour
- `0 0 * * *` - Every day at midnight
- `0 9 * * 1` - Every Monday at 9 AM

## Troubleshooting

### Command not found
- Use full paths to all executables
- Check PATH in cron environment

### Conda not found
- Use full path: `/home/pi/miniforge3/bin/conda`
- Or use `conda run` method

### Permission denied
- Make scripts executable: `chmod +x script.sh`
- Check file permissions

### No output
- Add logging: `>> /path/to/log 2>&1`
- Check cron logs: `grep CRON /var/log/syslog`

