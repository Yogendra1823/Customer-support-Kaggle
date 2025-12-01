from utils.logger import setup_logger

logger = setup_logger("SessionService")

class InMemorySessionService:
    """
    Manages session state for user interactions.
    """
    def __init__(self):
        self.sessions = {}

    def get_session(self, user_id: str) -> dict:
        if user_id not in self.sessions:
            logger.info(f"Creating new session for user: {user_id}")
            self.sessions[user_id] = {"history": [], "context": {}}
        return self.sessions[user_id]

    def update_session(self, user_id: str, data: dict):
        if user_id in self.sessions:
            self.sessions[user_id].update(data)
