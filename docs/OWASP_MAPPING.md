# OWASP Top 10 for LLM — Mapeamento de Ameaças

## LLM01: Prompt Injection
- **Risco:** Usuário manipula o LLM para ignorar instruções do sistema
- **Mitigação:** InputGuardrail com regex patterns para detecção de injection
- **Implementação:** `src/security/guardrails.py` — classe `InputGuardrail`

## LLM02: Insecure Output Handling
- **Risco:** Output do LLM contém PII ou conteúdo malicioso
- **Mitigação:** OutputGuardrail com Presidio para PII detection/anonymization
- **Implementação:** `src/security/guardrails.py` — classe `OutputGuardrail`

## LLM03: Training Data Poisoning
- **Risco:** Dados de treino contaminados afetam predições
- **Mitigação:** Schema validation (Pandera), DVC para versionamento, drift detection
- **Implementação:** `src/features/feature_engineering.py`, `src/monitoring/drift.py`

## LLM06: Sensitive Information Disclosure
- **Risco:** LLM expõe dados sensíveis do contexto RAG
- **Mitigação:** PII detection no output, dados anonimizados no vector store
- **Implementação:** `src/security/pii_detection.py`

## LLM07: Insecure Plugin Design
- **Risco:** Tools do agente executam ações sem validação
- **Mitigação:** Input validation em cada tool, princípio do menor privilégio
- **Implementação:** `src/agent/tools.py` — validação de inputs em cada função

## LLM09: Overreliance
- **Risco:** Usuário confia cegamente nas respostas do agente
- **Mitigação:** Disclaimer no output, confidence scores, human-in-the-loop
- **Implementação:** Documentado no System Card, avaliação RAGAS para qualidade
