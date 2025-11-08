"""
LCD Display Controller
Manages the 16x2 LCD display with custom emoji characters
"""
from RPLCD.i2c import CharLCD
import time
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import LCD_I2C_ADDRESS, LCD_COLS, LCD_ROWS, DEBUG_MODE

class LCDDisplay:
    """Controller for 16x2 I2C LCD display with custom emojis"""
    
    def __init__(self, i2c_address=LCD_I2C_ADDRESS):
        """Initialize LCD and load custom characters"""
        try:
            self.lcd = CharLCD('PCF8574', i2c_address, cols=LCD_COLS, rows=LCD_ROWS)
            self.emotions = {}
            self.current_emotion = None
            self._load_custom_characters()
            if DEBUG_MODE:
                print("[LCD] Display initialized successfully")
        except Exception as e:
            print(f"[LCD] ERROR: Could not initialize display: {e}")
            print("[LCD] Check I2C connection with: i2cdetect -y 1")
            raise
    
    def _load_custom_characters(self):
        """Load custom emoji characters into LCD memory (8 slots available)"""
        
        # Define 8 custom characters (5x8 pixels each)
        characters = {
            # Happy face - smiling
            'happy': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b10001,  # Smile
                0b01110,
                0b00000,
                0b00000
            ],
            
            # Sad face - frowning
            'sad': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b00000,
                0b01110,  # Frown
                0b10001,
                0b00000
            ],
            
            # Thinking - straight mouth with thought
            'thinking': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b01110,  # Mouth
                0b01110,
                0b00000,
                0b00000
            ],
            
            # Listening - open mouth
            'listening': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b01110,  # Open mouth
                0b10001,
                0b00000,
                0b00000
            ],
            
            # Speaking - round mouth
            'speaking': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b01110,  # Round mouth
                0b01110,
                0b00000,
                0b00000
            ],
            
            # Excited - big smile
            'excited': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b10101,  # Big smile
                0b01110,
                0b00000,
                0b00000
            ],
            
            # Neutral - straight line mouth
            'neutral': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b11111,  # Straight line
                0b00000,
                0b00000,
                0b00000
            ],
            
            # Confused - wavy mouth
            'confused': [
                0b00000,
                0b01010,  # Eyes
                0b01010,
                0b00000,
                0b10101,  # Wavy mouth
                0b01010,
                0b00000,
                0b00000
            ]
        }
        
        # Load each character into LCD memory
        for idx, (name, char_map) in enumerate(characters.items()):
            if idx < 8:  # LCD supports maximum 8 custom characters
                self.lcd.create_char(idx, char_map)
                self.emotions[name] = idx
                if DEBUG_MODE:
                    print(f"[LCD] Loaded '{name}' emoji at position {idx}")
    
    def show_emotion(self, emotion, message=""):
        """
        Display emotion emoji with optional message
        
        Args:
            emotion (str): Name of emotion ('happy', 'sad', etc.)
            message (str): Optional text to display (max 30 chars)
        """
        self.lcd.clear()
        
        if emotion in self.emotions:
            # Display emoji on the left side of first line
            self.lcd.cursor_pos = (0, 0)
            self.lcd.write_string(chr(self.emotions[emotion]))
            
            if message:
                # First line: emoji + up to 14 chars
                self.lcd.cursor_pos = (0, 2)
                line1_text = message[:14]
                self.lcd.write_string(line1_text)
                
                # Second line: remaining text (up to 16 chars)
                if len(message) > 14:
                    self.lcd.cursor_pos = (1, 0)
                    line2_text = message[14:30]
                    self.lcd.write_string(line2_text)
            
            self.current_emotion = emotion
            
            if DEBUG_MODE:
                print(f"[LCD] Displaying: {emotion} - '{message[:30]}'")
        else:
            print(f"[LCD] WARNING: Unknown emotion '{emotion}'")
    
    def show_message(self, line1, line2=""):
        """
        Display text without emoji
        
        Args:
            line1 (str): Text for first line (max 16 chars)
            line2 (str): Text for second line (max 16 chars)
        """
        self.lcd.clear()
        
        self.lcd.cursor_pos = (0, 0)
        self.lcd.write_string(line1[:16])
        
        if line2:
            self.lcd.cursor_pos = (1, 0)
            self.lcd.write_string(line2[:16])
        
        if DEBUG_MODE:
            print(f"[LCD] Message: '{line1}' / '{line2}'")
    
    def animate_thinking(self, duration=2):
        """
        Animate thinking state with dot animation
        
        Args:
            duration (int): How long to animate in seconds
        """
        dots = [" ", ". ", ".. ", "..."]
        iterations = int(duration * 2)  # Update twice per second
        
        for i in range(iterations):
            dot_pattern = dots[i % len(dots)]
            self.show_emotion('thinking', f'Thinking{dot_pattern}')
            time.sleep(0.5)
    
    def animate_listening(self, duration=5):
        """
        Animate listening state with pulsing effect
        
        Args:
            duration (int): How long to animate in seconds
        """
        messages = ["Listening...", "Listening. ", "Listening  "]
        iterations = int(duration * 2)
        
        for i in range(iterations):
            msg = messages[i % len(messages)]
            self.show_emotion('listening', msg)
            time.sleep(0.5)
    
    def clear(self):
        """Clear the display"""
        self.lcd.clear()
        if DEBUG_MODE:
            print("[LCD] Display cleared")
    
    def cleanup(self):
        """Clean up LCD resources"""
        try:
            self.lcd.clear()
            self.lcd.close()
            if DEBUG_MODE:
                print("[LCD] Display closed cleanly")
        except:
            pass


# Test code - runs if this file is executed directly
if __name__ == "__main__":
    print("Testing LCD Display...")
    
    try:
        display = LCDDisplay()
        
        # Test all emotions
        emotions = ['happy', 'sad', 'thinking', 'listening', 
                    'speaking', 'excited', 'neutral', 'confused']
        
        for emotion in emotions:
            print(f"\nShowing: {emotion}")
            display.show_emotion(emotion, f"I am {emotion}!")
            time.sleep(2)
        
        # Test animation
        print("\nTesting thinking animation...")
        display.animate_thinking(3)
        
        print("\nTest complete!")
        display.cleanup()
    
    except KeyboardInterrupt:
        print("\n\nTest interrupted")
        display.cleanup()
    except Exception as e:
        print(f"\nError during test: {e}")
