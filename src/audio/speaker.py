import pyttsx3

# ---------------------------------
# Initialize TTS Engine
# ---------------------------------

engine = pyttsx3.init()

# Voice Settings
engine.setProperty("rate", 175)      # Speaking speed
engine.setProperty("volume", 1.0)    # Volume (0.0 to 1.0)

# Select the first available voice
voices = engine.getProperty("voices")

if voices:
    engine.setProperty("voice", voices[0].id)


# ---------------------------------
# Speak Function
# ---------------------------------

def speak(text):
    """
    Convert text to speech.

    Args:
        text (str): Text to speak.
    """

    if text is None:
        return

    text = str(text).strip()

    if not text:
        return

    try:
        # Stop anything currently in the queue
        engine.stop()

        # Speak
        engine.say(text)
        engine.runAndWait()

    except Exception as e:
        print(f"TTS Error: {e}")


# ---------------------------------
# Testing
# ---------------------------------

if __name__ == "__main__":

    while True:

        text = input("Enter text: ")

        if text.lower() in {"exit", "quit"}:
            break

        speak(text)