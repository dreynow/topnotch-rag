from .cache import query_engine_cache
from .utils import format_response
from .db import SQLiteMemory

# Global SQLite memory instance
chat_memory = SQLiteMemory(db_path="./chat_memory.db", max_history=50)

async def query_documents_cli(question: str, tab: str = "content", similarity_top_k: int = 1):
    try:
        print(f"**Answering Question: {question}")
        persist_dir = f"./storage_{tab}"
        query_engine = query_engine_cache.get_engine(
            persist_dir, similarity_top_k=min(similarity_top_k, 5)
        )

        # Prepend memory context
        context = chat_memory.get_context()
        prompt = f"{context}\nYou: {question}" if context else question

        local_response = await query_engine.achat(prompt)
        formatted_response = format_response(local_response.response)

        # Save to SQLite memory
        chat_memory.add(question, formatted_response)

        return formatted_response
    except Exception as e:
        return f"⚠️ Error: {str(e)}"
