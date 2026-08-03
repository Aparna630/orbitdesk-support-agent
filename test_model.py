from models import LocalLLM

llm = LocalLLM()

question = "What is an API credential?"

answer = llm.generate(question)

print(answer)