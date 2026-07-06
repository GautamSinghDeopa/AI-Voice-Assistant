"""
cleaner.py

Cleans and normalizes user voice commands.
"""

import re

# Wake words
WAKE_WORDS = (
    "hey jarvis",
    "jarvis",
    "hey toto",
    "toto",
)

# Common filler words
FILLER_WORDS = (
    "please",
    "could you",
    "can you",
    "would you",
)


def clean_command(command: str) -> str:
    """
    Clean and normalize a voice command.
    """

    if not command:
        return ""

    command = command.lower().strip()

    # Remove wake words
    for word in WAKE_WORDS:
        command = command.replace(word, "")

    # Remove filler words
    for word in FILLER_WORDS:
        command = command.replace(word, "")

    # Remove punctuation
    command = re.sub(r"[^\w\s]", "", command)

    # Remove extra spaces
    command = re.sub(r"\s+", " ", command)

    return command.strip()


# -----------------------
# Testing
# -----------------------

if __name__ == "__main__":

    while True:

        text = input("Command: ")

        if text.lower() == "exit":
            break

        print(clean_command(text))