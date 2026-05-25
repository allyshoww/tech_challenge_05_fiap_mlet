"""A/B test de prompts — compara configurações do agente."""
import json
import logging

from src.agent.react_agent import create_datathon_agent
from src.agent.tools import get_tools

logger = logging.getLogger(__name__)

PROMPT_VARIANTS = {
    "concise": "Responda de forma direta e concisa.",
    "detailed": "Responda de forma detalhada com exemplos.",
    "structured": "Responda em formato estruturado com tópicos.",
}


def run_ab_test(queries: list[str], variants: dict[str, str] | None = None) -> dict:
    """Executa A/B test com diferentes prompts.

    Args:
        queries: Lista de queries para testar.
        variants: Dict de variantes {nome: system_prompt}.

    Returns:
        Resultados por variante.
    """
    variants = variants or PROMPT_VARIANTS
    results = {}

    for name, system_prompt in variants.items():
        agent = create_datathon_agent(tools=get_tools())
        variant_results = []
        for q in queries:
            try:
                resp = agent.invoke({"input": f"{system_prompt}\n\n{q}"})
                variant_results.append({"query": q, "answer": resp.get("output", "")})
            except Exception as e:
                variant_results.append({"query": q, "error": str(e)})
        results[name] = variant_results

    logger.info("A/B test concluído: %d variantes, %d queries", len(variants), len(queries))
    return results
