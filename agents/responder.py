from utils.logger import setup_logger
import time

logger = setup_logger("ResponseAgent")

class ResponseAgent:
    def __init__(self, memory_bank, search_tool=None, code_tool=None):
        self.memory = memory_bank
        self.search = search_tool
        self.code = code_tool

    def run(self, ticket: dict, trace_id: str = None) -> str:
        logger.info(f"[{trace_id}] Generating response draft", extra={"trace_id": trace_id})
        
        category = ticket.get("labels", {}).get("category", "General")
        sentiment = ticket.get("sentiment", {}).get("emotion", "neutral")
        
        # Simulate Tool Usage for complex queries
        if "error" in ticket["sanitized_body"].lower() and self.search:
            self.search.run(f"Fix for {category} error")
            
        # Draft generation logic
        intro = f"Hello,\n\nThank you for contacting us regarding '{ticket['subject']}'."
        
        if sentiment == "frustration":
            intro += " I understand this is frustrating and I want to help resolve this immediately."
            
        body = "We have received your request."
        if category == "Technical Support":
            body = "I see you are facing a technical issue. Could you please provide your log files? I have prioritized this for our engineering team."
        elif category == "Billing":
            body = "I have forwarded this to our finance department to review your invoice."
            
        closing = "\n\nBest regards,\nAI Support Team"
        
        return f"{intro}\n\n{body}{closing}"
