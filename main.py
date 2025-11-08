#!/usr/bin/env python3
"""
Voice Assistant Main Application
Raspberry Pi 5 AI Voice Assistant with LCD Display

Author: Student Project
Date: 2025
"""

import sys
import os
import time
import pyttsx3

# Import our custom modules
from display.lcd_controller import LCDDisplay
from display.emoji_mapper import EmotionDetector
from audio.audio_handler import AudioHandler
from audio.stt import SpeechToText
from llm.ollama_client import OllamaClient
from config import DEBUG_MODE, SAVE_AUDIO_FILES, TTS_RATE, TTS_VOLUME

class VoiceAssistant:
    """Main Voice Assistant Application"""
    
    def __init__(self):
        """Initialize all components"""
        print("\n" + "="*60)
        print("         RASPBERRY PI VOICE ASSISTANT")
        print("="*60 + "\n")
        
        print("Initializing components...")
        
        try:
            # Initialize display
            print("  [1/5] LCD Display...", end="")
            self.display = LCDDisplay()
            print(" ✓")
            
            # Initialize emotion detector
            print("  [2/5] Emotion Detector...", end="")
            self.emotion_detector = EmotionDetector()
            print(" ✓")
            
            # Initialize audio handler
            print("  [3/5] Audio Handler...", end="")
            self.audio_handler = AudioHandler()
            print(" ✓")
            
            # Initialize speech-to-text
            print("  [4/5] Speech Recognition...", end="")
            self.stt = SpeechToText()
            print(" ✓")
            
            # Initialize LLM client
            print("  [5/5] AI Language Model...", end="")
            self.llm_client = OllamaClient()
            print(" ✓")
            
            # Initialize text-to-speech
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', TTS_RATE)
            self.tts_engine.setProperty('volume', TTS_VOLUME)
            
            print("\n✓ All components initialized successfully!\n")
            self.display.show_emotion('happy', 'Ready!')
        
        except Exception as e:
            print(f"\n✗ Initialization failed: {e}")
            print("\nPlease check:")
            print("  • LCD is connected properly (run: i2cdetect -y 1)")
            print("  • Microphone and speaker are connected")
            print("  • Ollama is running (run: ollama serve)")
            sys.exit(1)
    
    def speak(self, text):
        """
        Convert text to speech
        
        Args:
            text (str): Text to speak
        """
        try:
            self.display.show_emotion('speaking', text[:30])
            
            if DEBUG_MODE:
                print(f"[TTS] Speaking: '{text}'")
            
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        
        except Exception as e:
            print(f"[TTS] ERROR: {e}")
    
    def listen(self):
        """
        Record and transcribe user speech
        
        Returns:
            str: Transcribed text or empty string
        """
        try:
            # Show listening animation
            self.display.show_emotion('listening', 'Listening...')
            
            # Record audio
            audio_file = self.audio_handler.record_audio(filename="user_input.wav")
            
            # Transcribe
            self.display.show_emotion('thinking', 'Processing...')
            text = self.stt.transcribe(audio_file)
            
            # Clean up audio file if not saving
            if not SAVE_AUDIO_FILES and os.path.exists(audio_file):
                os.remove(audio_file)
            
            return text
        
        except Exception as e:
            print(f"[Listen] ERROR: {e}")
            self.display.show_emotion('confused', 'Error!')
            return ""
    
    def process_query(self, user_text):
        """
        Process user query and generate response
        
        Args:
            user_text (str): User's transcribed speech
        
        Returns:
            tuple: (response_text, emotion)
        """
        try:
            # Show thinking state
            self.display.animate_thinking(1)
            
            # Get LLM response
            llm_response = self.llm_client.get_response(user_text)
            
            # Detect emotion from response
            emotion, clean_response = self.emotion_detector.detect_from_tags(llm_response)
            
            # If no tag found, use keyword detection
            if not emotion:
                emotion = self.emotion_detector.detect_emotion(clean_response)
            
            return clean_response, emotion
        
        except Exception as e:
            print(f"[Process] ERROR: {e}")
            return "I'm having trouble processing that right now.", 'confused'
    
    def run(self):
        """Main application loop"""
        print("="*60)
        print("         VOICE ASSISTANT STARTED")
        print("="*60)
        print("\nInstructions:")
        print("  • Press ENTER to start recording")
        print("  • Speak your question (5 seconds)")
        print("  • Wait for the assistant to respond")
        print("  • Press Ctrl+C to exit anytime")
        print("\n" + "="*60 + "\n")
        
        # Welcome message
        self.speak("Hello! I am your voice assistant. Press enter to talk to me.")
        
        try:
            while True:
                # Wait for user to press Enter
                self.display.show_emotion('happy', 'Press Enter')
                input("\n>>> Press ENTER to speak (or Ctrl+C to exit)...\n")
                
                # Listen to user
                print("\n  Listening...")
                user_text = self.listen()
                
                # Check if we got any input
                if not user_text or len(user_text.strip()) < 2:
                    print("  Didn't hear anything. Please try again.")
                    self.display.show_emotion('confused', "Didn't hear")
                    self.speak("Sorry, I didn't hear anything. Please try again.")
                    continue
                
                print(f"  You said: \"{user_text}\"")
                
                # Process the query
                print("\n  Thinking...")
                response_text, emotion = self.process_query(user_text)
                
                print(f"  Emotion detected: {emotion}")
                print(f"  Response: \"{response_text}\"")
                
                # Display emotion on LCD
                self.display.show_emotion(emotion, response_text[:30])
                
                # Speak the response
                print("\n  Speaking...")
                self.speak(response_text)
                
                print("\n" + "-"*60)
        
        except KeyboardInterrupt:
            print("\n\n" + "="*60)
            print("           SHUTTING DOWN")
            print("="*60 + "\n")
            self.shutdown()
    
    def shutdown(self):
        """Clean shutdown of all components"""
        print("Cleaning up...")
        
        try:
            self.display.show_message("Goodbye!", "See you later!")
            time.sleep(2)
            self.display.cleanup()
            self.audio_handler.cleanup()
            print("✓ Cleanup complete")
        except:
            pass
        
        print("\nGoodbye!\n")


# Main entry point
if __name__ == "__main__":
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n\nExiting...")
    except Exception as e:
        print(f"\n\nFATAL ERROR: {e}")
        print("\nPlease check your setup and try again.")
        sys.exit(1)
