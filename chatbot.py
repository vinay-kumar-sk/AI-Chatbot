import ollama

MODEL = "llama3.2"

def get_response(messages):
    try:
        response = ollama.chat(
            model=MODEL,
            messages=messages
        )
        return response["message"]["content"]

    except Exception as e:
        return f"❌ Error: {str(e)}"