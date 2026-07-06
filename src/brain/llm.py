"""
llm.py

Handles all communication with the local Ollama model.
"""

import ollama

# ----------------------------------------
# Configuration
# ----------------------------------------

MODEL_NAME = "llama3.2:3b"

SYSTEM_PROMPT = """
You are Jarvis, an intelligent AI assistant.

Rules:
- Be concise.
- Give direct answers.
- Avoid unnecessary conversation.
- Keep replies under 5 lines unless asked for details.
- Answer professionally.
- If you don't know something, say so.
"""

# Store conversation history
conversation = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


# ----------------------------------------
# Ask Jarvis
# ----------------------------------------

def ask_jarvis(prompt: str) -> str:
    """
    Send a prompt to Ollama and return the response.
    """

    global conversation

    if not prompt:
        return ""

    conversation.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    try:

        response = ollama.chat(
            model=MODEL_NAME,
            messages=conversation
        )

        answer = response["message"]["content"].strip()

        conversation.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        # Keep only recent conversation
        if len(conversation) > 20:
            conversation = [conversation[0]] + conversation[-19:]

        return answer

    except ollama.ResponseError as e:
        return f"Ollama Error: {e}"

    except ConnectionError:
        return "Ollama is not running."

    except Exception as e:
        return f"AI Error: {e}"


# ----------------------------------------
# Testing
# ----------------------------------------

if __name__ == "__main__":

    print("Jarvis AI Ready\n")

    while True:

        user = input("You: ")

        if user.lower() in {"exit", "quit"}:
            break

        print("Jarvis:", ask_jarvis(user))