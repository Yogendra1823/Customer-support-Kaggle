from utils.logger import setup_logger

logger = setup_logger("ClassificationAgent")

class ClassificationAgent:
    def run(self, ticket: dict, trace_id: str = None) -> dict:
        logger.info(f"[{trace_id}] Classifying ticket {ticket['id']}", extra={"trace_id": trace_id})
        
        text = ticket["sanitized_body"].lower() + " " + ticket["subject"].lower()
        
        # Rule-based classification (Simulating LLM decision)
        category = "General Inquiry"
        urgency = "Low"
        confidence = 0.7
        
        if "urgent" in text or "asap" in text or "crash" in text:
            urgency = "High"
            confidence = 0.95
        
        if "billing" in text or "invoice" in text:
            category = "Billing"
        elif "bug" in text or "error" in text or "fail" in text:
            category = "Technical Support"
        elif "feature" in text or "add" in text:
            category = "Feature Request"
            
        return {
            "category": category,
            "urgency": urgency,
            "confidence": confidence
        }
