from typing import Literal
from pydantic import BaseModel, Field, model_validator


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

    @model_validator(mode="after")
    def validar_regras_de_negocio(self):
        papeis_ativos = sum(
            v == "S" for v in (self.condutor, self.passageiro, self.pedestre)
        )
        if papeis_ativos != 1:
            raise ValueError(
                "O envolvido deve ter exatamente um papel ativo: condutor, passageiro ou pedestre."
            )

        if self.pedestre == "S" and (
            self.especie_veiculo != "OUTROS" or self.cinto_seguranca != "NÃO"
        ):
            raise ValueError(
                "Para pedestres, especie_veiculo deve ser 'OUTROS' e cinto_seguranca deve ser 'NÃO'."
            )

        return self


class SeveridadePrediction(BaseModel):
    com_ferimentos: int
    mensagem: str
