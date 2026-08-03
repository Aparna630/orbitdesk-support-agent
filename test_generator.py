from generator import ResponseGenerator

bot = ResponseGenerator()

question = "Can a Viewer create API credentials?"

answer, sources = bot.answer(question)

print("\nANSWER:\n")
print(answer)

print("\nSOURCES:\n")
print(sources)