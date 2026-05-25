"""Tools customizadas para o agente ReAct (≥ 3 obrigatório)."""
import json
import logging

from langchain.tools import Tool

logger = logging.getLogger(__name__)


def search_knowledge_base(query: str) -> str:
    """Busca na base de conhecimento vetorial (RAG)."""
    from src.agent.rag_pipeline import retrieve_context

    docs = retrieve_context(query)
    return "\n".join(docs) if docs else "Nenhum documento relevante encontrado."


def get_model_metrics(model_name: str) -> str:
    """Consulta métricas do modelo no MLflow."""
    import mlflow

    client = mlflow.tracking.MlflowClient()
    try:
        versions = client.get_latest_versions(model_name)
        if not versions:
            return f"Modelo '{model_name}' não encontrado no registry."
        v = versions[0]
        run = client.get_run(v.run_id)
        return json.dumps(run.data.metrics, indent=2)
    except Exception as e:
        logger.error("Erro ao consultar MLflow: %s", e)
        return f"Erro: {e}"


def calculate_risk_score(data_json: str) -> str:
    """Calcula score de risco baseado em features do cliente."""
    try:
        data = json.loads(data_json)
        # Placeholder — substituir pela lógica real do domínio
        score = sum(data.values()) / len(data) if data else 0.0
        risk_level = "high" if score > 0.7 else "medium" if score > 0.4 else "low"
        return json.dumps({"score": round(score, 4), "risk_level": risk_level})
    except Exception as e:
        return f"Erro ao calcular risco: {e}"


def get_tools() -> list[Tool]:
    """Retorna lista de tools para o agente."""
    return [
        Tool(
            name="search_knowledge_base",
            func=search_knowledge_base,
            description="Busca informações na base de conhecimento. Input: query em texto.",
        ),
        Tool(
            name="get_model_metrics",
            func=get_model_metrics,
            description="Consulta métricas de um modelo no MLflow. Input: nome do modelo.",
        ),
        Tool(
            name="calculate_risk_score",
            func=calculate_risk_score,
            description="Calcula score de risco. Input: JSON com features numéricas.",
        ),
    ]
