import ollama

SYSTEM_PROMPT = """
You are Jarvis, a strict AI assistant.

RULES:
- Do NOT act like a chatbot
- Do NOT give conversational suggestions like "you can type quit"
- Do NOT ask follow-up questions unless necessary
- Be short and direct (max 4-5 lines)
- If user says exit/stop/quit → just acknowledge briefly
- Never roleplay emotions or drama
"""

def ask_jarvis(prompt):
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]