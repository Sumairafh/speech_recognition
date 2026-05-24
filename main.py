import speech_recognition as sr
import pyttsx3

# initialize recognizer
recognizer = sr.Recognizer()

# text-to-speech engine (optional)
engine = pyttsx3.init()

while True:
    try:
        # use microphone
        with sr.Microphone() as source:
            print("Listening...")
            
            recognizer.adjust_for_ambient_noise(source, duration=0.2)
            audio = recognizer.listen(source)

        # convert speech to text
        text = recognizer.recognize_google(audio)
        text = text.lower()

        print(f"Recognized: {text}")

    except sr.UnknownValueError:
        print("Sorry, could not understand audio")

    except sr.RequestError:
        print("Could not request results, check internet connection")