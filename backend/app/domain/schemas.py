from typing import Literal
from pydantic import BaseModel, Field


class OcorrenciaInput(BaseModel):
    condutor: Literal["S", "N"]
    sexo: Literal["M", "F", "NAO INFORMADO"]
    cinto_seguranca: Literal["SIM", "NÃO"]
    embreagues: Literal["SIM", "NÃO", "NÃO INFORMADO"]
    idade: int = Field(..., ge=1, le=110,
                       description="Idade do envolvido em anos")
    especie_veiculo: Literal[
        "AUTOMOVEL",
        "MOTOCICLETA",
        "BICICLETA",
        "ONIBUS",
        "CAMINHAO",
        "CAMINHONETE",
        "MOTONETA",
        "OUTROS",
    ]
    pedestre: Literal["S", "N", "NAO INFORMADO"]
    passageiro: Literal["S", "N", "NAO INFORMADO"]
    periodo_dia: Literal["MADRUGADA", "MANHA", "TARDE", "NOITE"]


class SeveridadePrediction(BaseModel):
    com_ferimentos: int
    mensagem: str
