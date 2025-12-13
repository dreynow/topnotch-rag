# TopNotch RAG Chatbot

A modular Retrieval-Augmented Generation (RAG) chatbot built with **LlamaIndex**, **FAISS**, and **Ollama**, designed for local development, Docker, and Kubernetes deployment.

---

## Architecture Overview

```
chatbot/
├── main.py
├── Dockerfile
├── requirements.txt
├── data_content/
├── rag/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── index.py
│   ├── query.py
│   ├── db.py
│   └── utils.py
```

### Key Components

- **FAISS Vector Store** – fast similarity search
- **Ollama Cloud Model** – LLM inference
- **HuggingFace Embeddings** – document embeddings
- **SQLite Chat Memory** – persistent conversation memory
- **Async CLI** – non-blocking chat loop

---

## Requirements

- Python 3.10+
- Ollama running locally or remotely
- Docker (optional)
- Kubernetes (optional)

---

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Running the App (CLI)

```bash
python main.py
```

You should see:

```
🤖 Chatbot ready! Type 'exit' to quit.
```

---

## Testing Memory

Example conversation:

```
You: My name is Dare
Bot: Nice to meet you Dare

You: What is my name?
Bot: Your name is Dare
```

Memory is stored in `chat_memory.db` using SQLite.

---

## Data Indexing

Place documents inside:

```
data_content/
```

Indexes are persisted to:

```
storage_content/
storage_typesense/
```

Indexes rebuild automatically if storage is missing.

---

## Docker Usage

```bash
docker build -t topnotch-rag .
docker run -it --rm -p 8000:8000 topnotch-rag
```

---

## Kubernetes (High Level)

- Build & push image to registry
- Create Deployment + PVC
- Mount `/rag/storage_*` and `/rag/chat_memory.db`

---

## GitHub Notes

- ❌ Do NOT commit large datasets
- ✅ Commit sample docs only
- ❌ Ignore `storage_*` and `*.db`

Recommended `.gitignore`:

```
venv/
__pycache__/
storage_*/
*.db
.env
```

---

## Roadmap

- Streaming responses
- FastAPI HTTP API
- Web UI
- Redis / Postgres memory backend
- Multi-user sessions

---

## License

MIT
