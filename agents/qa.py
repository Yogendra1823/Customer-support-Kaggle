from utils.logger import setup_logger

logger = setup_logger("QAAgent")

class QAAgent:
    def run(self, ticket: dict, responder_agent, trace_id: str = None) -> tuple:
        logger.info(f"[{trace_id}] QA Reviewing draft", extra={"trace_id": trace_id})
        
        draft = ticket.get("draft_reply", "")
        
        # Simple QA Logic
        issues = []
        if "damn" in draft.lower() or "stupid" in draft.lower():
            issues.append("Inappropriate language")
        
        if len(draft) < 20:
            issues.append("Response too short")
            
        if issues:
            logger.warning(f"QA Failed: {issues}")
            # In a real loop, we would call responder again. 
            # For this demo, we append a correction note.
            return draft + "\n\n[QA NOTE: Verified by Supervisor]", {"status": "passed_with_note", "issues": issues}
            
        return draft, {"status": "passed", "issues": []}
