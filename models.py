import ollama


class LocalLLM:
    def __init__(self):
        self.model = "tinyllama"

    def generate(self, prompt):
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]