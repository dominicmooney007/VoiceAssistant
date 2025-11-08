#!/usr/bin/env python3
import pyaudio
import wave

print("=== Microphone Test ===")

# Audio settings
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000
RECORD_SECONDS = 3
OUTPUT_FILE = "test_recording.wav"

# Initialize PyAudio
audio = pyaudio.PyAudio()

# List available input devices
print("\nAvailable input devices:")
for i in range(audio.get_device_count()):
    info = audio.get_device_info_by_index(i)
    if info['maxInputChannels'] > 0:
        print(f"  Device {i}: {info['name']}")

# Open stream
stream = audio.open(
    format=FORMAT,
    channels=CHANNELS,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

print(f"\nRecording for {RECORD_SECONDS} seconds...")
print("Speak into the microphone!")

frames = []

# Record audio
for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
    data = stream.read(CHUNK)
    frames.append(data)

print("Recording complete!")

# Stop and close stream
stream.stop_stream()
stream.close()
audio.terminate()

# Save recording
wf = wave.open(OUTPUT_FILE, 'wb')
wf.setnchannels(CHANNELS)
wf.setsampwidth(audio.get_sample_size(FORMAT))
wf.setframerate(RATE)
wf.writeframes(b''.join(frames))
wf.close()

print(f"\nRecording saved as: {OUTPUT_FILE}")
print("Playing back recording...")

# Play back the recording
import os
os.system(f"aplay {OUTPUT_FILE}")

print("Test complete!")
