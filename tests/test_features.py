"""Testes de feature engineering — schema contracts."""
from src.features.feature_engineering import compute_features


def test_schema_contract(sample_data):
    """Features de saída devem respeitar o contrato de schema."""
    result = compute_features(sample_data)
    assert "feature_1_x_feature_2" in result.columns


def test_no_nulls(sample_data):
    """Nenhuma feature pode ter null após transformação."""
    result = compute_features(sample_data)
    assert result.isnull().sum().sum() == 0


def test_row_count_preserved(sample_data):
    """Número de registros deve ser preservado."""
    result = compute_features(sample_data)
    assert len(result) == len(sample_data)


def test_target_removed(sample_data):
    """Target não deve estar no output de features."""
    result = compute_features(sample_data)
    assert "target" not in result.columns
