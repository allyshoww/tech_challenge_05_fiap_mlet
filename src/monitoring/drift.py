"""Drift detection com Evidently."""
import logging

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report

logger = logging.getLogger(__name__)

PSI_WARNING = 0.1
PSI_RETRAIN = 0.2


def detect_drift(reference_df: pd.DataFrame, current_df: pd.DataFrame) -> dict:
    """Detecta data drift entre dados de referência e atuais.

    Args:
        reference_df: Dados de treino (referência).
        current_df: Dados atuais (produção).

    Returns:
        Dict com share_drifted, status e detalhes.
    """
    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference_df, current_data=current_df)

    result = report.as_dict()
    drift_share = result["metrics"][0]["result"]["share_of_drifted_columns"]

    if drift_share >= PSI_RETRAIN:
        status = "retrain_required"
    elif drift_share >= PSI_WARNING:
        status = "warning"
    else:
        status = "ok"

    logger.info("Drift share=%.3f, status=%s", drift_share, status)
    return {"drift_share": drift_share, "status": status}
