from utils.logger import setup_logger

logger = setup_logger("SummarizerAgent")

class SummarizerAgent:
    def run(self, ticket: dict, trace_id: str = None) -> str:
        logger.info(f"[{trace_id}] Summarizing ticket", extra={"trace_id": trace_id})
        
        return f"Ticket {ticket['id']} ({ticket.get('labels', {}).get('category')}) was resolved. Customer sentiment: {ticket.get('sentiment', {}).get('emotion')}."
