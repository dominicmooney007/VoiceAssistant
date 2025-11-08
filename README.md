# Raspberry Pi AI Voice Assistant with LCD Display

A complete AI-powered voice assistant that runs entirely on a Raspberry Pi 5. The assistant listens to your voice, processes questions using a local AI model, and displays emotional responses on an LCD screen while speaking answers back to you.

## Features

- **Voice Recognition**: Records and transcribes speech using Faster-Whisper
- **Local AI Processing**: Uses Ollama to run LLM models locally (no internet required for responses)
- **Emotion Display**: Shows 8 different emoji faces on 16x2 LCD display
- **Text-to-Speech**: Speaks responses using pyttsx3/eSpeak
- **Hardware Integration**: I2C LCD control, USB audio devices

## Hardware Requirements

- Raspberry Pi 5 (4GB or 8GB RAM recommended)
- 16x2 LCD Display with I2C backpack (PCF8574)
- USB Microphone (or USB webcam with mic)
- Speaker (3.5mm or USB)
- MicroSD Card (32GB minimum, 64GB recommended)
- Jumper wires (4 female-to-female)
- Power supply (27W USB-C for Pi 5)

## LCD Wiring

Connect LCD to Raspberry Pi GPIO pins:

| LCD Pin | Wire Color | Pi Pin | Pi Function |
|---------|------------|--------|-------------|
| VCC     | Red        | Pin 2  | 5V Power    |
| GND     | Black      | Pin 6  | Ground      |
| SDA     | Blue       | Pin 3  | GPIO 2 (SDA)|
| SCL     | Yellow     | Pin 5  | GPIO 3 (SCL)|

**Important**: Power off Pi before making connections!

## Software Installation

### Quick Install

```bash
# Clone or extract the project
cd ~/voice_assistant

# Run installation script
chmod +x install.sh
./install.sh

# Download AI model (this takes 10-20 minutes)
ollama pull llama3.2:1b
```

### Manual Installation

```bash
# Update system
sudo apt update
sudo apt upgrade -y

# Install system dependencies
sudo apt install -y portaudio19-dev python3-pyaudio espeak espeak-data \
    libespeak-dev python3-pip python3-dev python3-venv python3-smbus \
    i2c-tools git

# Enable I2C
sudo raspi-config nonint do_i2c 0
sudo reboot

# Create virtual environment
cd ~/voice_assistant
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip install --upgrade pip
pip install -r requirements.txt --break-system-packages

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Download AI model
ollama pull llama3.2:1b
```

## Testing Components

Before running the main application, test each component:

### Test LCD Display
```bash
source venv/bin/activate
python3 tests/test_lcd.py
```

### Test Microphone
```bash
python3 tests/test_microphone.py
```

### Test Individual Modules
```bash
python3 display/lcd_controller.py
python3 display/emoji_mapper.py
python3 audio/audio_handler.py
```

## Running the Voice Assistant

```bash
# Make sure you're in the project directory
cd ~/voice_assistant

# Activate virtual environment
source venv/bin/activate

# Make main script executable
chmod +x main.py

# Run the assistant
python3 main.py
```

## How to Use

1. Wait for the "Press Enter" prompt
2. Press the Enter key
3. Speak your question clearly (you have 5 seconds)
4. Watch the LCD for emotion display
5. Listen to the response
6. Repeat!

### Example Questions

- "What is the capital of France?"
- "Tell me a joke"
- "Explain how photosynthesis works"
- "What's the weather like?" (if you add weather API)

## Project Structure

```
voice_assistant/
├── config.py                 # Configuration settings
├── main.py                   # Main application
├── requirements.txt          # Python dependencies
├── install.sh               # Installation script
├── display/
│   ├── __init__.py
│   ├── lcd_controller.py    # LCD display control
│   └── emoji_mapper.py      # Emotion detection
├── audio/
│   ├── __init__.py
│   ├── audio_handler.py     # Audio recording
│   └── stt.py              # Speech-to-text
├── llm/
│   ├── __init__.py
│   └── ollama_client.py    # LLM interface
└── tests/
    ├── test_lcd.py
    └── test_microphone.py
```

## Configuration

Edit `config.py` to customize:

- **LCD_I2C_ADDRESS**: Change to `0x3f` if your LCD uses that address
- **OLLAMA_MODEL**: Switch between models (`llama3.2:1b`, `llama3.2:3b`, `phi3:mini`)
- **WHISPER_MODEL**: Change STT model size (`tiny`, `base`, `small`)
- **RECORD_SECONDS**: Adjust recording duration
- **TTS_RATE**: Adjust speech speed
- **SYSTEM_PROMPT**: Customize the AI's personality

## Troubleshooting

### LCD Not Working
```bash
# Check I2C connection
i2cdetect -y 1

# Should show 27 or 3f
# If nothing appears, check wiring
```

### No Audio Recording
```bash
# List audio devices
arecord -l

# Test microphone
arecord -d 3 test.wav
aplay test.wav
```

### Ollama Connection Failed
```bash
# Check if Ollama is running
ollama list

# Start Ollama service
ollama serve

# Pull model if missing
ollama pull llama3.2:1b
```

### Slow Response
- Switch to smaller model in `config.py`: `OLLAMA_MODEL = "llama3.2:1b"`
- Use faster Whisper: `WHISPER_MODEL = "tiny"`
- Reduce recording time: `RECORD_SECONDS = 3`

## Customization Ideas

### Beginner
- Add more custom emoji characters
- Change the AI's personality in SYSTEM_PROMPT
- Add conversation memory (set `use_history=True`)
- Create different voice personalities

### Intermediate
- Add wake word detection
- Multi-language support
- LCD animations (blinking, talking mouth)
- Control IoT devices (LEDs, servos)

### Advanced
- Add Pi Camera for vision capabilities
- Build web interface with Flask
- Real-time transcription display
- Gesture control with sensors

## Learning Objectives

This project teaches:
- Hardware communication (I2C protocol)
- Audio processing (recording, STT, TTS)
- AI/ML integration (local LLM usage)
- Display control (custom LCD characters)
- System integration (Python modules)
- Embedded systems programming

## Credits

Created as an educational project for STEAM education at Shanghai American School.

**Instructor**: Dom Mooney  
**Course**: Computer Science / Physical Computing

## License

This project is provided as educational material for students learning about AI, embedded systems, and hardware integration.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the test files in `tests/`
3. Verify all hardware connections
4. Enable DEBUG_MODE in config.py for detailed logs

## Contributing

Students are encouraged to:
- Add new features and document them
- Share improvements and extensions
- Create tutorials or videos
- Help classmates with setup

---

**Version**: 1.0  
**Last Updated**: 2025  
**Compatible with**: Raspberry Pi 5, Raspberry Pi OS (64-bit)
