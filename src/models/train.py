"""Pipeline de treinamento com MLflow tracking padronizado."""
import logging

import mlflow
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

from src.models.baseline import MLPClassifier

logger = logging.getLogger(__name__)


def compute_metrics(y_true, y_pred) -> dict[str, float]:
    """Calcula métricas padronizadas."""
    return {
        "auc": roc_auc_score(y_true, y_pred),
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
    }


def train_and_log(
    df: pd.DataFrame,
    target_col: str,
    model_name: str,
    model_class,
    model_params: dict,
    test_size: float = 0.2,
    random_state: int = 42,
) -> str:
    """Treina modelo sklearn, loga no MLflow, retorna run_id."""
    X = df.drop(columns=[target_col])
    y = df[target_col]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )

    with mlflow.start_run(run_name=model_name) as run:
        mlflow.log_params(model_params)
        mlflow.log_param("test_size", test_size)
        mlflow.log_param("n_features", X_train.shape[1])
        mlflow.log_param("n_samples_train", X_train.shape[0])
        mlflow.set_tag("model_type", "classification")
        mlflow.set_tag("framework", "sklearn")
        mlflow.set_tag("phase", "datathon-fase05")

        model = model_class(**model_params)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

        metrics = compute_metrics(y_test, y_pred)
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, "model")

        logger.info("Modelo %s: AUC=%.4f, F1=%.4f", model_name, metrics["auc"], metrics["f1"])
        return run.info.run_id


def train_mlp(
    df: pd.DataFrame,
    target_col: str,
    hidden_layers: list[int] = [64, 32],
    lr: float = 0.001,
    epochs: int = 50,
    batch_size: int = 32,
) -> str:
    """Treina MLP PyTorch, loga no MLflow, retorna run_id."""
    X = df.drop(columns=[target_col]).values.astype(np.float32)
    y = df[target_col].values.astype(np.float32)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = MLPClassifier(input_dim=X_train.shape[1], hidden_layers=hidden_layers)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    criterion = nn.BCEWithLogitsLoss()

    with mlflow.start_run(run_name="mlp-pytorch") as run:
        mlflow.log_params({"hidden_layers": str(hidden_layers), "lr": lr, "epochs": epochs})
        mlflow.set_tag("framework", "pytorch")
        mlflow.set_tag("model_type", "classification")

        X_t = torch.tensor(X_train)
        y_t = torch.tensor(y_train).unsqueeze(1)

        for epoch in range(epochs):
            model.train()
            for i in range(0, len(X_t), batch_size):
                batch_X = X_t[i : i + batch_size]
                batch_y = y_t[i : i + batch_size]
                optimizer.zero_grad()
                loss = criterion(model(batch_X), batch_y)
                loss.backward()
                optimizer.step()

        model.eval()
        with torch.no_grad():
            preds = torch.sigmoid(model(torch.tensor(X_test))).numpy().round().flatten()

        metrics = compute_metrics(y_test, preds)
        mlflow.log_metrics(metrics)
        logger.info("MLP PyTorch: AUC=%.4f, F1=%.4f", metrics["auc"], metrics["f1"])
        return run.info.run_id


if __name__ == "__main__":
    from sklearn.ensemble import RandomForestClassifier

    logging.basicConfig(level=logging.INFO)
    mlflow.set_experiment("datathon-fase05")

    # Dados sintéticos para demonstração
    df = pd.DataFrame(
        {
            "f1": np.random.rand(200),
            "f2": np.random.rand(200) * 5,
            "target": np.random.randint(0, 2, 200),
        }
    )

    train_and_log(
        df, "target", "random-forest", RandomForestClassifier, {"n_estimators": 100, "max_depth": 10}
    )
    train_mlp(df, "target")
