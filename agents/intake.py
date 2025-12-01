from utils.logger import setup_logger
import re

logger = setup_logger("IntakeAgent")

class IntakeAgent:
    def __init__(self, mcp_tool, session_service):
        self.mcp = mcp_tool
        self.sessions = session_service

    def run(self, raw_ticket: dict, trace_id: str = None) -> dict:
        logger.info(f"[{trace_id}] Processing new ticket intake", extra={"trace_id": trace_id})
        
        # 1. Sanitize PII (Simple regex for email/phone)
        sanitized_body = self._redact_pii(raw_ticket.get("body", ""))
        
        # 2. Structure Data
        ticket = {
            "id": raw_ticket.get("id"),
            "customer_id": raw_ticket.get("from"),
            "raw_body": raw_ticket.get("body"),
            "sanitized_body": sanitized_body,
            "subject": raw_ticket.get("subject"),
            "timestamp": raw_ticket.get("created_at"),
            "status": "new",
            "trace_id": trace_id
        }
        
        # 3. Initialize Session
        self.sessions.get_session(ticket["customer_id"])
        
        return ticket

    def _redact_pii(self, text: str) -> str:
        # Simple redaction for demo
        text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '[EMAIL_REDACTED]', text)
        text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE_REDACTED]', text)
        return text
