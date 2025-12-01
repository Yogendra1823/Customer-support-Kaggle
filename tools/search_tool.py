from utils.logger import setup_logger

logger = setup_logger("SearchTool")

class SearchTool:
    """
    Simulates a Google Search tool. 
    In a real production env, this would use the Custom Search JSON API.
    """
    def __init__(self):
        pass

    def run(self, query: str, num_results: int = 3) -> list:
        logger.info(f"Searching for: {query}")
        # Simulated results for demonstration
        results = [
            {
                "title": f"Result for {query} - Official Docs",
                "link": "https://example.com/docs",
                "snippet": f"This is an official documentation page relevant to {query}."
            },
            {
                "title": f"Community Forum - {query}",
                "link": "https://example.com/forum",
                "snippet": f"Users discussing solutions for {query}."
            }
        ]
        return results[:num_results]
