# Conda Environment Setup Guide

This guide explains how to set up and use the conda environment for RaspRobot-Zero.

## Why Use Conda?

- **Better dependency management**: Conda handles both Python packages and system libraries
- **Environment isolation**: Keeps project dependencies separate from system Python
- **Easier updates**: Update all packages with a single command
- **Reproducibility**: Share exact environment with `environment.yml`

## Installation

### Step 1: Install Miniconda/Miniconda

For Raspberry Pi (ARM64 architecture):

```bash
# Download Miniforge (conda-forge based, better for ARM)
cd /tmp
wget https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-aarch64.sh

# Make executable and install
chmod +x Miniforge3-Linux-aarch64.sh
./Miniforge3-Linux-aarch64.sh -b -p $HOME/miniforge3

# Initialize conda
$HOME/miniforge3/bin/conda init bash

# Reload shell configuration
source ~/.bashrc
```

### Step 2: Create Environment

```bash
# Navigate to project directory
cd ~/RaspRobot-Zero

# Create environment from environment.yml
conda env create -f environment.yml

# Activate environment
conda activate rasprobot-zero
```

### Step 3: Verify Installation

```bash
# Check environment is active (should show rasprobot-zero)
conda info --envs

# Verify Python version
python --version

# Check installed packages
conda list
```

## Using the Environment

### Activate Environment

```bash
# Activate (required each time you open a new terminal)
conda activate rasprobot-zero

# Or use conda run (one-time activation)
conda run -n rasprobot-zero python script.py
```

### Run Scripts

```bash
# Make sure environment is activated
conda activate rasprobot-zero

# Run any script
python gpio_examples/basic_gpio.py blink
python camera_examples/capture_image.py single test.jpg
```

### Update Environment

```bash
# Update all packages
conda env update -f environment.yml --prune

# Or update specific package
conda update -n rasprobot-zero package_name
```

### Export Environment

```bash
# Export current environment (if you made changes)
conda env export > environment.yml

# Export without build numbers (more portable)
conda env export --no-builds > environment.yml
```

## Managing the Environment

### List Packages

```bash
conda list                    # All packages
conda list -n rasprobot-zero  # Specific environment
```

### Install Additional Packages

```bash
# Activate environment first
conda activate rasprobot-zero

# Install from conda-forge
conda install -c conda-forge package_name

# Install from pip (if not in conda)
pip install package_name
```

### Remove Environment

```bash
# Deactivate first
conda deactivate

# Remove environment
conda env remove -n rasprobot-zero
```

## Troubleshooting

### Conda Command Not Found

```bash
# Add conda to PATH
export PATH="$HOME/miniforge3/bin:$PATH"

# Or reload shell
source ~/.bashrc
```

### Environment Not Activating

```bash
# Reinitialize conda
conda init bash
source ~/.bashrc

# Or manually activate
source $HOME/miniforge3/etc/profile.d/conda.sh
conda activate rasprobot-zero
```

### Package Installation Fails

Some packages may not be available in conda for ARM architecture. Install via pip:

```bash
conda activate rasprobot-zero
pip install package_name
```

### Permission Errors

```bash
# Make sure user is in required groups
groups  # Should show gpio, dialout

# If not, add user
sudo usermod -a -G gpio,dialout $USER
# Log out and back in
```

## Auto-Activation on Login

### Enable Auto-Activation

To automatically activate the `rasprobot-zero` environment when you log in:

```bash
# Add to ~/.bashrc (the setup script can do this automatically)
echo "" >> ~/.bashrc
echo "# Auto-activate rasprobot-zero conda environment" >> ~/.bashrc
echo "conda activate rasprobot-zero 2>/dev/null || true" >> ~/.bashrc

# Reload shell configuration
source ~/.bashrc
```

The `2>/dev/null || true` part prevents errors if conda isn't available or the environment doesn't exist yet.

### Disable Auto-Activation

If you want to disable auto-activation:

```bash
# Edit ~/.bashrc and remove or comment out the line
nano ~/.bashrc
# Remove or comment: conda activate rasprobot-zero

# Or use sed to remove it
sed -i '/conda activate rasprobot-zero/d' ~/.bashrc
```

### Check if Auto-Activation is Enabled

```bash
# Check if it's in .bashrc
grep "conda activate rasprobot-zero" ~/.bashrc

# Or check current environment
conda info --envs  # Active environment marked with *
```

## Integration with Scripts

### Use in Scripts

```bash
#!/bin/bash
# Option 1: If conda is initialized
source $HOME/miniforge3/etc/profile.d/conda.sh
conda activate rasprobot-zero
python your_script.py

# Option 2: Using conda run (no activation needed)
conda run -n rasprobot-zero python your_script.py
```

## Comparison: Conda vs pip

| Feature | Conda | pip |
|---------|-------|-----|
| Python packages | ✅ | ✅ |
| System libraries | ✅ | ❌ |
| Environment isolation | ✅ | ✅ (with venv) |
| ARM support | ✅ (conda-forge) | ✅ |
| Package availability | Good | Excellent |
| Setup complexity | Medium | Low |

## Next Steps

- Read `README.md` for project documentation
- Check `QUICKSTART.md` for quick setup
- Explore example scripts in `gpio_examples/` and `camera_examples/`

