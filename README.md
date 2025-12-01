# AutoFlow-CX: Enterprise AI Customer Support System

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Status](https://img.shields.io/badge/status-Capstone%20Ready-green)

**AutoFlow-CX** is an enterprise-grade Multi-Agent System designed to revolutionize customer support. It replaces manual ticket triage with a squad of specialized AI agents that classify, analyze sentiment, draft responses, and QA their own work in real-time.

---

## 🚀 Problem & Solution

**The Problem**: Customer support is slow, inconsistent, and expensive. Humans waste 40% of their time tagging tickets instead of solving them.
**The Solution**: A "Swarm" of 5+ specialized AI agents that handle the entire lifecycle of a support ticket instantly.

## 🏗 Architecture

```mermaid
graph TD
    User[Customer Ticket] --> Intake[Intake Agent]
    Intake --> Router[Classification Agent]
    Intake --> Empath[Sentiment Agent]
    Router --> Writer[Response Agent]
    Empath --> Writer
    Writer --> QA[QA Agent]
    QA -- Approved --> Scribe[Summarizer Agent]
    QA -- Rejected --> Writer
    Scribe --> CRM[Final Output]
```

### Agents
1.  **Intake Agent**: Sanitizes PII and structures data.
2.  **Classification Agent**: Determines intent (Billing, Tech, Feature) and urgency.
3.  **Sentiment Agent**: Detects emotion (Frustrated, Happy) to adjust tone.
4.  **Response Agent**: Drafts the reply using RAG and Tools (Search, Code).
5.  **QA Agent**: Reviews drafts for policy and tone compliance.
6.  **Summarizer Agent**: Creates concise summaries for CRM records.

## 🛠 Tools & Tech Stack

*   **Python 3.9+**
*   **Google Gemini 2 Flash/Pro** (LLM Backbone)
*   **Tools**:
    *   `SearchTool`: For looking up documentation.
    *   `CodeExecutionTool`: For safe code analysis.
    *   `SentimentTool`: For emotional analysis.
    *   `MCPTool`: Model Context Protocol for state persistence.
*   **Observability**: Structured JSON logging and Metrics.

## 🏃 How to Run

### Prerequisites
*   Python 3.9+
*   Google Cloud Project with Gemini API enabled.

### Setup
1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up environment variables:
    ```bash
    cp .env.example .env
    # Edit .env with your GOOGLE_API_KEY
    ```

### Running Locally
Run the **Web Interface** (Streamlit):
```bash
streamlit run app.py
```

Run the interactive CLI:
```bash
python interactive_run.py
```

Run the default sample ticket (headless):
```bash
python run.py
```

Run with a custom ticket file:
```bash
python run.py --ticket my_ticket.json
```

## 📂 Project Structure

*   `agents/`: Source code for all agents.
*   `tools/`: Custom tools (Search, Sentiment, MCP).
*   `memory/`: Session and Long-term memory modules.
*   `agent_system.py`: Main orchestrator.
*   `run.py`: CLI entry point.

## 🔮 Future Improvements
*   **Voice Support**: Integrate Audio-to-Text for phone support.
*   **Human-in-the-loop**: Dashboard for agents to request human help for low-confidence tickets.
