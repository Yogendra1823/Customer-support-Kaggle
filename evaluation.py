# evaluation.py
"""
Simple evaluation script to compute draft_accept_rate and compare to ground truth labels.
"""
import json
from pathlib import Path

def evaluate(mcp_path="data/mcp_store.json"):
    path = Path(mcp_path)
    if not path.exists():
        print("No data found.")
        return
    data = json.loads(path.read_text())
    # placeholder: count final entries
    finals = [e for e in data if isinstance(e, dict) and e.get("event") == "final"]
    print("Tickets with final replies:", len(finals))
    # print a few
    for f in finals[:5]:
        t = f.get("ticket", {})
        print("-", t.get("id"), "| labels:", t.get("labels"))

if __name__ == "__main__":
    evaluate()
