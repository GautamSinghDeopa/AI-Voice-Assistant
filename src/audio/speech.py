import speech_recognition as sr

recognizer = sr.Recognizer()

# Adjusted for your headset mic. Set the correct device_index after listing.
mic = sr.Microphone(device_index=1)  # Change 1 to the correct index based on your list


recognizer.energy_threshold = 200
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.6


def listen():
    with mic as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=5
            )

            text = recognizer.recognize_google(audio)

            print("You said:", text)

            return text.lower()

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""

        except sr.UnknownValueError:
            print("Sorry, I couldn't understand you.")
            return ""

        except sr.RequestError as e:
            print("Google Speech Recognition error:",)
            