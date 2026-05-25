# Model Card

## Informações do Modelo
- **Nome:** datathon-fase05-baseline
- **Versão:** 0.1.0
- **Tipo:** Classificação binária
- **Framework:** Scikit-Learn (RandomForest) + PyTorch (MLP)
- **Owner:** Grupo XX

## Uso Pretendido
- **Caso de uso primário:** [Descrever conforme problema da empresa]
- **Usuários pretendidos:** Analistas de risco / operadores
- **Fora de escopo:** Decisões automatizadas sem supervisão humana

## Dados de Treinamento
- **Fonte:** Dados fornecidos pela empresa convidada (via DVC)
- **Período:** [Período dos dados]
- **Volume:** [N registros, M features]
- **Pré-processamento:** Feature engineering com schema validation (Pandera)

## Métricas de Performance
| Métrica | Valor |
|---------|-------|
| AUC     | -     |
| F1      | -     |
| Precision | -   |
| Recall  | -     |

## Limitações e Vieses
- Modelo treinado com dados históricos — pode não generalizar para novos padrões
- [Documentar vieses identificados]

## Fairness
- Análise de fairness: [Pendente/Realizada]
- Grupos protegidos avaliados: [Listar]

## Monitoramento
- Drift detection via Evidently (PSI > 0.1 = warning, > 0.2 = retrain)
- Métricas operacionais via Prometheus/Grafana
