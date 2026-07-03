import ollama

def ask_jarvis(prompt):
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": "You are Jarvis. Answer in one or two sentences only. Never use lists unless explicitly asked."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "num_predict": 80
        }
    )

    return response["message"]["content"]