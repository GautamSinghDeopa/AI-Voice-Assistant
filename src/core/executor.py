from src.brain.llm import ask_jarvis

from src.skills import system
from src.skills import apps
from src.skills import projects


# ================= SYSTEM COMMANDS ================= #
SYSTEM_COMMANDS = {
    "shutdown": ("Shutting down system", system.shutdown_pc),
    "restart": ("Restarting system", system.restart_pc),
    "lock": ("Locking system", system.lock_pc),
    "sleep": ("Putting system to sleep", system.sleep_pc),
    "volume up": ("Increasing volume", system.volume_up),
    "volume down": ("Decreasing volume", system.volume_down),
    "mute": ("Muting volume", system.volume_mute),
    "show desktop": ("Showing desktop", system.show_desktop),
    "desktop": ("Showing desktop", system.show_desktop),
    "minimize": ("Minimizing window", system.minimize_window),
    "maximize": ("Maximizing window", system.maximize_window),
    "switch window": ("Switching window", system.switch_window),
}


# ================= APP COMMANDS ================= #
APP_COMMANDS = {
    "chrome": ("Opening Chrome", apps.open_chrome),
    "notepad": ("Opening Notepad", apps.open_notepad),
    "calculator": ("Opening Calculator", apps.open_calculator),
    "youtube": ("Opening YouTube", apps.open_youtube),
    "google": ("Opening Google", apps.open_google),
}


def execute(task_type: str, command: str, speak):

    command = command.lower().strip()

    # ================= SYSTEM ================= #
    if task_type == "system":

        for keyword, (message, action) in SYSTEM_COMMANDS.items():
            if keyword in command:
                speak(message)
                action()
                return None

        speak("System command not recognized")
        return None

    # ================= PROJECT ================= #
    elif task_type == "project":
        speak("Creating project")
        projects.create_project(command)
        return None

    # ================= APPS ================= #
    elif task_type == "apps":

        for keyword, (message, action) in APP_COMMANDS.items():
            if keyword in command:
                speak(message)
                action()
                return None

        speak("Application not recognized")
        return None

    # ================= WEB / AI ================= #
    elif task_type in ("web", "ai"):
        return ask_jarvis(command)

    # ================= IGNORE ================= #
    elif task_type == "ignore":
        return None

    # ================= EXIT ================= #
    elif task_type == "exit":
        speak("Goodbye")
        return "exit"

    # ================= UNKNOWN ================= #
    speak("I don't know how to handle that yet.")
    return None