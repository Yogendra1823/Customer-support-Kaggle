from utils.logger import setup_logger

logger = setup_logger("MemoryBank")

class SimpleMemoryBank:
    """
    Long-term memory storage with context compaction.
    """
    def __init__(self):
        self.memory = []

    def add_memory(self, content: str, tags: list = None):
        logger.info(f"Adding to long-term memory: {content[:30]}...")
        self.memory.append({"content": content, "tags": tags or []})

    def search(self, query: str) -> list:
        # Naive keyword search for demo
        results = [m for m in self.memory if any(q in m["content"].lower() for q in query.lower().split())]
        return results

    def compact_context(self) -> str:
        """
        Summarizes older memories to save context window.
        """
        if not self.memory:
            return ""
        return f"Summary of {len(self.memory)} past interactions."
