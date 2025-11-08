"""
Configuration file for Voice Assistant
Adjust these settings based on your hardware and preferences
"""

# LCD Configuration
LCD_I2C_ADDRESS = 0x27  # Change to 0x3f if your LCD uses that address
LCD_COLS = 16  # Number of columns on LCD
LCD_ROWS = 2  # Number of rows on LCD

# Audio Configuration
AUDIO_RATE = 16000  # Sample rate in Hz
AUDIO_CHANNELS = 1  # Mono audio
AUDIO_CHUNK = 1024  # Frames per buffer
RECORD_SECONDS = 5  # How long to record user input

# Ollama Configuration
OLLAMA_MODEL = "llama3.2:1b"  # AI model to use
# Alternative models:
# "llama3.2:3b" - Smarter but slower
# "phi3:mini" - Different model option

# Speech Recognition Configuration
WHISPER_MODEL = "base"  # Options: tiny, base, small, medium
WHISPER_DEVICE = "cpu"
WHISPER_COMPUTE_TYPE = "int8"

# Text-to-Speech Configuration
TTS_RATE = 150  # Speech speed (words per minute)
TTS_VOLUME = 0.9  # Volume level (0.0 to 1.0)

# System Prompts
SYSTEM_PROMPT = """You are a helpful voice assistant running on a Raspberry Pi. 
Include an emotion tag at the start of your response from these options: 
[HAPPY], [SAD], [EXCITED], [THINKING], [CONFUSED], [NEUTRAL], or [SPEAKING].
Keep responses concise (1-2 sentences maximum) since you're speaking them aloud.
Be friendly and helpful."""

# Debug Settings
DEBUG_MODE = True  # Set to False to reduce console output
SAVE_AUDIO_FILES = False  # Set to True to keep audio recordings
