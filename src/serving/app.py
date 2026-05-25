"""FastAPI endpoint para serving do agente."""
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.agent.react_agent import create_datathon_agent
from src.agent.tools import get_tools
from src.security.guardrails import InputGuardrail, OutputGuardrail

logger = logging.getLogger(__name__)
app = FastAPI(title="Datathon Fase 05 API", version="0.1.0")

input_guard = InputGuardrail()
output_guard = OutputGuardrail()
agent = None


def get_agent():
    global agent
    if agent is None:
        agent = create_datathon_agent(tools=get_tools())
    return agent


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    answer: str
    blocked: bool = False


@app.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    """Endpoint principal: recebe query, aplica guardrails, retorna resposta."""
    is_valid, reason = input_guard.validate(request.query)
    if not is_valid:
        raise HTTPException(status_code=400, detail=reason)

    try:
        result = get_agent().invoke({"input": request.query})
        answer = result.get("output", "")
    except Exception as e:
        logger.error("Erro no agente: %s", e)
        raise HTTPException(status_code=500, detail="Erro interno do agente.")

    sanitized = output_guard.sanitize(answer)
    return QueryResponse(answer=sanitized)


@app.get("/health")
async def health():
    return {"status": "ok"}
