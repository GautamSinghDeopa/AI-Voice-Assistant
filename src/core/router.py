def route(command: str) -> str:
    command = command.lower().strip()

    # ================= IGNORE FIRST ================= #
    ignore_words = [
        "no", "yes", "ok", "okay", "hmm",
        "thank", "thanks", "thank you", "nothing"
    ]

    if command in ignore_words:
        return "ignore"

    # ================= EXIT ================= #
    if command in ["exit", "quit", "stop", "shutdown jarvis", "goodbye"]:
        return "exit"

    # ================= SYSTEM ================= #
    system_keywords = [
        "shutdown", "restart", "lock", "sleep",
        "volume up", "volume down", "mute",
        "minimize", "maximize",
        "close window", "switch window",
        "show desktop", "desktop"
    ]

    for word in system_keywords:
        if word in command:
            return "system"

    # ================= PROJECT (IMPORTANT BEFORE APPS) ================= #
    if "create project" in command or "project" in command:
        return "project"

    # ================= APPS ================= #
    app_keywords = [
        "open chrome", "chrome",
        "open notepad", "notepad",
        "open calculator", "calculator",
        "open youtube", "youtube",
        "open google", "google"
    ]

    for word in app_keywords:
        if word in command:
            return "apps"

    # ================= WEB ================= #
    web_keywords = ["search", "find", "look up"]

    for word in web_keywords:
        if word in command:
            return "web"

    # ================= AI FALLBACK ================= #
    return "ai"