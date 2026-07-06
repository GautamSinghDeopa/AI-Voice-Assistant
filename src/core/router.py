"""
router.py

Determines which module should handle a user's command.
"""

# -------------------------------
# Command Categories
# -------------------------------

IGNORE_WORDS = {
    "no",
    "yes",
    "ok",
    "okay",
    "hmm",
    "thank",
    "thanks",
    "thank you",
    "nothing",
}

EXIT_WORDS = {
    "exit",
    "quit",
    "stop",
    "goodbye",
    "shutdown jarvis",
    "close jarvis",
    "terminate jarvis",
}

SYSTEM_KEYWORDS = (
    "shutdown",
    "restart",
    "lock",
    "sleep",
    "hibernate",
    "volume up",
    "volume down",
    "mute",
    "unmute",
    "minimize",
    "maximize",
    "close window",
    "switch window",
    "show desktop",
    "desktop",
)

PROJECT_KEYWORDS = (
    "create project",
    "build project",
    "generate project",
    "new project",
    "make project",
)

APP_KEYWORDS = (
    "open chrome",
    "chrome",
    "open edge",
    "edge",
    "open firefox",
    "firefox",
    "notepad",
    "calculator",
    "paint",
    "cmd",
    "command prompt",
    "powershell",
    "youtube",
    "google",
    "spotify",
    "vscode",
    "visual studio code",
)

WEB_KEYWORDS = (
    "search",
    "find",
    "look up",
    "who is",
    "what is",
    "where is",
    "when is",
    "how to",
    "tell me about",
)

MEDIA_KEYWORDS = (
    "play",
    "pause",
    "resume",
    "next song",
    "previous song",
    "music",
    "video",
)

# -------------------------------
# Helper Function
# -------------------------------

def contains_keyword(command: str, keywords) -> bool:
    """Return True if any keyword exists in the command."""
    return any(keyword in command for keyword in keywords)


# -------------------------------
# Router
# -------------------------------

def route(command: str) -> str:
    """
    Determine which module should handle the command.

    Returns:
        ignore
        exit
        system
        project
        apps
        web
        media
        ai
    """

    if not command:
        return "ignore"

    command = command.lower().strip()

    # Ignore small talk
    if command in IGNORE_WORDS:
        return "ignore"

    # Exit commands
    if command in EXIT_WORDS:
        return "exit"

    # System commands
    if contains_keyword(command, SYSTEM_KEYWORDS):
        return "system"

    # Project generation
    if contains_keyword(command, PROJECT_KEYWORDS):
        return "project"

    # Applications
    if contains_keyword(command, APP_KEYWORDS):
        return "apps"

    # Web search
    if contains_keyword(command, WEB_KEYWORDS):
        return "web"

    # Media control
    if contains_keyword(command, MEDIA_KEYWORDS):
        return "media"

    # Default to AI conversation
    return "ai"


# -------------------------------
# Testing
# -------------------------------

if __name__ == "__main__":

    while True:

        cmd = input("Command: ").strip()

        if cmd.lower() == "exit":
            break

        print("Task Type:", route(cmd))