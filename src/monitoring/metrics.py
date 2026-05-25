"""Prometheus custom metrics para observabilidade."""
from prometheus_client import Counter, Histogram, start_http_server

REQUEST_COUNT = Counter("agent_requests_total", "Total de requests ao agente", ["status"])
REQUEST_LATENCY = Histogram(
    "agent_request_latency_seconds",
    "Latência das requests",
    buckets=[0.1, 0.25, 0.5, 1.0, 2.5, 5.0],
)
GUARDRAIL_BLOCKS = Counter("guardrail_blocks_total", "Requests bloqueadas por guardrails")


def start_metrics_server(port: int = 9090):
    """Inicia servidor de métricas Prometheus."""
    start_http_server(port)
