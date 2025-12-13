import os

MODEL_NAME = "gpt-oss:120b-cloud"
DATA_STORAGE_PAIRS = [
    ("data_content", "./rag/storage_content"),
    ("data_typesense", "/rag/storage_typesense")
]

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_TIMEOUT = 300.0