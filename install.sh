#!/bin/bash
# Installation script for Raspberry Pi Voice Assistant

echo "======================================"
echo "Voice Assistant Installation Script"
echo "======================================"
echo ""

# Update system
echo "[1/6] Updating system packages..."
sudo apt update

# Install system dependencies
echo "[2/6] Installing system dependencies..."
sudo apt install -y portaudio19-dev python3-pyaudio espeak espeak-data libespeak-dev \
    python3-pip python3-dev python3-venv python3-smbus i2c-tools git

# Enable I2C
echo "[3/6] Enabling I2C interface..."
sudo raspi-config nonint do_i2c 0

# Create virtual environment
echo "[4/6] Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment and install Python packages
echo "[5/6] Installing Python packages..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt --break-system-packages

# Install Ollama
echo "[6/6] Installing Ollama..."
if ! command -v ollama &> /dev/null; then
    curl -fsSL https://ollama.com/install.sh | sh
else
    echo "Ollama already installed"
fi

echo ""
echo "======================================"
echo "Installation complete!"
echo "======================================"
echo ""
echo "Next steps:"
echo "1. Download AI model: ollama pull llama3.2:1b"
echo "2. Wire up your LCD display (see documentation)"
echo "3. Connect USB microphone and speaker"
echo "4. Activate venv: source venv/bin/activate"
echo "5. Run tests in tests/ folder"
echo "6. Run main application: python3 main.py"
echo ""
