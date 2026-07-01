def is_awake(text):
    if not text:
        return False

    text = text.lower().strip()

    wake_word = "hey toto"  # Keeping the previous wake word

    return wake_word in text