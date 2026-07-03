import pyttsx3

# Initialize only once
engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text):
    engine.say(str(text))
    engine.runAndWait()