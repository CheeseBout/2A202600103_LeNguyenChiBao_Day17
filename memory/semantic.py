"""
Semantic Memory — ChromaDB vector store.
"""

import datetime

import chromadb
from chromadb.config import Settings as ChromaSettings

from config.settings import CHROMA_DIR, trim_to_budget


class SemanticMemory:
    """ChromaDB-backed semantic search over domain knowledge."""

    def __init__(self, persist_dir: str = CHROMA_DIR):
        self.client = chromadb.Client(ChromaSettings(
            anonymized_telemetry=False,
            is_persistent=True,
            persist_directory=persist_dir,
        ))
        self.collection = self.client.get_or_create_collection(
            name="semantic_knowledge",
            metadata={"hnsw:space": "cosine"},
        )

    def add_knowledge(self, doc_id: str, text: str, metadata: dict | None = None):
        meta = metadata or {}
        meta["timestamp"] = datetime.datetime.now().isoformat()
        self.collection.upsert(
            ids=[doc_id],
            documents=[text],
            metadatas=[meta],
        )

    def query(self, query: str, k: int = 3) -> list[str]:
        if self.collection.count() == 0:
            return []
        results = self.collection.query(
            query_texts=[query],
            n_results=min(k, self.collection.count()),
        )
        return results["documents"][0] if results["documents"] else []

    def get_context(self, query: str, budget_tokens: int) -> str:
        hits = self.query(query, k=3)
        if not hits:
            return ""
        return trim_to_budget(
            "[Semantic Knowledge]\n" + "\n".join(f"- {h}" for h in hits),
            budget_tokens,
        )

    def clear(self):
        try:
            self.client.delete_collection("semantic_knowledge")
        except Exception:
            pass
        self.collection = self.client.get_or_create_collection(
            name="semantic_knowledge",
            metadata={"hnsw:space": "cosine"},
        )
