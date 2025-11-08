# Quick Start Guide

## Setup Steps (30 minutes)

### 1. Hardware Setup (10 minutes)
- [ ] Wire LCD to Raspberry Pi (see README.md for pinout)
- [ ] Connect USB microphone
- [ ] Connect speaker (3.5mm or USB)
- [ ] Power on Raspberry Pi

### 2. Software Installation (15 minutes)
```bash
cd ~/voice_assistant
chmod +x install.sh
./install.sh
```

### 3. Download AI Model (5 minutes)
```bash
ollama pull llama3.2:1b
```

### 4. Test Components (5 minutes)
```bash
source venv/bin/activate
python3 tests/test_lcd.py          # Test LCD
python3 tests/test_microphone.py   # Test mic
```

### 5. Run the Assistant
```bash
source venv/bin/activate
python3 main.py
```

## First Time Use

1. Press Enter when prompted
2. Say: "Hello, what is your name?"
3. Wait for response
4. Try more questions!

## Common Issues

**LCD shows nothing**: Check wiring, run `i2cdetect -y 1`  
**No audio**: Check volume, select correct output device  
**Ollama error**: Run `ollama serve` in another terminal  
**Slow responses**: Normal on first run, gets faster

## Key Files

- `config.py` - Change settings here
- `main.py` - Main application
- `tests/` - Test individual components
- `README.md` - Full documentation

## Getting Help

1. Enable DEBUG_MODE in config.py
2. Check error messages carefully
3. Test components individually
4. Verify all connections

## Example Questions

- "What is 5 plus 7?"
- "Tell me about Mars"
- "Explain gravity in simple terms"
- "What's your favorite color?"

---

**Have fun building and experimenting!**
