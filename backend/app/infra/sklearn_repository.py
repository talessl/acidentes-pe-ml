from pathlib import Path
import joblib
import pandas as pd

from app.domain.repository import AcidenteModelRepository
from app.domain.schemas import OcorrenciaInput


class SklearnAcidenteRepository(AcidenteModelRepository):
    def __init__(self, model_path: Path) -> None:
        if not model_path.exists():
            raise FileNotFoundError(f"Modelo não encontrado em: {model_path}")
        self._modelo = joblib.load(model_path)

    def predict(self, ocorrencia: OcorrenciaInput) -> int:
        df_entrada = pd.DataFrame([ocorrencia.model_dump()])
        predicao = self._modelo.predict(df_entrada)[0]
        return int(predicao)
