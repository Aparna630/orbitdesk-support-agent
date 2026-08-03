from retriever import Retriever
from models import LocalLLM


class ResponseGenerator:

    def __init__(self):
        self.retriever = Retriever()
        self.llm = LocalLLM()

    def answer(self, question):

        docs = self.retriever.search(question)

        context = ""

        for doc in docs:
            context += f"Source: {doc['source_id']}\n"
            context += doc["passage"]
            context += "\n\n"

        prompt = f"""
You are an OrbitDesk Support Assistant.

Answer using ONLY the text provided below.

Rules:
- Do not add facts.
- Do not invent steps.
- Do not contradict the documentation.
- Use 1-3 short sentences.
- If the answer is not present, say:
  "I cannot determine the answer from the supplied documentation."

DOCUMENTS:
{context}

QUESTION:
{question}

ANSWER:
"""

        answer = self.llm.generate(prompt)

        return answer.strip(), docs