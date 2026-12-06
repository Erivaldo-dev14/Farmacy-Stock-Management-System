from abc import ABC, abstractmethod
import uuid
from Domain.Entities.Batch import Batch

class IBatchRepository(ABC):
    @abstractmethod
    def Add(self, batch: Batch) -> None: ...

    @abstractmethod
    def Update(self, batch: Batch) -> None: ...

    @abstractmethod
    def GetById(self, batch_id: uuid.UUID) -> Batch | None: ...

    @abstractmethod
    def GetByMedicationId(self, medication_id: uuid.UUID) -> list[Batch]: ...

    @abstractmethod
    def GetAll(self) -> list[Batch]: ...
