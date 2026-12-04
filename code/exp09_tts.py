"""Experiment 9: Text-to-Speech (TTS) - convert text to an audio file."""
TEXT = "Hello! Welcome to the Natural Language Processing lab."

try:
    from gtts import gTTS

    gTTS(text=TEXT, lang="en").save("output.mp3")
    print("Saved audio to output.mp3")
except Exception as exc:
    print("gTTS unavailable:", exc)

try:  # offline wav copy, so ASR works without ffmpeg
    import pyttsx3

    engine = pyttsx3.init()
    engine.save_to_file(TEXT, "output.wav")
    engine.runAndWait()
    print("Saved audio to output.wav")
except Exception as exc:
    print("pyttsx3 unavailable:", exc)
