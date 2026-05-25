"""LLM-as-judge: avaliação com ≥ 3 critérios."""
import json
import logging

from langchain_openai import ChatOpenAI

logger = logging.getLogger(__name__)

JUDGE_PROMPT = """Avalie a resposta abaixo em 3 critérios (nota 1-5):
1. Relevância: A resposta é relevante para a pergunta?
2. Completude: A resposta cobre todos os aspectos importantes?
3. Precisão de negócio: A resposta é precisa no contexto financeiro/domínio?

Pergunta: {question}
Resposta: {answer}
Contexto esperado: {ground_truth}

Responda APENAS em JSON: {{"relevancia": X, "completude": X, "precisao_negocio": X, "justificativa": "..."}}"""


def judge_response(
    question: str, answer: str, ground_truth: str, model: str = "gpt-4o-mini"
) -> dict:
    """Avalia uma resposta usando LLM-as-judge.

    Returns:
        Dict com scores e justificativa.
    """
    llm = ChatOpenAI(model=model, temperature=0.0)
    prompt = JUDGE_PROMPT.format(question=question, answer=answer, ground_truth=ground_truth)
    response = llm.invoke(prompt)

    try:
        return json.loads(response.content)
    except json.JSONDecodeError:
        logger.error("Resposta do judge não é JSON válido: %s", response.content)
        return {"relevancia": 0, "completude": 0, "precisao_negocio": 0, "justificativa": "erro"}


def evaluate_golden_set(golden_set_path: str, rag_fn) -> list[dict]:
    """Avalia todo o golden set com LLM-as-judge."""
    with open(golden_set_path) as f:
        golden_set = json.load(f)

    results = []
    for item in golden_set:
        answer, _ = rag_fn(item["query"])
        score = judge_response(item["query"], answer, item["expected_answer"])
        results.append({"query": item["query"], **score})

    avg_scores = {
        "avg_relevancia": sum(r.get("relevancia", 0) for r in results) / len(results),
        "avg_completude": sum(r.get("completude", 0) for r in results) / len(results),
        "avg_precisao_negocio": sum(r.get("precisao_negocio", 0) for r in results) / len(results),
    }
    logger.info("LLM Judge avg scores: %s", avg_scores)
    return results
