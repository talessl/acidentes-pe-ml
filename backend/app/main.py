from pathlib import Path
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.domain.repository import AcidenteModelRepository
from app.domain.schemas import OcorrenciaInput, SeveridadePrediction
from app.infra.sklearn_repository import SklearnAcidenteRepository

BASE_DIR = Path(__file__).resolve().parent.parent  # pasta backend/
MODEL_PATH = BASE_DIR / "ml_model" / "modelo_acidentes_svm.pkl"

app = FastAPI(
    title="API de Predição de Severidade de Acidentes (PE)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_model_repo = SklearnAcidenteRepository(MODEL_PATH)


def get_model_repository() -> AcidenteModelRepository:
    return _model_repo


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict", response_model=SeveridadePrediction)
def predict(
    ocorrencia: OcorrenciaInput,
    repo: AcidenteModelRepository = Depends(get_model_repository),
) -> SeveridadePrediction:
    predicao = repo.predict(ocorrencia)
    mensagem = (
        "Ocorrência com alta probabilidade de ferimentos"
        if predicao == 1
        else "Ocorrência com tendência a não ter ferimentos"
    )
    return SeveridadePrediction(com_ferimentos=predicao, mensagem=mensagem)
