import time
import uuid
import random
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt
from rich.layout import Layout
from rich.live import Live
from rich.table import Table
from rich.text import Text
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from agent_system import process_ticket

console = Console()

def boot_sequence():
    """Simulates a sci-fi system boot."""
    console.clear()
    
    # 1. System Check
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console,
        transient=True
    ) as progress:
        task1 = progress.add_task("[cyan]Initializing Core Systems...", total=100)
        task2 = progress.add_task("[green]Loading Agent Neural Nets...", total=100)
        task3 = progress.add_task("[magenta]Connecting to Knowledge Base...", total=100)

        while not progress.finished:
            progress.update(task1, advance=random.uniform(1, 5))
            if progress.tasks[0].completed > 30:
                progress.update(task2, advance=random.uniform(0.5, 3))
            if progress.tasks[1].completed > 50:
                progress.update(task3, advance=random.uniform(2, 6))
            time.sleep(0.05)
            
    console.print("[bold green]✔ SYSTEM ONLINE[/bold green]")
    time.sleep(0.5)
    console.clear()

def generate_dashboard(status_text, logs):
    """Creates the dashboard layout."""
    layout = Layout()
    
    # Header
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="main", ratio=1)
    )
    
    layout["header"].update(Panel(
        Text("AutoFlow-CX | ENTERPRISE AGENT SWARM | v1.0.0", justify="center", style="bold white on blue"),
        style="blue"
    ))
    
    # Main: Split into Status (Left) and Logs (Right)
    layout["main"].split_row(
        Layout(name="status", ratio=1),
        Layout(name="logs", ratio=1)
    )
    
    # Status Panel
    status_panel = Panel(
        Text(status_text, justify="center", style="bold cyan"),
        title="[bold yellow]Current Activity[/bold yellow]",
        border_style="yellow"
    )
    layout["status"].update(status_panel)
    
    # Logs Panel
    log_text = "\n".join(logs[-10:]) # Show last 10 logs
    logs_panel = Panel(
        Text(log_text, style="dim green"),
        title="[bold green]System Logs[/bold green]",
        border_style="green"
    )
    layout["logs"].update(logs_panel)
    
    return layout

def stream_text(text: str, speed: float = 0.01):
    """Simulates streaming token generation."""
    for char in text:
        console.print(char, end="", style="bold white")
        time.sleep(speed)
    console.print()

def main():
    boot_sequence()
    
    console.print(Panel.fit(
        "[bold cyan]Welcome, Administrator.[/bold cyan]\n"
        "The Swarm is ready. Waiting for input.",
        border_style="cyan"
    ))

    while True:
        console.print("\n[bold white]Enter Ticket Details (or 'exit'):[/bold white]")
        subject = Prompt.ask("[bold cyan]Subject[/bold cyan]")
        if subject.lower() == 'exit':
            break
            
        body = Prompt.ask("[bold cyan]Message Body[/bold cyan]")
        if body.lower() == 'exit':
            break

        ticket_data = {
            "id": f"TICKET-{uuid.uuid4().hex[:6].upper()}",
            "from": "interactive_user@example.com",
            "subject": subject,
            "body": body,
            "created_at": "2025-12-01T12:00:00Z"
        }

        logs = []
        logs.append(f"[{time.strftime('%H:%M:%S')}] Ticket received: {ticket_data['id']}")
        
        # Live Dashboard Loop
        with Live(generate_dashboard("Initializing...", logs), refresh_per_second=4, screen=True) as live:
            
            # Intake
            logs.append(f"[{time.strftime('%H:%M:%S')}] Intake Agent: Sanitizing PII...")
            live.update(generate_dashboard("Intake Agent: Processing...", logs))
            time.sleep(1.0)
            
            # Classification
            logs.append(f"[{time.strftime('%H:%M:%S')}] Classifier: Analyzing Intent...")
            live.update(generate_dashboard("Classification Agent: Analyzing...", logs))
            time.sleep(1.2)
            
            # Sentiment
            logs.append(f"[{time.strftime('%H:%M:%S')}] Sentiment: Detecting Emotions...")
            live.update(generate_dashboard("Sentiment Agent: Reading...", logs))
            time.sleep(0.8)
            
            # Response
            logs.append(f"[{time.strftime('%H:%M:%S')}] Responder: Drafting Reply...")
            live.update(generate_dashboard("Response Agent: Writing...", logs))
            
            # Actual Processing
            result = process_ticket(ticket_data)
            logs.append(f"[{time.strftime('%H:%M:%S')}] Tools: SearchTool queried.")
            time.sleep(1.0)
            
            # QA
            logs.append(f"[{time.strftime('%H:%M:%S')}] QA Agent: Reviewing Draft...")
            live.update(generate_dashboard("QA Agent: Verifying...", logs))
            time.sleep(1.0)
            
            logs.append(f"[{time.strftime('%H:%M:%S')}] Summarizer: Finalizing...")
            live.update(generate_dashboard("Summarizer Agent: Compressing...", logs))
            time.sleep(0.5)
            
            logs.append(f"[{time.strftime('%H:%M:%S')}] DONE. Ticket Resolved.")
            live.update(generate_dashboard("COMPLETE", logs))
            time.sleep(0.5)

        # Show Result
        console.clear()
        console.print(Panel(
            f"[bold]Ticket ID:[/bold] {result['id']}\n"
            f"[bold]Category:[/bold] {result['labels']['category']}\n"
            f"[bold]Sentiment:[/bold] {result['sentiment']['emotion'].upper()}",
            title="[bold blue]Ticket Analysis[/bold blue]",
            border_style="blue"
        ))
        
        console.print("\n[bold green]Generated Response:[/bold green]")
        stream_text(result['final_reply'])
        console.print("\n" + "-"*30 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[bold red]System shutting down...[/bold red]")
