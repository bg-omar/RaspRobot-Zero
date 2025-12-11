#!/bin/bash
# Example cron wrapper script for running commands with conda environment
# Usage: ./cron_example.sh "python gpio_examples/basic_gpio.py blink"

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Find conda (try common locations)
if [ -f "$HOME/miniforge3/etc/profile.d/conda.sh" ]; then
    CONDA_BASE="$HOME/miniforge3"
elif [ -f "$HOME/anaconda3/etc/profile.d/conda.sh" ]; then
    CONDA_BASE="$HOME/anaconda3"
elif [ -f "$HOME/miniconda3/etc/profile.d/conda.sh" ]; then
    CONDA_BASE="$HOME/miniconda3"
else
    # Try to find conda in PATH
    CONDA_BASE=$(conda info --base 2>/dev/null)
    if [ -z "$CONDA_BASE" ]; then
        echo "Error: Conda not found. Please set CONDA_BASE manually."
        exit 1
    fi
fi

# Source conda
source "$CONDA_BASE/etc/profile.d/conda.sh"

# Activate environment
conda activate rasprobot-zero

# Change to project directory
cd "$SCRIPT_DIR"

# Run the command passed as argument
if [ $# -eq 0 ]; then
    echo "Usage: $0 'command to run'"
    echo "Example: $0 'python gpio_examples/basic_gpio.py blink'"
    exit 1
fi

# Execute the command
eval "$@"

