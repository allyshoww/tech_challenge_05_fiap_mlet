"""PII detection com Presidio."""
import logging

from presidio_analyzer import AnalyzerEngine

logger = logging.getLogger(__name__)

_analyzer = None


def get_analyzer() -> AnalyzerEngine:
    global _analyzer
    if _analyzer is None:
        _analyzer = AnalyzerEngine()
    return _analyzer


def detect_pii(text: str, language: str = "pt") -> list[dict]:
    """Detecta PII no texto.

    Returns:
        Lista de entidades detectadas com tipo, score e posição.
    """
    analyzer = get_analyzer()
    results = analyzer.analyze(text=text, language=language)
    entities = [
        {"type": r.entity_type, "score": r.score, "start": r.start, "end": r.end}
        for r in results
    ]
    if entities:
        logger.warning("PII detectado: %d entidades", len(entities))
    return entities
