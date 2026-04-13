import os
from groq import Groq
from dotenv import load_dotenv

# Load the environment variables from the .env file
load_dotenv()

client = Groq()

def transcribe_audio(audio_path):
    """Takes an audio file path and returns text using Groq's Whisper API."""
    print("Sending audio to Groq Whisper...")
    try:
        with open(audio_path, "rb") as file:
            transcription = client.audio.transcriptions.create(
              file=(audio_path, file.read()),
              model="whisper-large-v3",
              response_format="text",
              language="en"
            )
        return transcription.strip()
    except Exception as e:
        return f"Error during transcription: {str(e)}"