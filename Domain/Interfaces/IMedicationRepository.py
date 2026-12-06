from abc import ABC, abstractmethod
import uuid
from Domain.Entities.Medication import Medication

class IMedicationRepository(ABC):
    @abstractmethod
    def Add(self, medication: Medication) -> None: ...

    @abstractmethod
    def Update(self, medication: Medication) -> None: ...

    @abstractmethod
    def GetById(self, medication_id: uuid.UUID) -> Medication | None: ...

    @abstractmethod
    def GetAll(self, include_inactive: bool = False) -> list[Medication]: ...
