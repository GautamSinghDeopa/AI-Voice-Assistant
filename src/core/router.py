def route(command: str) -> str:
    command = command.lower().strip()

    # ================= IGNORE ================= #
    ignore_words = {
        "no",
        "yes",
        "ok",
        "okay",
        "hmm",
        "thank",
        "thanks",
        "thank you",
        "nothing"
    }

    if command in ignore_words:
        return "ignore"

    # ================= EXIT ================= #
    exit_words = {
        "exit",
        "quit",
        "stop",
        "shutdown jarvis",
        "goodbye"
    }

    if command in exit_words:
        return "exit"

    # ================= SYSTEM ================= #
    system_keywords = (
        "shutdown",
        "restart",
        "lock",
        "sleep",
        "volume up",
        "volume down",
        "mute",
        "minimize",
        "maximize",
        "close window",
        "switch window",
        "show desktop",
        "desktop",
    )

    if any(keyword in command for keyword in system_keywords):
        return "system"

    # ================= PROJECT ================= #
    project_keywords = (
        "create project",
        "build project",
        "generate project",
        "new project",
    )

    if any(keyword in command for keyword in project_keywords):
        return "project"

    # ================= APPS ================= #
    app_keywords = (
        "chrome",
        "notepad",
        "calculator",
        "youtube",
        "google",
    )

    if any(keyword in command for keyword in app_keywords):
        return "apps"

    # ================= WEB ================= #
    web_keywords = (
        "search",
        "find",
        "look up",
    )

    if any(keyword in command for keyword in web_keywords):
        return "web"

    # ================= AI ================= #
    return "ai"