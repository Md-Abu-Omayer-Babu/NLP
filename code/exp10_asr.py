"""Experiment 10: Automatic Speech Recognition (ASR) - audio to text."""
import os
import subprocess

import speech_recognition as sr

# Prefer the clear gTTS mp3 from exp09_tts.py; use the wav if that is all we have.
if os.path.exists("output.mp3"):
    import imageio_ffmpeg

    audio_file = "output.wav"
    subprocess.run(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-i", "output.mp3", audio_file],
        check=True,
        capture_output=True,
    )
elif os.path.exists("output.wav"):
    audio_file = "output.wav"
else:
    raise SystemExit("No audio found. Run exp09_tts.py first.")

recognizer = sr.Recognizer()
with sr.AudioFile(audio_file) as source:
    audio = recognizer.record(source)

try:
    print("Transcription:", recognizer.recognize_google(audio))
except sr.UnknownValueError:
    print("Could not understand the audio.")
except sr.RequestError as exc:
    print("Speech service unavailable (needs internet):", exc)
