"""Testes do agente."""
from src.agent.tools import calculate_risk_score, get_tools


def test_tools_count():
    """Deve ter ≥ 3 tools."""
    tools = get_tools()
    assert len(tools) >= 3


def test_risk_score_valid_json():
    """calculate_risk_score deve retornar JSON válido."""
    import json

    result = calculate_risk_score('{"a": 0.5, "b": 0.8}')
    parsed = json.loads(result)
    assert "score" in parsed
    assert "risk_level" in parsed


def test_risk_score_invalid_json():
    """calculate_risk_score deve lidar com input inválido."""
    result = calculate_risk_score("not json")
    assert "Erro" in result
