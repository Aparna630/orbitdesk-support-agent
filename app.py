from graph import graph
import json

question = input("Ask a question: ")

result = graph.invoke(
    {
        "question": question,
        "answer": "",
        "documents": [],
        "verified": False,
        "reason": "",
        "retries": 0
    }
)

output = {
    "answer": result["answer"],
    "sources": [
        doc["source_id"]
        for doc in result["documents"]
    ],
    "verified": result["verified"],
    "reason": result["reason"]
}

print(json.dumps(output, indent=2))