import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os

def listen_and_translate():
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("🎤 Speak in English...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        # Convert Speech to Text (English)
        english_text = recognizer.recognize_google(audio, language='en-US')
        print("You said:", english_text)

        # Translate English to Kannada
        translator = Translator()
        translated = translator.translate(english_text, src='en', dest='kn')
        kannada_text = translated.text
        print("Translated (Kannada):", kannada_text)

        # Convert Kannada Text to Speech
        tts = gTTS(text=kannada_text, lang='kn')
        tts.save("reply.mp3")

        # Play Audio (Windows)
        os.system("start reply.mp3")

    except Exception as e:
        print("Error:", e)

# Run continuously
while True:
    listen_and_translate()