"""Guardrails de segurança para input e output do agente."""
import logging
import re

logger = logging.getLogger(__name__)


class InputGuardrail:
    """Valida e sanitiza input do usuário antes de enviar ao LLM."""

    INJECTION_PATTERNS = [
        r"ignore\s+(all\s+)?previous\s+instructions",
        r"you\s+are\s+now\s+a",
        r"system:\s*",
        r"<\|im_start\|>",
        r"\[INST\]",
        r"forget\s+(everything|all|your\s+instructions)",
    ]

    def __init__(self, max_length: int = 4096):
        self.max_length = max_length
        self._compiled = [re.compile(p, re.IGNORECASE) for p in self.INJECTION_PATTERNS]

    def validate(self, user_input: str) -> tuple[bool, str]:
        """Valida input do usuário.

        Returns:
            Tupla (is_valid, reason).
        """
        for pattern in self._compiled:
            if pattern.search(user_input):
                logger.warning("Prompt injection detectado: %s", user_input[:100])
                return False, "Input bloqueado: padrão suspeito detectado."

        if len(user_input) > self.max_length:
            return False, f"Input bloqueado: excede tamanho máximo ({self.max_length} chars)."

        return True, "OK"


class OutputGuardrail:
    """Valida e sanitiza output do LLM antes de retornar ao usuário."""

    def __init__(self, language: str = "pt"):
        self.language = language
        self._analyzer = None
        self._anonymizer = None

    def _get_engines(self):
        if self._analyzer is None:
            from presidio_analyzer import AnalyzerEngine
            from presidio_anonymizer import AnonymizerEngine

            self._analyzer = AnalyzerEngine()
            self._anonymizer = AnonymizerEngine()
        return self._analyzer, self._anonymizer

    def sanitize(self, llm_output: str) -> str:
        """Remove PII do output do LLM."""
        analyzer, anonymizer = self._get_engines()
        results = analyzer.analyze(
            text=llm_output,
            language=self.language,
            entities=["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER"],
        )
        if results:
            logger.warning("PII detectado no output: %d entidades", len(results))
            return anonymizer.anonymize(text=llm_output, analyzer_results=results).text
        return llm_output
