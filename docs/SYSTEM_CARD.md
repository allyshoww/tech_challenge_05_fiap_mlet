# System Card

## Visão Geral do Sistema
- **Nome:** Datathon Fase 05 — Agente Inteligente
- **Propósito:** [Descrever conforme problema da empresa]
- **Arquitetura:** Agente ReAct + RAG + Baseline ML

## Componentes
1. **Baseline ML** — RandomForest + MLP para classificação
2. **Agente ReAct** — LangChain com ≥3 tools customizadas
3. **RAG Pipeline** — ChromaDB + OpenAI Embeddings
4. **API** — FastAPI com guardrails de input/output
5. **Monitoramento** — Prometheus + Grafana + Evidently

## Fluxo de Dados
```
Usuário → InputGuardrail → Agente ReAct → Tools/RAG → OutputGuardrail → Resposta
```

## Segurança
- Input guardrails: detecção de prompt injection, limite de tamanho
- Output guardrails: PII detection/anonymization (Presidio)
- OWASP Top 10 LLM: 5+ ameaças mapeadas e mitigadas

## Governança
- MLflow: tracking padronizado com tags obrigatórias
- Model Registry: versionamento com metadata
- DVC: versionamento de dados
- CI/CD: GitHub Actions (lint → test → build)

## Conformidade
- LGPD: PII detection, anonimização, consentimento
- Explicabilidade: [SHAP/LIME — implementar conforme domínio]
- Auditoria: logs estruturados, lineage completo

## Riscos e Mitigações
| Risco | Mitigação |
|-------|-----------|
| Prompt injection | InputGuardrail com regex patterns |
| Data leakage (PII) | Presidio anonymization no output |
| Model drift | Evidently + alertas automáticos |
| SPOF | Componentes isolados, Docker compose |
