# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A complete AI-powered voice assistant running on Raspberry Pi 5 with hardware integration. Combines voice recognition, local LLM processing, LCD display feedback, and text-to-speech in a modular Python application designed for educational purposes.

**Key Technologies:**
- Faster-Whisper for local speech-to-text
- Ollama for local LLM inference (llama3.2:1b default)
- RPLCD for I2C LCD display control
- pyttsx3 for text-to-speech
- PyAudio for audio recording

## Development Environment Setup

### Initial Setup
```bash
# Run automated installation
chmod +x install.sh
./install.sh

# Download AI model (required, 10-20 minutes)
ollama pull llama3.2:1b
```

### For Each Development Session
```bash
# Activate virtual environment (required)
source venv/bin/activate

# Ensure Ollama service is running
ollama serve  # Run in separate terminal if not auto-started
```

## Common Commands

### Running the Application
```bash
# Main application
python3 main.py

# Test individual components
python3 test_lcd.py
python3 test_microphone.py

# Test modules standalone (all have __main__ sections)
python3 lcd_controller.py
python3 audio_handler.py
python3 stt.py
python3 ollama_client.py
python3 emoji_mapper.py
```

### Hardware Verification
```bash
# Check I2C LCD connection (should show 0x27 or 0x3f)
i2cdetect -y 1

# List audio devices
arecord -l
aplay -l

# Check Ollama status
ollama list
```

### Debugging
```bash
# Enable debug logging
# Edit config.py: DEBUG_MODE = True

# Save audio recordings for analysis
# Edit config.py: SAVE_AUDIO_FILES = True

# Test audio pipeline
arecord -d 3 test.wav
aplay test.wav
```

## Code Architecture

### Application Flow
```
main.py: VoiceAssistant.run()
    ↓
Wait for Enter key
    ↓
listen() → audio_handler.record_audio() → stt.transcribe()
    ↓
process_query() → ollama_client.get_response() → emoji_mapper.detect_emotion()
    ↓
lcd_controller.show_emotion() + speak() via pyttsx3
    ↓
Loop back
```

### Module Architecture

**Flattened Structure**: Note that this project uses a flat file structure, not a nested module hierarchy. All Python modules are in the root directory.

**1. Configuration (`config.py`)**
- Single source of truth for all settings
- Hardware parameters (LCD I2C address, audio settings)
- AI model selection (Ollama model, Whisper model size)
- System behavior (recording duration, TTS speed, debug flags)
- Personality customization via SYSTEM_PROMPT

**2. Main Application (`main.py`)**
- `VoiceAssistant` class orchestrates all components
- Initialization with detailed error messages for troubleshooting
- Event loop: listen → process → display → speak
- Clean shutdown with resource cleanup
- Each component initialized with progress indicators

**3. LCD Display (`lcd_controller.py`)**
- `LCDDisplay` class controls 16x2 I2C LCD (PCF8574 backpack)
- Loads 8 custom 5x8 pixel emoji characters into LCD CGRAM
- Emotions: happy, sad, thinking, listening, speaking, excited, neutral, confused
- Methods: `show_emotion()`, `show_message()`, `animate_thinking()`, `animate_listening()`
- Auto-detects I2C address (tries 0x27 then 0x3f)

**4. Emotion Detection (`emoji_mapper.py`)**
- `EmotionDetector` class with two-stage detection:
  1. Primary: Parses `[EMOTION_TAG]` from LLM responses
  2. Fallback: Keyword-based scoring from text content
- Maps 8 emotions to corresponding LCD characters
- Supports system state emotions (listening, speaking, thinking)

**5. Audio Recording (`audio_handler.py`)**
- `AudioHandler` class wraps PyAudio
- Records 16kHz mono audio (configurable duration in config.py)
- Saves to WAV format
- Device enumeration for troubleshooting
- Clean resource management (closes streams)

**6. Speech Recognition (`stt.py`)**
- `SpeechToText` class using Faster-Whisper
- Local inference (no internet required)
- Model sizes: tiny, base, small, medium (base is default)
- CPU-optimized with int8 quantization for Raspberry Pi
- Multi-language support with auto-detection

**7. LLM Interface (`ollama_client.py`)**
- `OllamaClient` class wraps Ollama API
- Manages conversation history (last 10 messages, configurable)
- System prompt injection for personality and emotion tagging
- Models: llama3.2:1b (default, fastest), llama3.2:3b, phi3:mini
- Requires Ollama service running separately

### Key Design Patterns

**1. Configuration-First Design**
- All tunable parameters in `config.py`
- No hardcoded values in module code
- Easy hardware/model swapping without code changes

**2. Modular Testing**
- Every module has `if __name__ == "__main__"` test section
- Standalone execution for debugging
- Separate test files: `test_lcd.py`, `test_microphone.py`

**3. Error Handling Philosophy**
- Informative error messages guide troubleshooting
- Initialization failures provide specific hardware check instructions
- Graceful degradation (e.g., returns empty string on STT failure)

**4. Resource Management**
- Try/finally blocks for cleanup
- Explicit cleanup methods on classes
- Audio file deletion unless SAVE_AUDIO_FILES enabled

**5. Callback-Based Event Loop**
- Blocking wait for user input (Enter key)
- Sequential processing pipeline
- Visual/audio feedback at each stage

## Important Development Patterns

### Emotion System Integration
When the LLM generates responses, it should include emotion tags. The system prompt in `config.py` instructs the LLM:
```python
SYSTEM_PROMPT = """Include an emotion tag at the start of your response from these options:
[HAPPY], [SAD], [EXCITED], [THINKING], [CONFUSED], [NEUTRAL], or [SPEAKING]."""
```

The `emoji_mapper.py` parses these tags and strips them before display/speech.

### LCD Custom Characters
The LCD can only display 8 custom characters (CGRAM limitation). Each emotion is defined as a 5x8 pixel bitmap in `lcd_controller.py`. To add new emotions, you must replace an existing one.

### Audio Pipeline Constraints
- **Sample Rate**: 16000 Hz (Whisper's expected rate)
- **Channels**: Mono (reduces processing load)
- **Duration**: 5 seconds default (adjustable in config.py)
- **Format**: 16-bit PCM WAV

### I2C Communication
- LCD address typically 0x27 or 0x3f (depends on backpack)
- I2C must be enabled in raspi-config
- Check connection with `i2cdetect -y 1` before troubleshooting code

## Hardware Requirements

**Required Hardware:**
- Raspberry Pi 5 (4GB+ RAM recommended for LLM)
- 16x2 LCD with I2C PCF8574 backpack
- USB microphone
- Speaker (3.5mm or USB)
- Power supply (27W USB-C for Pi 5)

**LCD Wiring (I2C):**
- VCC → Pin 2 (5V)
- GND → Pin 6 (Ground)
- SDA → Pin 3 (GPIO 2)
- SCL → Pin 5 (GPIO 3)

**Software Prerequisites:**
- Raspberry Pi OS (64-bit)
- I2C interface enabled
- Ollama service installed and running
- System packages: portaudio19-dev, espeak, i2c-tools

## Configuration Reference

All settings in `config.py`:

```python
# Hardware
LCD_I2C_ADDRESS = 0x27      # Try 0x3f if LCD not detected
LCD_COLS = 16               # 16x2 display
LCD_ROWS = 2

# Audio
AUDIO_RATE = 16000          # Whisper expects 16kHz
RECORD_SECONDS = 5          # Recording duration

# AI Models
OLLAMA_MODEL = "llama3.2:1b"   # Fast, good for Pi 5
WHISPER_MODEL = "base"          # Balance accuracy/speed

# TTS
TTS_RATE = 150              # Words per minute
TTS_VOLUME = 0.9            # 0.0-1.0

# Debug
DEBUG_MODE = True           # Console logging
SAVE_AUDIO_FILES = False    # Keep recordings
```

## Troubleshooting Commands

```bash
# LCD not displaying
i2cdetect -y 1  # Should show 27 or 3f
# If nothing: check wiring, verify I2C enabled in raspi-config

# No audio recording
arecord -l  # List capture devices
arecord -d 3 test.wav && aplay test.wav  # Test recording

# Ollama connection failed
ollama list  # Check if Ollama installed
ollama serve  # Start service manually
ollama pull llama3.2:1b  # Download model if missing

# Python import errors
source venv/bin/activate  # Ensure venv activated
pip install -r requirements.txt --break-system-packages

# Slow performance
# Switch to faster models in config.py:
# OLLAMA_MODEL = "llama3.2:1b" (vs 3b)
# WHISPER_MODEL = "tiny" (vs base/small)
```

## File Organization Note

**Important**: This project uses a **flat directory structure** despite the documentation suggesting nested modules. All Python files are in the root directory:

```
VoiceAssistant/
├── main.py
├── config.py
├── lcd_controller.py
├── emoji_mapper.py
├── audio_handler.py
├── stt.py
├── ollama_client.py
├── test_lcd.py
├── test_microphone.py
└── requirements.txt
```

The documentation references `display/`, `audio/`, `llm/`, `tests/` directories, but these do not exist in the actual project. When editing or referencing files, use the root directory paths.

## Educational Context

This is a teaching project for Shanghai American School's Computer Science/Physical Computing course. Code emphasizes:
- Clear docstrings and inline comments
- Educational comments explaining hardware protocols
- Modular design for independent learning
- Extensive error messages for student troubleshooting

When modifying code, maintain this educational clarity and avoid overly complex abstractions.
