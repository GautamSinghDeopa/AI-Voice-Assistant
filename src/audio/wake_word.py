"""
wake_word.py

Since Jarvis runs in continuous conversation mode,
there is no wake word required.

This module is kept only for future compatibility.
"""


def is_awake(text):
    """
    Jarvis is always awake.

    Args:
        text (str): User's speech.

    Returns:
        bool: Always True if text is not empty.
    """

    if not text:
        return False

    return True


def remove_wake_word(text):
    """
    Placeholder for future wake-word support.

    Currently returns the text unchanged.

    Args:
        text (str): User command.

    Returns:
        str: Original command.
    """

    if not text:
        return ""

    return text.strip()


# -------------------------------
# Testing
# -------------------------------

if __name__ == "__main__":

    while True:

        command = input("You: ").strip()

        if command.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if is_awake(command):
            print("Assistant is awake.")
            print("Processed Command:", remove_wake_word(command))