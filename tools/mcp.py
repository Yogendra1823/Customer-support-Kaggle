import json
import os
from utils.logger import setup_logger

logger = setup_logger("MCPTool")

class MCPTool:
    """
    Model Context Protocol (MCP) Tool for persisting ticket state.
    """
    def __init__(self, storage_path: str = "data/mcp_store.json"):
        self.storage_path = storage_path
        os.makedirs(os.path.dirname(storage_path), exist_ok=True)
        if not os.path.exists(storage_path):
            with open(storage_path, "w") as f:
                json.dump([], f)

    def save(self, data: dict):
        logger.info(f"Persisting event: {data.get('event')}")
        try:
            with open(self.storage_path, "r") as f:
                store = json.load(f)
            store.append(data)
            with open(self.storage_path, "w") as f:
                json.dump(store, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save to MCP: {e}")

    def read_all(self):
        with open(self.storage_path, "r") as f:
            return json.load(f)
