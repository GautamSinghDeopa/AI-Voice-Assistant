"""
executor.py

Executes commands routed by router.py.
"""

from src.brain.llm import ask_jarvis

from src.skills import system
from src.skills import apps
from src.skills import projects


# ==========================================
# SYSTEM COMMANDS
# ==========================================

SYSTEM_COMMANDS = {
    "shutdown": ("Shutting down system.", system.shutdown_pc),
    "restart": ("Restarting system.", system.restart_pc),
    "lock": ("Locking system.", system.lock_pc),
    "sleep": ("Putting system to sleep.", system.sleep_pc),

    "volume up": ("Increasing volume.", system.volume_up),
    "volume down": ("Decreasing volume.", system.volume_down),
    "mute": ("Muting volume.", system.volume_mute),

    "show desktop": ("Showing desktop.", system.show_desktop),
    "desktop": ("Showing desktop.", system.show_desktop),

    "minimize": ("Minimizing window.", system.minimize_window),
    "maximize": ("Maximizing window.", system.maximize_window),
    "switch window": ("Switching window.", system.switch_window),
}


# ==========================================
# APPLICATION COMMANDS
# ==========================================

APP_COMMANDS = {
    "chrome": ("Opening Chrome.", apps.open_chrome),
    "notepad": ("Opening Notepad.", apps.open_notepad),
    "calculator": ("Opening Calculator.", apps.open_calculator),
    "youtube": ("Opening YouTube.", apps.open_youtube),
    "google": ("Opening Google.", apps.open_google),
}


# ==========================================
# Helper Function
# ==========================================

def execute_action(command: str, command_map: dict, speak) -> bool:
    """
    Execute the first matching command.

    Returns:
        True  -> Command executed
        False -> No matching command
    """

    for keyword, (message, action) in command_map.items():

        if keyword in command:

            speak(message)

            try:
                action()
            except Exception as e:
                print(f"Execution Error: {e}")
                speak("Sorry, something went wrong while executing the command.")

            return True

    return False


# ==========================================
# Main Executor
# ==========================================

def execute(task_type: str, command: str, speak):
    """
    Execute a routed command.

    Args:
        task_type (str): Category returned by router.py
        command (str): User command
        speak (function): Text-to-speech function

    Returns:
        str | None
    """

    command = command.lower().strip()

    try:

        # ---------------- SYSTEM ---------------- #

        if task_type == "system":

            if not execute_action(command, SYSTEM_COMMANDS, speak):
                speak("System command not recognized.")

            return None

        # ---------------- PROJECT ---------------- #

        if task_type == "project":

            speak("Creating your project.")

            try:
                projects.create_project(command)
            except Exception as e:
                print(f"Project Error: {e}")
                speak("Unable to create the project.")

            return None

        # ---------------- APPS ---------------- #

        if task_type == "apps":

            if not execute_action(command, APP_COMMANDS, speak):
                speak("Application not recognized.")

            return None

        # ---------------- WEB / AI ---------------- #

        if task_type in {"web", "ai"}:
            return ask_jarvis(command)

        # ---------------- IGNORE ---------------- #

        if task_type == "ignore":
            return None

        # ---------------- EXIT ---------------- #

        if task_type == "exit":
            return "Goodbye"

        # ---------------- UNKNOWN ---------------- #

        return "I don't know how to handle that command yet."

    except Exception as e:

        print(f"Executor Error: {e}")
        return "Sorry, something unexpected happened."