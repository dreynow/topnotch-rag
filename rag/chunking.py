from typing import List
from llama_index.core.schema import Document
from llama_index.core.node_parser import SentenceSplitter


class Chunker:
    def __init__(
        self,
        chunk_size: int = 1024,
        chunk_overlap: int = 150
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.splitter = SentenceSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap
        )

    def chunk(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into smaller chunks (nodes).
        """
        nodes = self.splitter.get_nodes_from_documents(documents)

        for node in nodes:
            node.metadata.setdefault("chunk_size", self.chunk_size)

        return nodes
