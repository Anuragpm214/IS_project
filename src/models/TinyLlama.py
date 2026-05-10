import ollama

class TinyLlama:
    def __init__(self, config=None):
        self.model_name = "tinyllama"

    def query(self, prompt):

        response = ollama.chat(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response['message']['content']
