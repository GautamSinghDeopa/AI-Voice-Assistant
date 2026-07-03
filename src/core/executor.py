from src.brain.llm import ask_jarvis

from src.skills import system
from src.skills import apps
from src.skills import projects


def execute(task_type: str, command: str, speak):

    command = command.lower().strip()

    # ================= SYSTEM ================= #
    if task_type == "system":

        if "shutdown" in command:
            speak("Shutting down system")
            system.shutdown_pc()

        elif "restart" in command:
            speak("Restarting system")
            system.restart_pc()

        elif "lock" in command:
            speak("Locking system")
            system.lock_pc()

        elif "sleep" in command:
            speak("Putting system to sleep")
            system.sleep_pc()

        elif "volume up" in command:
            speak("Increasing volume")
            system.volume_up()

        elif "volume down" in command:
            speak("Decreasing volume")
            system.volume_down()

        elif "mute" in command:
            speak("Muting volume")
            system.volume_mute()

        elif "show desktop" in command or "desktop" in command:
            speak("Showing desktop")
            system.show_desktop()

        elif "minimize" in command:
            speak("Minimizing window")
            system.minimize_window()

        elif "maximize" in command:
            speak("Maximizing window")
            system.maximize_window()

        elif "switch window" in command:
            speak("Switching window")
            system.switch_window()

        else:
            speak("System command not recognized")

    # ================= PROJECT ================= #
    elif task_type == "project":
        speak("Creating project")
        projects.create_project(command)

    # ================= APPS ================= #
    elif task_type == "apps":

        if "chrome" in command:
            speak("Opening Chrome")
            apps.open_chrome()

        elif "notepad" in command:
            speak("Opening Notepad")
            apps.open_notepad()

        elif "calculator" in command:
            speak("Opening Calculator")
            apps.open_calculator()

        elif "youtube" in command:
            speak("Opening YouTube")
            apps.open_youtube()

        elif "google" in command:
            speak("Opening Google")
            apps.open_google()

        else:
            speak("App not recognized")

    # ================= WEB ================= #
    elif task_type == "web":
        reply = ask_jarvis(command)
        return reply

    # ================= AI ================= #
    elif task_type == "ai":
        reply = ask_jarvis(command)
        return reply

    # ================= IGNORE / EXIT ================= #
    elif task_type == "ignore":
        return None

    elif task_type == "exit":
        speak("Goodbye")
        return "exit"

    return None