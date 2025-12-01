# agent_system.py
"""
Orchestrator entrypoints for the multi-agent Customer Support system.
"""
from dotenv import load_dotenv
load_dotenv()

import time
import uuid
from agents.classifier import ClassificationAgent
from agents.intake import IntakeAgent
from agents.sentiment import SentimentAgent
from agents.responder import ResponseAgent
from agents.qa import QAAgent
from agents.summarizer import SummarizerAgent
from tools.mcp import MCPTool
from tools.sentiment_tool import SentimentTool
from tools.search_tool import SearchTool
from tools.code_tool import CodeExecutionTool
from memory.session import InMemorySessionService
from memory.longterm import SimpleMemoryBank
from observability.metrics import Metrics
from utils.logger import setup_logger

logger = setup_logger("Orchestrator")

# Create tools & memory
mcp = MCPTool(storage_path="data/mcp_store.json")
sentiment_tool = SentimentTool()
search_tool = SearchTool()
code_tool = CodeExecutionTool()
session_service = InMemorySessionService()
memory_bank = SimpleMemoryBank()
metrics = Metrics()

# Instantiate agents
intake = IntakeAgent(mcp, session_service)
classifier = ClassificationAgent()
sentiment = SentimentAgent(sentiment_tool)
responder = ResponseAgent(memory_bank, search_tool, code_tool)
qa = QAAgent()
summarizer = SummarizerAgent()

def process_ticket(raw_ticket: dict):
    trace_id = str(uuid.uuid4())
    start = time.time()
    logger.info(f"[{trace_id}] Starting ticket processing")

    # Intake
    ticket = intake.run(raw_ticket, trace_id=trace_id)
    
    # Parallel step (simulated sequentially here)
    labels = classifier.run(ticket, trace_id=trace_id)
    senti = sentiment.run(ticket, trace_id=trace_id)
    ticket.update({"labels": labels, "sentiment": senti})
    
    # Persist intermediate
    mcp.save({ "event": "intermediate", "ticket": ticket, "trace_id": trace_id })
    
    # Generate draft reply with LLM
    draft = responder.run(ticket, trace_id=trace_id)
    ticket["draft_reply"] = draft
    
    # QA loop
    final_reply, qa_meta = qa.run(ticket, responder, trace_id=trace_id)
    ticket["final_reply"] = final_reply
    ticket["qa_meta"] = qa_meta
    
    # Summarize
    summary = summarizer.run(ticket, trace_id=trace_id)
    ticket["summary"] = summary
    
    # Persist final
    mcp.save({ "event": "final", "ticket": ticket, "trace_id": trace_id })
    
    duration = time.time() - start
    metrics.observe_ticket(duration, urgent=(labels.get("urgency") == "High"))
    logger.info(f"[{trace_id}] Finished processing in {duration:.2f}s")
    
    return ticket
