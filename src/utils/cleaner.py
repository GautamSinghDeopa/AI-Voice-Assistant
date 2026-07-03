def clean_command(command: str) -> str:
    command = command.lower()

    triggers = ["hey jarvis", "hey toto", "jarvis", "toto"]

    for t in triggers:
        command = command.replace(t, "")

    return command.strip()