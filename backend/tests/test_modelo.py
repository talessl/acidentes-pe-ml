from pathlib import Path

import joblib
import pandas as pd
import pytest
from sklearn.metrics import accuracy_score, f1_score, recall_score

BASE_DIR = Path(__file__).resolve().parent.parent  # pasta backend/
MODEL_PATH = BASE_DIR / "ml_model" / "modelo_acidentes_svm.pkl"
DATA_PATH = BASE_DIR / "ml_model" / "dados_teste_acidentes.csv"

# Thresholds mínimos aceitáveis para aprovar o modelo
THRESHOLD_ACURACIA = 0.85
THRESHOLD_F1_FERIMENTOS = 0.85
THRESHOLD_RECALL_FERIMENTOS = 0.82


@pytest.fixture(scope="module")
def modelo():
    """Carrega o pipeline de Machine Learning exportado."""
    return joblib.load(MODEL_PATH)


@pytest.fixture(scope="module")
def dados_teste():
    """Carrega o conjunto de teste separado em features (X) e alvo (y)."""
    df = pd.read_csv(DATA_PATH)
    X_test = df.drop(columns=["com_ferimentos"])
    y_test = df["com_ferimentos"]
    return X_test, y_test


def test_acuracia_modelo(modelo, dados_teste):
    """Garante que a acurácia global do modelo atinge o mínimo aceitável."""
    X_test, y_test = dados_teste
    y_pred = modelo.predict(X_test)

    acuracia = accuracy_score(y_test, y_pred)
    assert acuracia >= THRESHOLD_ACURACIA, (
        f"Acurácia abaixo do esperado: {acuracia:.4f} (mínimo: {THRESHOLD_ACURACIA})"
    )


def test_f1_classe_com_ferimentos(modelo, dados_teste):
    """Garante equilíbrio entre precisão e recall na classe Com ferimentos (1)."""
    X_test, y_test = dados_teste
    y_pred = modelo.predict(X_test)

    f1 = f1_score(y_test, y_pred, pos_label=1)
    assert f1 >= THRESHOLD_F1_FERIMENTOS, (
        f"F1-Score (Com ferimentos) abaixo do esperado: {f1:.4f} (mínimo: {THRESHOLD_F1_FERIMENTOS})"
    )


def test_recall_classe_com_ferimentos(modelo, dados_teste):
    """Garante taxa mínima de detecção de ocorrências com ferimentos."""
    X_test, y_test = dados_teste
    y_pred = modelo.predict(X_test)

    recall = recall_score(y_test, y_pred, pos_label=1)
    assert recall >= THRESHOLD_RECALL_FERIMENTOS, (
        f"Recall (Com ferimentos) abaixo do esperado: {recall:.4f} (mínimo: {THRESHOLD_RECALL_FERIMENTOS})"
    )