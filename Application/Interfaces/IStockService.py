from abc import ABC, abstractmethod
from datetime import date
from decimal import Decimal
import uuid

class IStockService(ABC):
    # Req 1, 4, 5: Medicamentos
    @abstractmethod
    def RegisterMedication(self, name: str, active_ingredient: str, dosage_form: str, is_prescription_required: bool, selling_price: Decimal) -> uuid.UUID: ...

    @abstractmethod
    def UpdateMedication(self, medication_id: uuid.UUID, name: str, active_ingredient: str, dosage_form: str, is_prescription_required: bool, selling_price: Decimal) -> None: ...

    @abstractmethod
    def DeactivateMedication(self, medication_id: uuid.UUID) -> None: ...

    # Req 2: Lotes
    @abstractmethod
    def RegisterBatch(self, medication_id: uuid.UUID, batch_code: str, amount: int, expiration_date: date) -> uuid.UUID: ...

    # Req 3: Consultas
    @abstractmethod
    def GetAvailableStock(self, medication_id: uuid.UUID) -> int: ...

    @abstractmethod
    def ListMedicationsWithStock(self) -> list[dict]: ...

    # Req 10, 11, 12: Validade, Alertas e Perdas
    @abstractmethod
    def GetExpirationAlertsReport(self, days_threshold: int = 30) -> list[dict]: ...

    @abstractmethod
    def GetExpiredLossesReport(self) -> list[dict]: ...
