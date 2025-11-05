import google.generativeai as genai

class GeminiService:
    def __init__(self):
        self.model = genai.GenerativeModel("gemini-pro")

    def generate_answer(self, context: str, question: str):
        prompt = f"""
        You are a helpful clinic assistant. 
        Use the context to answer accurately and don't make up facts.

        Context:
        {context}

        Question:
        {question}

        Answer based only on context:
        """
        response = self.model.generate_content(prompt)
        return response.text.strip()
