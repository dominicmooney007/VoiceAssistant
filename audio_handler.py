"""
Audio Handler
Manages audio recording and playback
"""
import pyaudio
import wave
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (AUDIO_RATE, AUDIO_CHANNELS, AUDIO_CHUNK, 
                    RECORD_SECONDS, DEBUG_MODE, SAVE_AUDIO_FILES)

class AudioHandler:
    """Handles audio input and output operations"""
    
    def __init__(self):
        """Initialize PyAudio"""
        self.audio = pyaudio.PyAudio()
        
        if DEBUG_MODE:
            print("[Audio] Handler initialized")
            self._list_devices()
    
    def _list_devices(self):
        """List all available audio devices"""
        print("\n[Audio] Available devices:")
        for i in range(self.audio.get_device_count()):
            info = self.audio.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                print(f"  Input {i}: {info['name']}")
    
    def record_audio(self, duration=RECORD_SECONDS, filename="input.wav"):
        """
        Record audio from microphone
        
        Args:
            duration (int): Recording duration in seconds
            filename (str): Output filename
        
        Returns:
            str: Path to recorded audio file
        """
        if DEBUG_MODE:
            print(f"[Audio] Recording for {duration} seconds...")
        
        try:
            # Open stream
            stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=AUDIO_CHANNELS,
                rate=AUDIO_RATE,
                input=True,
                frames_per_buffer=AUDIO_CHUNK
            )
            
            frames = []
            
            # Record audio
            for i in range(0, int(AUDIO_RATE / AUDIO_CHUNK * duration)):
                data = stream.read(AUDIO_CHUNK)
                frames.append(data)
            
            # Stop stream
            stream.stop_stream()
            stream.close()
            
            # Save to file
            wf = wave.open(filename, 'wb')
            wf.setnchannels(AUDIO_CHANNELS)
            wf.setsampwidth(self.audio.get_sample_size(pyaudio.paInt16))
            wf.setframerate(AUDIO_RATE)
            wf.writeframes(b''.join(frames))
            wf.close()
            
            if DEBUG_MODE:
                print(f"[Audio] Recording saved: {filename}")
            
            return filename
        
        except Exception as e:
            print(f"[Audio] ERROR recording: {e}")
            raise
    
    def cleanup(self):
        """Clean up PyAudio resources"""
        self.audio.terminate()
        if DEBUG_MODE:
            print("[Audio] Handler closed")


# Test code
if __name__ == "__main__":
    print("Testing Audio Handler...\n")
    
    handler = AudioHandler()
    
    try:
        print("Recording 3 seconds of audio...")
        print("Speak now!")
        
        filename = handler.record_audio(duration=3, filename="audio_test.wav")
        
        print(f"\nRecording complete: {filename}")
        print("Playing back...")
        
        os.system(f"aplay {filename}")
        
        print("\nTest complete!")
        
        # Cleanup test file
        if os.path.exists(filename):
            os.remove(filename)
            print("Test file removed")
    
    except KeyboardInterrupt:
        print("\nTest interrupted")
    finally:
        handler.cleanup()
