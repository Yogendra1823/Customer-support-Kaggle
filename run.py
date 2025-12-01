# run.py
import json
import argparse
from agent_system import process_ticket
from utils.logger import setup_logger

logger = setup_logger("Main")

sample_ticket = {
    "id": "TICKET-001",
    "from": "customer@example.com",
    "subject": "App not working - urgent",
    "body": "The app crashes every time I upload a file. Please fix ASAP, this is urgent.",
    "created_at": "2025-11-30T10:00:00Z"
}

def main():
    parser = argparse.ArgumentParser(description="AutoFlow-CX Multi-Agent System")
    parser.add_argument("--ticket", type=str, help="Path to JSON ticket file")
    args = parser.parse_args()

    ticket_data = sample_ticket
    if args.ticket:
        try:
            with open(args.ticket, "r") as f:
                ticket_data = json.load(f)
        except Exception as e:
            logger.error(f"Could not read ticket file: {e}")
            return

    print("\n" + "="*50)
    print(" STARTING AUTOFLOW-CX AGENT SWARM")
    print("="*50 + "\n")

    result = process_ticket(ticket_data)

    print("\n" + "="*50)
    print(" FINAL OUTPUT")
    print("="*50)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
