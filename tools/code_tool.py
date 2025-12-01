from utils.logger import setup_logger

logger = setup_logger("CodeTool")

class CodeExecutionTool:
    """
    Simulates a safe code execution sandbox.
    """
    def __init__(self):
        pass

    def run(self, code: str, language: str = "python") -> str:
        logger.info(f"Executing {language} code: {code[:50]}...")
        # DANGER: In a real app, use a sandbox like E2B or Docker.
        # For this capstone demo, we will just return a mock success message 
        # or safely eval simple math if needed, but let's stick to mock for safety.
        
        return f"Execution Result: [Success] (Simulated output for {language} code)"
