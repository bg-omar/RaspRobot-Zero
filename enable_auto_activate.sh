#!/bin/bash
# Script to enable/disable auto-activation of rasprobot-zero conda environment

ENV_NAME="rasprobot-zero"
BASHRC_FILE="$HOME/.bashrc"

function enable_auto_activate() {
    # Check if already enabled
    if grep -q "conda activate $ENV_NAME" "$BASHRC_FILE"; then
        echo "Auto-activation is already enabled in ~/.bashrc"
        return 0
    fi
    
    # Add auto-activation
    echo "" >> "$BASHRC_FILE"
    echo "# Auto-activate $ENV_NAME conda environment" >> "$BASHRC_FILE"
    echo "conda activate $ENV_NAME 2>/dev/null || true" >> "$BASHRC_FILE"
    
    echo "✓ Auto-activation enabled"
    echo "  The environment will activate automatically on next login"
    echo "  To apply now, run: source ~/.bashrc"
}

function disable_auto_activate() {
    # Check if it exists
    if ! grep -q "conda activate $ENV_NAME" "$BASHRC_FILE"; then
        echo "Auto-activation is not enabled"
        return 0
    fi
    
    # Remove the lines
    sed -i '/# Auto-activate '"$ENV_NAME"' conda environment/d' "$BASHRC_FILE"
    sed -i '/conda activate '"$ENV_NAME"'/d' "$BASHRC_FILE"
    
    echo "✓ Auto-activation disabled"
    echo "  Removed from ~/.bashrc"
}

function check_status() {
    if grep -q "conda activate $ENV_NAME" "$BASHRC_FILE"; then
        echo "Status: Auto-activation is ENABLED"
        echo "  The environment will activate on login"
    else
        echo "Status: Auto-activation is DISABLED"
        echo "  Run this script with 'enable' to enable it"
    fi
}

# Main script
case "${1:-status}" in
    enable)
        enable_auto_activate
        ;;
    disable)
        disable_auto_activate
        ;;
    status|check)
        check_status
        ;;
    *)
        echo "Usage: $0 {enable|disable|status}"
        echo ""
        echo "  enable   - Enable auto-activation on login"
        echo "  disable  - Disable auto-activation"
        echo "  status   - Check current status (default)"
        exit 1
        ;;
esac

