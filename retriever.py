import os
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class Retriever:
    def __init__(self):
        print("Loading embedding model...")

        # Load Hugging Face embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.documents = []
        self.metadata = []

        self.load_knowledge_base()
        self.load_resolved_cases()

        self.create_index()

    def load_knowledge_base(self):
        kb_folder = "knowledge_base"

        for filename in os.listdir(kb_folder):
            if filename.endswith(".md"):
                path = os.path.join(kb_folder, filename)

                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

                self.documents.append(text)

                self.metadata.append({
                    "source": filename
                })

    def load_resolved_cases(self):
        with open("resolved_cases.json", "r", encoding="utf-8") as f:
            cases = json.load(f)["cases"]

        for case in cases:
            text = json.dumps(case, indent=2)

            self.documents.append(text)

            self.metadata.append({
                "source": case["case_id"]
            })

    def create_index(self):
        print("Creating embeddings...")

        embeddings = self.model.encode(self.documents)

        embeddings = np.array(embeddings).astype("float32")

        self.index = faiss.IndexFlatL2(
            embeddings.shape[1]
        )

        self.index.add(embeddings)

        print("Index created.")

    def search(self, question, k=3):

        query_embedding = self.model.encode([question])

        query_embedding = np.array(query_embedding).astype("float32")

        distances, indices = self.index.search(
            query_embedding,
            k
        )

        results = []

        for idx in indices[0]:

            results.append({
    "source_id": self.metadata[idx]["source"],
    "passage": self.documents[idx][:400],
    "content": self.documents[idx]
})

        return results