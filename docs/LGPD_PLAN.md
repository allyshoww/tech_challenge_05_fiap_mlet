# Plano de Conformidade LGPD

## Base Legal
- Lei nº 13.709/2018 — Lei Geral de Proteção de Dados Pessoais

## Dados Pessoais Tratados
| Dado | Categoria | Base Legal | Finalidade |
|------|-----------|------------|------------|
| [Identificar conforme dataset] | Dado pessoal | Legítimo interesse | Análise de risco |

## Medidas Técnicas Implementadas

### Minimização de Dados
- Apenas features necessárias são utilizadas no modelo
- Dados brutos não são expostos na API

### Anonimização e Pseudonimização
- PII detection via Presidio (`src/security/pii_detection.py`)
- Anonymization automática no output do agente
- Dados de teste: fixtures sintéticos (nunca dados reais)

### Segurança
- Secrets via variáveis de ambiente (.env, nunca hardcoded)
- HTTPS em produção
- Logs sem PII

### Direitos do Titular
- Acesso: API permite consulta de dados processados
- Eliminação: DVC permite rastreamento e remoção
- Portabilidade: Export em formato padrão (JSON/CSV)

### Governança
- Data lineage via DVC + MLflow
- Audit trail: logs estruturados
- DPIA: avaliação de impacto documentada

## Responsabilidades
- **Controlador:** [Empresa]
- **Operador:** [Grupo XX]
- **DPO:** [Contato]
