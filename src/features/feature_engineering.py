"""Feature engineering com schema validation via Pandera."""
import logging

import pandas as pd
import pandera as pa
from pandera import Column, DataFrameSchema

logger = logging.getLogger(__name__)

# Schema de entrada (ajustar conforme dados reais da empresa)
INPUT_SCHEMA = DataFrameSchema(
    {
        "feature_1": Column(float, pa.Check.between(0, 1), nullable=False),
        "feature_2": Column(float, pa.Check.gt(0), nullable=False),
        "feature_cat": Column(str, nullable=False),
        "target": Column(int, pa.Check.isin([0, 1]), nullable=False),
    },
    strict=False,
)

# Schema de saída
OUTPUT_SCHEMA = DataFrameSchema(
    {
        "feature_1": Column(float, pa.Check.between(0, 1)),
        "feature_2": Column(float, pa.Check.gt(0)),
        "feature_1_x_feature_2": Column(float),
    },
    strict=False,
)


def compute_features(df: pd.DataFrame) -> pd.DataFrame:
    """Aplica transformações de features e valida schema.

    Args:
        df: DataFrame com dados brutos.

    Returns:
        DataFrame com features computadas (sem target).
    """
    INPUT_SCHEMA.validate(df)

    result = df.copy()

    # Feature interaction
    result["feature_1_x_feature_2"] = result["feature_1"] * result["feature_2"]

    # One-hot encoding para categóricas
    if "feature_cat" in result.columns:
        dummies = pd.get_dummies(result["feature_cat"], prefix="cat")
        result = pd.concat([result, dummies], axis=1)
        result = result.drop(columns=["feature_cat"])

    # Remove target do output de features
    if "target" in result.columns:
        result = result.drop(columns=["target"])

    logger.info("Features computadas: %d colunas", result.shape[1])
    OUTPUT_SCHEMA.validate(result)
    return result
