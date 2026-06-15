import speech_recognition as sr
import os
import re

# Paths
audio_file = "files/travel_output.wav"
output_file = "files/transcribed_speech.txt"

# Ensure output folder exists
os.makedirs("files", exist_ok=True)

# Initialize recognizer
recognizer = sr.Recognizer()

try:
    with sr.AudioFile(audio_file) as source:
        print("Loading audio file...")
        audio_data = recognizer.record(source)

    print("Transcribing audio...")

    # Convert speech to text
    text = recognizer.recognize_google(audio_data)



    # Fix extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    text = text[0].upper() + text[1:] if text else text

    # Save cleaned text
    with open(output_file, "w") as f:
        f.write(text)

    print("Done! Transcription saved successfully.")
    print("File location:", output_file)


except FileNotFoundError:
    print("Error: Audio file not found. Check file path.")