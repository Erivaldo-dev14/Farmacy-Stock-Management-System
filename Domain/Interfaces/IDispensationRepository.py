from abc import ABC, abstractmethod
import uuid
from Domain.Entities.Dispensation import Dispensation

class IDispensationRepository(ABC):
    @abstractmethod
    def Add(self, dispensation: Dispensation) -> None: ...

    @abstractmethod
    def GetAll(self) -> list[Dispensation]: ...

    @abstractmethod
    def GetByBeneficiaryAndMonth(self, beneficiary_id: uuid.UUID, year: int, month: int) -> list[Dispensation]: ...
