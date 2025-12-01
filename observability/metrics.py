# observability/metrics.py
class Metrics:
    def __init__(self):
        self.tickets_processed = 0
        self.total_latency = 0.0
        self.urgent_count = 0

    def observe_ticket(self, latency_sec, urgent=False):
        self.tickets_processed += 1
        self.total_latency += latency_sec
        if urgent:
            self.urgent_count += 1

    def report(self):
        avg_lat = self.total_latency / max(1, self.tickets_processed)
        return {"processed": self.tickets_processed, "avg_latency_s": avg_lat, "urgent": self.urgent_count}
