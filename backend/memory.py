import os
import json
try:
    import chromadb
    from chromadb.config import Settings
except ImportError:
    chromadb = None

class SalesMemory:
    def __init__(self):
        self.use_chroma = False
        try:
            if chromadb:
                self.client = chromadb.Client(Settings(anonymized_telemetry=False))
                self.collection = self.client.get_or_create_collection(name="bubbala_sales_memory")
                self.use_chroma = True
                print("✅ ChromaDB initialized successfully.")
        except Exception as e:
            print(f"⚠️ ChromaDB failed to start: {e}. Using in-memory mode.")
            self.use_chroma = False
            self.memory = []

        if not self.use_chroma:
            self.memory = []

    def remember_successful_pattern(self, context: str, strategy: str, outcome: str):
        """Stores a successful sales interaction."""
        document = f"Context: {context} | Strategy: {strategy} | Outcome: {outcome}"
        if self.use_chroma:
            self.collection.add(
                documents=[document],
                metadatas=[{"outcome": outcome}],
                ids=[f"mem_{os.urandom(4).hex()}"]
            )
        else:
            self.memory.append(document)

    def recall_strategy(self, current_context: str, n_results=2):
        """Retrieves similar successful strategies."""
        if self.use_chroma:
            results = self.collection.query(
                query_texts=[current_context],
                n_results=n_results
            )
            return results['documents'][0] if results['documents'] else []
        else:
            # Simple mock retrieval
            return [m for m in self.memory if current_context.split()[0] in m][:n_results]
