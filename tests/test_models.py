"""Testes de modelos — determinismo e shapes."""
import numpy as np
import torch

from src.models.baseline import MLPClassifier, get_random_forest


def test_random_forest_fit_predict():
    """RandomForest deve treinar e predizer sem erros."""
    model = get_random_forest(n_estimators=10, random_state=42)
    X = np.random.rand(20, 3)
    y = np.random.randint(0, 2, 20)
    model.fit(X, y)
    preds = model.predict(X)
    assert preds.shape == (20,)
    assert set(preds).issubset({0, 1})


def test_mlp_output_shape():
    """MLP deve retornar shape correto."""
    model = MLPClassifier(input_dim=5, hidden_layers=[16, 8])
    X = torch.randn(10, 5)
    out = model(X)
    assert out.shape == (10, 1)
