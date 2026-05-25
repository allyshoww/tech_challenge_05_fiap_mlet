# Datathon Fase 05 — Projeto Integrador

## Visão Geral
Projeto integrador do MBA FIAP (Fases 01-05) — Datathon com empresa convidada.

## Arquitetura
```
Usuário → FastAPI → InputGuardrail → Agente ReAct → Tools/RAG → OutputGuardrail → Resposta
                                                        ↓
                                              MLflow + Prometheus + Evidently
```

## Quick Start

```bash
# Instalar dependências
make install

# Rodar testes
make test

# Treinar modelo baseline
make train

# Servir API
make serve

# Subir stack completa (API + MLflow + Prometheus + Grafana)
docker compose up
```

## Estrutura do Projeto
```
├── src/
│   ├── features/          # Feature engineering + schema validation
│   ├── models/            # Baseline (sklearn + PyTorch) + MLflow
│   ├── agent/             # Agente ReAct + Tools + RAG
│   ├── serving/           # FastAPI endpoint
│   ├── monitoring/        # Drift detection + Prometheus metrics
│   └── security/          # Guardrails + PII detection
├── tests/                 # pytest com coverage ≥ 60%
├── evaluation/            # RAGAS + LLM-as-judge + A/B test
├── docs/                  # MODEL_CARD, SYSTEM_CARD, OWASP, LGPD, RED_TEAM
├── configs/               # Hiperparâmetros + monitoring thresholds
├── data/                  # raw (DVC) + processed + golden_set
└── notebooks/             # EDA exploratória
```

## Etapas

### Etapa 1 — Dados + Baseline
- EDA exploratória (`notebooks/01_eda.ipynb`)
- Feature engineering com Pandera schema validation
- Baseline: RandomForest + MLP PyTorch
- MLflow tracking padronizado

### Etapa 2 — LLM + Agente
- Agente ReAct com 3 tools (knowledge base, model metrics, risk score)
- RAG pipeline (ChromaDB + OpenAI Embeddings)
- FastAPI endpoint com documentação automática
- CI/CD via GitHub Actions

### Etapa 3 — Avaliação + Observabilidade
- RAGAS: faithfulness, answer_relevancy, context_precision, context_recall
- LLM-as-judge: relevância, completude, precisão de negócio
- Prometheus + Grafana para métricas operacionais
- Evidently para drift detection

### Etapa 4 — Segurança + Governança
- Input guardrails (prompt injection detection)
- Output guardrails (PII anonymization via Presidio)
- OWASP Top 10 LLM mapping (6 ameaças)
- Red teaming (6 cenários adversariais)
- LGPD compliance plan

## Tecnologias
Python 3.11 | FastAPI | LangChain | MLflow | PyTorch | Scikit-Learn | ChromaDB | Evidently | Prometheus | Grafana | Presidio | RAGAS | DVC | Docker | GitHub Actions

## Equipe
Grupo XX — MBA FIAP Machine Learning Engineering
