from src.audio.speech import listen
from src.audio.speaker import speak

from src.utils.cleaner import clean_command
from src.core.router import route
from src.core.executor import execute


def run_assistant():
    """Main assistant loop."""

    print("=" * 50)
    print("Jarvis AI Assistant Started")
    print("=" * 50)

    speak("Jarvis is ready.")

    while True:
        try:
            # ---------------- LISTEN ---------------- #
            text = listen()

            if not text:
                continue

            # ---------------- CLEAN ---------------- #
            command = clean_command(text)

            if not command:
                continue

            print(f"\nCommand : {command}")

            # Split multiple commands
            commands = [
                cmd.strip()
                for cmd in command.split(" and ")
                if cmd.strip()
            ]

            for cmd in commands:

                task_type = route(cmd)

                print(f"Task Type : {task_type}")

                response = execute(task_type, cmd, speak)

                if response:

                    print(f"Jarvis : {response}")

                    # Exit command
                    if task_type == "exit":
                        speak(response)
                        print("Shutting down Jarvis...")
                        return

                    speak(response)

        except KeyboardInterrupt:
            print("\nStopping Jarvis...")
            speak("Goodbye.")
            break

        except Exception as e:
            print(f"\nMain Loop Error : {e}")
            speak("Sorry, something went wrong.")


if __name__ == "__main__":
    run_assistant()