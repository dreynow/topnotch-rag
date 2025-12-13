from typing import Dict, Any
from llama_index.core import StorageContext, load_index_from_storage
from llama_index.vector_stores.faiss import FaissVectorStore
import faiss

class QueryEngineCache:
    def __init__(self):
        self.cache: Dict[str, Any] = {}
        self.faiss_config = {"nprobe": 16, "use_gpu": False}

    def get_engine(self, persist_dir: str, similarity_top_k: int = 1):
        cache_key = f"{persist_dir}_{similarity_top_k}"
        if cache_key not in self.cache:
            storage_context = StorageContext.from_defaults(persist_dir=persist_dir)
            index = load_index_from_storage(storage_context)

            if hasattr(index, "vector_store") and hasattr(index.vector_store, "faiss_index"):
                faiss.ParameterSpace().set_index_parameter(
                    index.vector_store.faiss_index, "nprobe", self.faiss_config["nprobe"]
                )

            self.cache[cache_key] = index.as_chat_engine(
                similarity_top_k=similarity_top_k,
                response_mode="compact",
                use_async=True
            )
        return self.cache[cache_key]

# Global cache instance
query_engine_cache = QueryEngineCache()
