from retriever import Retriever

retriever = Retriever()

results = retriever.search(
    "Can a Viewer create API credentials?"
)

for result in results:
    print("=" * 60)
    print(result["source"])
    print(result["content"][:500])