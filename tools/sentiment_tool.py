from utils.logger import setup_logger
import random

logger = setup_logger("SentimentTool")

class SentimentTool:
    """
    Analyzes text sentiment.
    """
    def analyze(self, text: str) -> dict:
        logger.info(f"Analyzing sentiment for text length: {len(text)}")
        
        # Simple keyword-based simulation for the demo
        text_lower = text.lower()
        if any(w in text_lower for w in ["urgent", "asap", "broken", "fail", "crash"]):
            return {"score": -0.8, "label": "NEGATIVE", "emotion": "frustration"}
        elif any(w in text_lower for w in ["thanks", "good", "great", "love"]):
            return {"score": 0.8, "label": "POSITIVE", "emotion": "gratitude"}
        
        return {"score": 0.0, "label": "NEUTRAL", "emotion": "neutral"}
