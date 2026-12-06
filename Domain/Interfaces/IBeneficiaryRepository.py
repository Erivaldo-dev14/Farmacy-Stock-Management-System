from abc import ABC, abstractmethod
import uuid
from Domain.Entities.Beneficiary import Beneficiary

class IBeneficiaryRepository(ABC):
    @abstractmethod
    def Add(self, beneficiary: Beneficiary) -> None: ...

    @abstractmethod
    def GetById(self, beneficiary_id: uuid.UUID) -> Beneficiary | None: ...

    @abstractmethod
    def GetAll(self) -> list[Beneficiary]: ...
