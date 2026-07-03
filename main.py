from src.audio.speech import listen
from src.audio.speaker import speak

from src.utils.cleaner import clean_command
from src.core.router import route
from src.core.executor import execute


def run_assistant():
    speak("Jarvis is ready")

    while True:

        # ================= LISTEN ================= #
        text = listen()

        if not text or len(text.strip()) < 2:
            continue

        # ================= CLEAN ================= #
        command = clean_command(text)

        print("\nCommand:", command)

        # ================= SPLIT MULTIPLE COMMANDS ================= #
        commands_list = [cmd.strip() for cmd in command.split(" and ")]

        # ================= PROCESS EACH COMMAND ================= #
        for cmd in commands_list:

            task_type = route(cmd)

            print("Task Type:", task_type)

            # ============== EXIT ============== #
            if task_type == "exit":
                speak("Goodbye")
                print("Shutting down Jarvis...")
                return

            # ============== IGNORE ============== #
            if task_type == "ignore":
                continue

            # ============== EXECUTE ============== #
            response = execute(task_type, cmd, speak)

            # ============== AI RESPONSE ============== #
            if response:
                print("Jarvis:", response)
                speak(response)


if __name__ == "__main__":
    run_assistant()