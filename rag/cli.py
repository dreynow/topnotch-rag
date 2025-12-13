# rag/cli.py
import asyncio
from .indexer import init_index
from .query import query_documents_cli

async def main():
    # Initialize all FAISS indexes
    await init_index()
    print("🤖 Chatbot ready! Type 'exit' to quit.\n")

    while True:
        question = input("You: ")
        if question.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        # Get response (memory is handled inside query.py)
        response = await query_documents_cli(question)
        print(f"Bot: {response}\n")
