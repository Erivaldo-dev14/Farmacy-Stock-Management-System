from datetime import datetime, date
from decimal import Decimal
from enum import Enum
import uuid

class DispensationType(Enum):
    NORMAL_SALE = "NORMAL_SALE"
    SOCIAL = "SOCIAL"

class Dispensation:
    def __init__(
        self,
        medication_id: uuid.UUID,
        batch_id: uuid.UUID,
        quantity: int,
        dispensation_type: DispensationType,
        unit_price: Decimal,
        has_prescription: bool,
        beneficiary_id: uuid.UUID | None = None
    ):
        if medication_id is None or medication_id.int == 0:
            raise ValueError("The provided medication ID is invalid.")
        if batch_id is None or batch_id.int == 0:
            raise ValueError("The provided batch ID is invalid.")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if not isinstance(dispensation_type, DispensationType):
            raise ValueError("Invalid dispensation type.")
        if not isinstance(has_prescription, bool):
            raise ValueError("Prescription confirmation must be a boolean.")

        # Regras específicas por modalidade
        if dispensation_type == DispensationType.NORMAL_SALE:
            if unit_price <= Decimal("0.00"):
                raise ValueError("Unit price for normal sales must be greater than zero.")
            if beneficiary_id is not None:
                raise ValueError("Normal sales cannot be linked to a social beneficiary.")

        if dispensation_type == DispensationType.SOCIAL:
            if beneficiary_id is None or beneficiary_id.int == 0:
                raise ValueError("Social dispensation requires a valid beneficiary ID.")
            if unit_price != Decimal("0.00"):
                raise ValueError("Social dispensation must have zero cost.")

        now = datetime.now()
        self._Id = uuid.uuid4()
        self._MedicationId = medication_id
        self._BatchId = batch_id
        self._BeneficiaryId = beneficiary_id
        self._Quantity = quantity
        self._Type = dispensation_type
        self._UnitPrice = unit_price
        self._TotalPrice = unit_price * Decimal(quantity)
        self._HasPrescription = has_prescription
        self._CreatedAt = now.date()
        self._LastUpdate = now

    # --- Factory Methods (Facilitam a criação sem erros) ---

    @staticmethod
    def CreateNormalSale(
        medication_id: uuid.UUID,
        batch_id: uuid.UUID,
        quantity: int,
        unit_price: Decimal,
        has_prescription: bool
    ) -> "Dispensation":
        return Dispensation(
            medication_id=medication_id,
            batch_id=batch_id,
            quantity=quantity,
            dispensation_type=DispensationType.NORMAL_SALE,
            unit_price=unit_price,
            has_prescription=has_prescription,
            beneficiary_id=None
        )

    @staticmethod
    def CreateSocialDispensation(
        beneficiary_id: uuid.UUID,
        medication_id: uuid.UUID,
        batch_id: uuid.UUID,
        quantity: int,
        has_prescription: bool
    ) -> "Dispensation":
        return Dispensation(
            medication_id=medication_id,
            batch_id=batch_id,
            quantity=quantity,
            dispensation_type=DispensationType.SOCIAL,
            unit_price=Decimal("0.00"),
            has_prescription=has_prescription,
            beneficiary_id=beneficiary_id
        )


    @property
    def Id(self) -> uuid.UUID:
        return self._Id

    @property
    def MedicationId(self) -> uuid.UUID:
        return self._MedicationId

    @property
    def BatchId(self) -> uuid.UUID:
        return self._BatchId

    @property
    def BeneficiaryId(self) -> uuid.UUID | None:
        return self._BeneficiaryId

    @property
    def Quantity(self) -> int:
        return self._Quantity

    @property
    def Type(self) -> DispensationType:
        return self._Type

    @property
    def UnitPrice(self) -> Decimal:
        return self._UnitPrice

    @property
    def TotalPrice(self) -> Decimal:
        return self._TotalPrice

    @property
    def HasPrescription(self) -> bool:
        return self._HasPrescription

    @property
    def CreatedAt(self) -> date:
        return self._CreatedAt

    @property
    def LastUpdate(self) -> datetime:
        return self._LastUpdate
