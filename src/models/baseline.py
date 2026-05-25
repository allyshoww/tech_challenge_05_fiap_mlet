"""Modelos baseline: RandomForest (sklearn) + MLP (PyTorch)."""
import torch
import torch.nn as nn
from sklearn.ensemble import RandomForestClassifier


def get_random_forest(**kwargs) -> RandomForestClassifier:
    """Retorna RandomForestClassifier configurado."""
    return RandomForestClassifier(**kwargs)


class MLPClassifier(nn.Module):
    """MLP simples para classificação binária."""

    def __init__(self, input_dim: int, hidden_layers: list[int] = [64, 32]):
        super().__init__()
        layers = []
        prev_dim = input_dim
        for h in hidden_layers:
            layers.extend([nn.Linear(prev_dim, h), nn.ReLU(), nn.Dropout(0.2)])
            prev_dim = h
        layers.append(nn.Linear(prev_dim, 1))
        self.network = nn.Sequential(*layers)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x)
