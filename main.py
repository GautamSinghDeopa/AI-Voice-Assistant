import commands
import os
import subprocess
from src.audio.speech import listen
from src.audio.speaker import speak


# ================= CLEAN COMMAND ================= #
def clean_command(command):
    command = command.lower()
    command = command.replace("hey toto", "")
    command = command.replace("hey jarvis", "")
    return command.strip()


# ================= MILESTONE 13: SINGLE PROJECT ================= #
def create_project(command):

    command = command.lower()

    language = "python"

    if "cpp" in command or "c++" in command:
        language = "cpp"
    elif "java" in command:
        language = "java"
    elif command.startswith("create c") or " c project" in command:
        language = "c"
    elif "python" in command:
        language = "python"

    if "named" in command:
        project_name = command.split("named")[-1].strip()
    else:
        project_name = "NewProject"

    templates = {
        "python": ("main.py", 'print("Hello Python Project")'),

        "cpp": ("main.cpp",
                '#include<iostream>\nusing namespace std;\n\nint main(){\n    cout<<"Hello C++";\n    return 0;\n}'),

        "java": ("Main.java",
                 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello Java");\n    }\n}'),

        "c": ("main.c",
              '#include<stdio.h>\n\nint main(){\n    printf("Hello C");\n    return 0;\n}')
    }

    file_name, code = templates[language]

    path = os.path.join(os.getcwd(), project_name)
    os.makedirs(path, exist_ok=True)

    file_path = os.path.join(path, file_name)

    with open(file_path, "w") as f:
        f.write(code)

    speak(f"{language} project {project_name} created")

    try:
        subprocess.Popen(["code", path])
    except:
        speak("VS Code not found in PATH")


# ================= MILESTONE 14: MULTI FILE PROJECT ================= #
def create_multi_project(command):

    command = command.lower()

    # ================= PROJECT NAME ================= #
    if "named" in command:
        project_name = command.split("named")[-1].split("with")[0].strip()
    else:
        project_name = "NewProject"

    # ================= FILE DETECTION ================= #
    files = ["main.py"]

    if "login" in command:
        files.append("login.py")

    if "api" in command:
        files.append("api.py")

    if "ui" in command:
        files.append("ui.py")

    if "utils" in command:
        files.append("utils.py")

    # ================= CREATE FOLDER ================= #
    path = os.path.join(os.getcwd(), project_name)
    os.makedirs(path, exist_ok=True)

    # ================= TEMPLATES ================= #
    templates = {
        "main.py": 'print("Main file running")',
        "login.py": 'print("Login module running")',
        "api.py": 'print("API module running")',
        "ui.py": 'print("UI module running")',
        "utils.py": 'print("Utils module running")'
    }

    # ================= CREATE FILES ================= #
    for file in files:
        file_path = os.path.join(path, file)
        with open(file_path, "w") as f:
            f.write(templates[file])

    speak(f"Multi file project {project_name} created")

    try:
        subprocess.Popen(["code", path])
    except:
        speak("VS Code not found")


# ================= COMMAND PROCESSOR ================= #
def process_command(command):

    # ================= WINDOW CONTROLS ================= #
    if "maximize" in command and "window" in command:
        speak("Maximizing window")
        commands.maximize_window()

    elif "minimize" in command and "window" in command:
        speak("Minimizing window")
        commands.minimize_window()

    elif "restore" in command:
        speak("Restoring window")
        commands.restore_window()

    elif "close" in command and "window" in command:
        speak("Closing window")
        commands.close_window()

    elif "switch" in command and "window" in command:
        speak("Switching window")
        commands.switch_window()

    elif "show" in command and "desktop" in command:
        speak("Showing desktop")
        commands.show_desktop()

    # ================= VOLUME ================= #
    elif "volume up" in command or "increase volume" in command:
        speak("Increasing volume")
        commands.volume_up()

    elif "volume down" in command or "decrease volume" in command:
        speak("Decreasing volume")
        commands.volume_down()

    elif "mute" in command:
        speak("Muting volume")
        commands.volume_mute()

    # ================= MEDIA ================= #
    elif "play" in command or "pause" in command or "play video" in command:
        speak("Play pause")
        commands.media_play_pause()

    elif "next" in command:
        speak("Next video")
        commands.media_next()

    elif "previous" in command:
        speak("Previous video")
        commands.media_previous()

    elif "forward" in command or "skip forward" in command:
        speak("Skipping forward")
        commands.skip_forward_10()

    elif "backward" in command or "skip backward" in command:
        speak("Skipping backward")
        commands.skip_backward_10()

    # ================= SYSTEM ================= #
    elif "shutdown" in command:
        speak("Shutting down system")
        commands.shutdown_pc()

    elif "restart" in command:
        speak("Restarting system")
        commands.restart_pc()

    elif "lock" in command:
        speak("Locking system")
        commands.lock_pc()

    elif "sleep" in command:
        speak("Sleeping system")
        commands.sleep_pc()

    # ================= APPS ================= #
    elif "open notepad" in command:
        speak("Opening Notepad")
        commands.open_notepad()

    elif "open chrome" in command:
        speak("Opening Chrome")
        commands.open_chrome()

    elif "open calculator" in command:
        speak("Opening Calculator")
        commands.open_calculator()

    # ================= WEBSITES ================= #
    elif "open youtube" in command:
        speak("Opening YouTube")
        commands.open_youtube()

    elif "open google" in command:
        speak("Opening Google")
        commands.open_google()

    # ================= SCREENSHOT ================= #
    elif "screenshot" in command:
        speak("Taking screenshot")
        commands.take_screenshot()

    # ================= TIME & DATE ================= #
    elif "time" in command:
        speak(commands.tell_time())

    elif "date" in command:
        speak(commands.tell_date())

    # ================= MILESTONE ROUTING ================= #
    elif "project" in command and "with" in command:
        create_multi_project(command)

    elif "project" in command:
        create_project(command)

    # ================= EXIT ================= #
    elif "exit" in command:
        speak("Goodbye!")
        exit()

    # ================= DEFAULT ================= #
    else:
        speak("Sorry, I did not understand the command")
        print("Unknown command:", command)


# ================= MAIN LOOP ================= #
def run_assistant():
    speak("Jarvis is ready")

    while True:
        text = listen()

        if not text:
            continue

        command = clean_command(text)

        print("Command:", command)

        parts = command.split(" and ")

        for part in parts:
            process_command(part.strip())


# ================= RUN ================= #
if __name__ == "__main__":
    run_assistant()