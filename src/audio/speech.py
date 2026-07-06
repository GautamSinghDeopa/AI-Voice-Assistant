import speech_recognition as sr

# -------------------------------
# Speech Recognizer Configuration
# -------------------------------

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8
recognizer.non_speaking_duration = 0.4
recognizer.phrase_threshold = 0.3

# Set to None to use the system default microphone.
# Change this only if you know your microphone index.
MIC_DEVICE_INDEX = None

mic = sr.Microphone(device_index=MIC_DEVICE_INDEX)

# -------------------------------
# Initial Microphone Calibration
# -------------------------------

print("Calibrating microphone... Please stay silent.")

try:
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)

    print("Microphone Ready.")
    print("-" * 40)

except Exception as e:
    print(f"Microphone initialization failed: {e}")


# -------------------------------
# Listen Function
# -------------------------------

def listen():
    """
    Listen to the microphone and return recognized speech.

    Returns:
        str: recognized text
        "" : if recognition failed
    """

    try:
        with mic as source:

            # Small recalibration before every command
            recognizer.adjust_for_ambient_noise(source, duration=0.2)

            print("🎤 Listening...")

            audio = recognizer.listen(
                source,
                timeout=None,
                phrase_time_limit=10
            )

        print("Recognizing...")

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        text = text.lower().strip()

        if text:
            print(f"You said: {text}")

        return text

    except sr.UnknownValueError:
        print("Didn't catch that.")
        return ""

    except sr.WaitTimeoutError:
        print("Listening timed out.")
        return ""

    except sr.RequestError as e:
        print(f"Speech recognition service error: {e}")
        return ""

    except OSError as e:
        print(f"Microphone error: {e}")
        return ""

    except KeyboardInterrupt:
        raise

    except Exception as e:
        print(f"Speech Error: {e}")
        return ""


# -------------------------------
# Testing
# -------------------------------

if __name__ == "__main__":

    print("Speech Recognition Test")
    print("Say 'exit' to quit.")
    print("-" * 40)

    while True:

        command = listen()

        if not command:
            continue

        if command in {"exit", "quit", "stop", "goodbye"}:
            print("Shutting down...")
            break

        print(f"Command Received: {command}")