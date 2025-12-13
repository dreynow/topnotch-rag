import os
import time
import gc
from llama_index.core import Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.readers.json import JSONReader
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.vector_stores.faiss import FaissVectorStore
import faiss

from .config import MODEL_NAME, DATA_STORAGE_PAIRS
from .cache import query_engine_cache
from .validation import validate_json

async def init_index():
    device = "cpu"
    print(f"***Using device: {device} (CPU)")

    Settings.llm = Ollama(
        model=MODEL_NAME,
        request_timeout=300.0,
        device=device,
        temperature=0.1,
        base_url="http://localhost:11434"
    )

    Settings.embed_model = HuggingFaceEmbedding(
        model_name="BAAI/bge-small-en-v1.5",
        device=device,
        embed_batch_size=32
    )

    Settings.chunk_size = 2048
    Settings.chunk_overlap = 200

    for data_dir, persist_dir in DATA_STORAGE_PAIRS:
        try:
            if not os.path.exists(persist_dir) or not os.path.exists(os.path.join(persist_dir, "docstore.json")):
                print(f"***Building new index for {data_dir}")
                start_time = time.time()
                documents = []

                for filename in os.listdir(data_dir):
                    if filename.startswith("."):
                        continue
                    filepath = os.path.join(data_dir, filename)
                    try:
                        if filename.endswith(".json"):
                            is_valid, _ = validate_json(filepath)
                            if not is_valid:
                                continue
                            reader = JSONReader()
                            new_docs = reader.load_data(input_file=filepath)
                        else:
                            reader = SimpleDirectoryReader(input_files=[filepath])
                            new_docs = reader.load_data()
                        for doc in new_docs:
                            doc.metadata.setdefault("file_name", filename)
                            doc.metadata.setdefault("page_label", "1")
                        documents.extend(new_docs)
                    except Exception as e:
                        print(f"⚠️ Error processing {filename}: {e}")
                        continue

                dimension = 384
                faiss_index = faiss.IndexFlatL2(dimension)
                vector_store = FaissVectorStore(faiss_index=faiss_index)
                index = VectorStoreIndex.from_documents(documents, vector_store=vector_store, show_progress=True)

                os.makedirs(persist_dir, exist_ok=True)
                index.storage_context.persist(persist_dir=persist_dir)
                print(f"***Index built for {data_dir} in {time.time() - start_time:.2f}s")

                del documents
                gc.collect()
            else:
                print(f"***Index exists for {data_dir}, skipping build")

            engine = query_engine_cache.get_engine(persist_dir)
            await engine.achat("System warmup query")

        except Exception as e:
            print(f"***Error initializing {persist_dir}: {e}")
            continue

    print("***All indexes initialized and ready")
