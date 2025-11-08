#!/usr/bin/env python3
from RPLCD.i2c import CharLCD
import time

try:
    # Try address 0x27 first (most common)
    lcd = CharLCD('PCF8574', 0x27)
    print("LCD found at address 0x27")
except:
    try:
        # Try address 0x3f
        lcd = CharLCD('PCF8574', 0x3f)
        print("LCD found at address 0x3f")
    except:
        print("ERROR: LCD not found!")
        print("Run: i2cdetect -y 1")
        exit(1)

# Clear display
lcd.clear()

# Write text
lcd.write_string('Hello World!')

# Move to second line
lcd.cursor_pos = (1, 0)
lcd.write_string('LCD is working!')

print("Check your LCD - you should see text!")
print("Press Ctrl+C to exit")

try:
    # Keep running
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    lcd.clear()
    lcd.close()
    print("\nTest complete!")
