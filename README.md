# OrbitDesk Support Agent

## Overview

This project implements an AI-powered support agent for OrbitDesk using Retrieval-Augmented Generation (RAG).

The agent:
- Retrieves relevant information from the OrbitDesk knowledge base and resolved support cases.
- Generates answers using a local LLM (TinyLlama via Ollama).
- Verifies generated responses against retrieved evidence.
- Returns structured JSON responses with supporting sources.

---

## Architecture

```text
User Question
      ↓
Retriever (FAISS + SentenceTransformers)
      ↓
Relevant Documents
      ↓
Generator (TinyLlama via Ollama)
      ↓
Verifier
      ↓
JSON Output
```

### Components

#### Retriever
- Uses SentenceTransformers (`all-MiniLM-L6-v2`)
- Creates vector embeddings
- Stores embeddings in FAISS
- Retrieves top-k relevant documents

#### Generator
- Uses TinyLlama through Ollama
- Generates answers using retrieved context
- Restricts responses to supplied documentation

#### Verifier
- Checks that:
  - An answer exists
  - Supporting documents exist
  - Answer is supported by retrieved evidence

#### LangGraph Workflow

```text
Generate Answer
      ↓
Verify Answer
      ↓
Return Result
```

---

## Project Structure

```text
orbitdesk-support-agent/
│
├── app.py
├── graph.py
├── generator.py
├── retriever.py
├── verifier.py
├── models.py
├── resolved_cases.json
├── knowledge_base/
│   ├── *.md
│
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Install Ollama

Download and install Ollama.

Pull TinyLlama:

```bash
ollama pull tinyllama
```

Verify installation:

```bash
ollama run tinyllama
```

---

## Running the Application

```bash
python app.py
```

Example:

```text
Ask a question:
Can a Viewer create API credentials?
```

---

## Example Output

```json
{
  "answer": "Viewers cannot create API credentials. Only Owners and Admins can create or revoke API credentials.",
  "sources": [
    "05_api_credentials.md",
    "CASE-1058",
    "02_roles_and_permissions.md"
  ],
  "verified": true,
  "reason": "Answer supported by retrieved evidence"
}
```

---

## Technologies Used

- Python
- LangGraph
- FAISS
- SentenceTransformers
- Ollama
- TinyLlama

---

## Limitations

- Uses a lightweight local LLM (TinyLlama).
- Responses may occasionally contain unsupported details.
- Verification logic is rule-based and can be improved.
- Retrieval quality depends on the provided knowledge base.

---

## Future Improvements

- Stronger answer verification.
- Better confidence scoring.
- Human escalation workflow.
- Improved grounding and prompt engineering.
- More robust output validation.

---

## Author

Developed as part of the OrbitDesk Support Agent assignment.