# Voice Assistant Project - Files Overview

## Core Application Files

### 1. config.py
- Contains all configuration settings
- Adjust LCD address, audio settings, AI model, TTS speed
- Enable/disable debug mode and audio file saving

### 2. main.py
- Main application entry point
- Coordinates all components
- Handles the conversation loop
- Run with: `python3 main.py`

## Module Files

### Display Module (display/)
- **lcd_controller.py**: Controls 16x2 LCD display with I2C
  - Manages 8 custom emoji characters
  - Provides emotion display and animation functions
  - Can be tested standalone

- **emoji_mapper.py**: Emotion detection from text
  - Detects emotion tags like [HAPPY], [SAD]
  - Keyword-based emotion analysis
  - Maps system states to emotions

### Audio Module (audio/)
- **audio_handler.py**: Audio recording management
  - Records from USB microphone
  - Saves WAV files
  - Lists available audio devices

- **stt.py**: Speech-to-Text using Faster-Whisper
  - Transcribes audio to text
  - Supports multiple languages
  - Uses local Whisper model

### LLM Module (llm/)
- **ollama_client.py**: Interface to Ollama AI
  - Sends queries to local LLM
  - Manages conversation history
  - Handles system prompts

## Test Files (tests/)

### test_lcd.py
Tests LCD display connection and text output
```bash
python3 tests/test_lcd.py
```

### test_microphone.py
Records 3 seconds and plays back audio
```bash
python3 tests/test_microphone.py
```

## Setup Files

### requirements.txt
Python package dependencies
- RPLCD for LCD control
- pyaudio for audio recording
- faster-whisper for STT
- ollama for AI
- pyttsx3 for TTS

### install.sh
Automated installation script
- Updates system packages
- Installs dependencies
- Enables I2C interface
- Creates virtual environment
- Installs Ollama

## Documentation Files

### README.md
Complete project documentation including:
- Hardware requirements and wiring
- Installation instructions
- Usage guide
- Troubleshooting
- Customization ideas

### QUICKSTART.md
Quick 30-minute setup guide with:
- Step-by-step checklist
- Common issues and solutions
- Example questions to try

## How Files Work Together

```
User presses Enter
    ↓
main.py: listen() is called
    ↓
audio_handler.py: Records 5 seconds of audio
    ↓
stt.py: Transcribes audio to text
    ↓
main.py: process_query() is called
    ↓
ollama_client.py: Sends query to AI model
    ↓
emoji_mapper.py: Detects emotion from response
    ↓
lcd_controller.py: Displays emoji and text
    ↓
main.py: speak() converts text to speech
    ↓
Loop repeats
```

## File Locations on Raspberry Pi

After installation:
```
~/voice_assistant/
├── venv/                    # Virtual environment (created by install.sh)
├── config.py
├── main.py
├── requirements.txt
├── install.sh
├── README.md
├── QUICKSTART.md
├── display/
│   ├── __init__.py
│   ├── lcd_controller.py
│   └── emoji_mapper.py
├── audio/
│   ├── __init__.py
│   ├── audio_handler.py
│   └── stt.py
├── llm/
│   ├── __init__.py
│   └── ollama_client.py
└── tests/
    ├── test_lcd.py
    └── test_microphone.py
```

## Typical Workflow

1. **Initial Setup** (one time)
   - Run install.sh
   - Download Ollama model
   - Wire hardware

2. **Each Session**
   - `cd ~/voice_assistant`
   - `source venv/bin/activate`
   - `python3 main.py`

3. **Testing/Debugging**
   - Run individual test files
   - Check specific modules
   - Adjust config.py settings

## Customizing the Project

### To change AI behavior:
Edit `config.py` → SYSTEM_PROMPT

### To add more emotions:
Edit `display/lcd_controller.py` → _load_custom_characters()

### To adjust audio quality:
Edit `config.py` → AUDIO_RATE, RECORD_SECONDS

### To use different AI model:
Edit `config.py` → OLLAMA_MODEL
Then run: `ollama pull <new-model>`

## Important Notes

- Always activate virtual environment before running
- Keep DEBUG_MODE = True while learning/testing
- Each module can be tested independently
- Make sure Ollama is running before starting main.py
- Check I2C connection if LCD doesn't work: `i2cdetect -y 1`

## Getting Started Checklist

- [ ] Extract all files to ~/voice_assistant
- [ ] Run install.sh
- [ ] Wire LCD display
- [ ] Connect microphone and speaker
- [ ] Download Ollama model
- [ ] Test LCD with test_lcd.py
- [ ] Test microphone with test_microphone.py
- [ ] Run main.py
- [ ] Ask your first question!

## File Modification Tips

### Safe to modify:
- config.py (all settings)
- SYSTEM_PROMPT (change AI personality)
- Emotion keywords in emoji_mapper.py
- Custom characters in lcd_controller.py

### Modify with caution:
- Module __init__.py files
- Audio/display timing values
- I2C addresses

### Don't modify unless you know what you're doing:
- Core communication protocols
- Audio format specifications
- I2C initialization code

---

**All files are ready to use!**
Copy the entire voice_assistant folder to your Raspberry Pi and follow the setup instructions.
