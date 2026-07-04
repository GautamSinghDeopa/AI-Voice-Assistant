import speech_recognition as sr

recognizer = sr.Recognizer()

recognizer.energy_threshold = 250
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8
recognizer.non_speaking_duration = 0.5

mic = sr.Microphone(device_index=1)


# Run only once when Jarvis starts
with mic as source:
    print("Calibrating microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=2)

print("Microphone Ready")


def listen():
    with mic as source:

        print("🎤 Listening...")

        try:
            audio = recognizer.listen(
                source,
                timeout=None,
                phrase_time_limit=8
            )

            text = recognizer.recognize_google(audio)

            text = text.lower().strip()

            if text:
                print("You said:", text)

            return text

        except sr.UnknownValueError:
            return ""

        except sr.WaitTimeoutError:
            return ""

        except sr.RequestError:
            print("Internet connection problem.")
            return ""

        except Exception as e:
            print("Speech Error:", e)
            return ""