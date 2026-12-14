from abc import ABC, abstractmethod
from app.domain.schemas import OcorrenciaInput


class AcidenteModelRepository(ABC):
    @abstractmethod
    def predict(self, ocorrencia: OcorrenciaInput) -> int:
        """Retorna 1 para ocorrência com ferimentos ou 0 para sem ferimentos."""
        raise NotImplementedError
