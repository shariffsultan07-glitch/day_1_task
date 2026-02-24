from googletrans import Translator
from gtts import gTTS
import os

def translate_and_speak(text, output_audio="kannada_audio.mp3"):
    try:
        # Step 1: Translate English to Kannada
        translator = Translator()
        translated = translator.translate(text, src='en', dest='kn')
        kannada_text = translated.text
        
        print("Original Text:", text)
        print("Translated Text (Kannada):", kannada_text)

        # Step 2: Convert Kannada text to speech
        tts = gTTS(text=kannada_text, lang='kn')
        tts.save(output_audio)

        print(f"Audio saved as {output_audio}")

        # Optional: Play audio (Windows)
        os.system(f"start {output_audio}")

    except Exception as e:
        print("Error:", e)


# Example usage
english_text = input("Enter English text: ")
translate_and_speak(english_text)