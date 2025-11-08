"""
Speech-to-Text Module
Converts audio to text using Faster-Whisper
"""
from faster_whisper import WhisperModel
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import WHISPER_MODEL, WHISPER_DEVICE, WHISPER_COMPUTE_TYPE, DEBUG_MODE

class SpeechToText:
    """Speech recognition using Faster-Whisper"""
    
    def __init__(self):
        """Initialize Whisper model"""
        if DEBUG_MODE:
            print(f"[STT] Loading Whisper model '{WHISPER_MODEL}'...")
        
        try:
            self.model = WhisperModel(
                WHISPER_MODEL,
                device=WHISPER_DEVICE,
                compute_type=WHISPER_COMPUTE_TYPE
            )
            
            if DEBUG_MODE:
                print("[STT] Model loaded successfully")
        
        except Exception as e:
            print(f"[STT] ERROR loading model: {e}")
            raise
    
    def transcribe(self, audio_file):
        """
        Convert audio file to text
        
        Args:
            audio_file (str): Path to audio file
        
        Returns:
            str: Transcribed text
        """
        if DEBUG_MODE:
            print(f"[STT] Transcribing: {audio_file}")
        
        try:
            # Transcribe audio
            segments, info = self.model.transcribe(audio_file)
            
            # Combine all segments
            text = " ".join([segment.text for segment in segments])
            text = text.strip()
            
            if DEBUG_MODE:
                print(f"[STT] Transcription: '{text}'")
                print(f"[STT] Language: {info.language} (confidence: {info.language_probability:.2f})")
            
            return text
        
        except Exception as e:
            print(f"[STT] ERROR during transcription: {e}")
            return ""


# Test code
if __name__ == "__main__":
    print("Testing Speech-to-Text...\n")
    
    # First, record some audio
    from audio_handler import AudioHandler
    
    audio_handler = AudioHandler()
    stt = SpeechToText()
    
    try:
        print("Recording 5 seconds...")
        print("Say: 'Hello, this is a test of speech recognition'")
        
        audio_file = audio_handler.record_audio(duration=5, filename="stt_test.wav")
        
        print("\nTranscribing...")
        text = stt.transcribe(audio_file)
        
        print(f"\nResult: '{text}'")
        print("\nTest complete!")
        
        # Cleanup
        if os.path.exists(audio_file):
            os.remove(audio_file)
    
    except KeyboardInterrupt:
        print("\nTest interrupted")
    finally:
        audio_handler.cleanup()
