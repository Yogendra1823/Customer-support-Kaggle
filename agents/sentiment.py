from utils.logger import setup_logger

logger = setup_logger("SentimentAgent")

class SentimentAgent:
    def __init__(self, tool):
        self.tool = tool

    def run(self, ticket: dict, trace_id: str = None) -> dict:
        logger.info(f"[{trace_id}] Analyzing sentiment", extra={"trace_id": trace_id})
        result = self.tool.analyze(ticket["sanitized_body"])
        return result
