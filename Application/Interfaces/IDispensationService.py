from abc import ABC, abstractmethod
import uuid

class IDispensationService(ABC):
    # Req 6: Beneficiários
    @abstractmethod
    def RegisterBeneficiary(self, name: str, document_id: str, monthly_limit: int) -> uuid.UUID: ...

    @abstractmethod
    def RegisterNormalSale(self, medication_id: uuid.UUID, quantity: int, has_prescription: bool) -> dict: ...

    @abstractmethod
    def RegisterSocialDispensation(self, beneficiary_id: uuid.UUID, medication_id: uuid.UUID, quantity: int, has_prescription: bool) -> dict: ...
