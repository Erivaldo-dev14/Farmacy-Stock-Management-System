from datetime import date
from decimal import Decimal
import uuid

from Domain.Entities.Beneficiary import Beneficiary
from Domain.Entities.Dispensation import Dispensation
from Domain.Interfaces.IMedicationRepository import IMedicationRepository
from Domain.Interfaces.IBatchRepository import IBatchRepository
from Domain.Interfaces.IBeneficiaryRepository import IBeneficiaryRepository
from Domain.Interfaces.IDispensationRepository import IDispensationRepository
from Application.Interfaces.IDispensationService import IDispensationService
from Domain.ValueObjects import Name

class DispensationService(IDispensationService):
    def __init__(
        self,
        medication_repo: IMedicationRepository,
        batch_repo: IBatchRepository,
        beneficiary_repo: IBeneficiaryRepository,
        dispensation_repo: IDispensationRepository
    ):
        self._medication_repo = medication_repo
        self._batch_repo = batch_repo
        self._beneficiary_repo = beneficiary_repo
        self._dispensation_repo = dispensation_repo

    def RegisterBeneficiary(self, name: Name, document_id: str, monthly_limit: int) -> uuid.UUID:
       
        for existing in self._beneficiary_repo.GetAll():
            if existing.DocumentId == document_id.strip():
                raise ValueError("A beneficiary with this document ID is already registered.")

        beneficiary = Beneficiary(name=name, document_id=document_id, monthly_limit=monthly_limit)
        self._beneficiary_repo.Add(beneficiary)
        return beneficiary.Id


    def RegisterNormalSale(
        self,
        medication_id: uuid.UUID,
        quantity: int,
        has_prescription: bool
    ) -> dict:
        medication = self._ValidateMedicationAndPrescription(medication_id, quantity, has_prescription)
        valid_batches = self._GetValidSortedBatchesFEFO(medication_id, quantity)

        for batch, qty_taken in valid_batches:
            batch.DecreaseAvailableAmount(qty_taken)
            self._batch_repo.Update(batch)

            sale = Dispensation.CreateNormalSale(
                medication_id=medication.Id,
                batch_id=batch.Id,
                quantity=qty_taken,
                unit_price=medication.SellingPrice,
                has_prescription=has_prescription
            )
            self._dispensation_repo.Add(sale)

        total_price = medication.SellingPrice * Decimal(quantity)
        return {
            "type": "VENDA NORMAL",
            "medication": str(medication.Name),
            "quantity": quantity,
            "unit_price": medication.SellingPrice,
            "total_price": total_price
        }

    # Req 8, 9, 11: Dispensação Social
    def RegisterSocialDispensation(
        self,
        beneficiary_id: uuid.UUID,
        medication_id: uuid.UUID,
        quantity: int,
        has_prescription: bool
    ) -> dict:
        beneficiary = self._beneficiary_repo.GetById(beneficiary_id)
        if not beneficiary:
            raise ValueError("Beneficiary not found.")

        medication = self._ValidateMedicationAndPrescription(medication_id, quantity, has_prescription)
        valid_batches = self._GetValidSortedBatchesFEFO(medication_id, quantity)

        # Valida e atualiza a cota mensal interna do beneficiário (se falhar, lança erro antes de mexer no stock)
        beneficiary.RegisterDispensation(quantity)
        self._beneficiary_repo.Update(beneficiary)

        # Abate dos lotes pelo FEFO e gera os registos de auditoria com custo 0
        for batch, qty_taken in valid_batches:
            batch.DecreaseAvailableAmount(qty_taken)
            self._batch_repo.Update(batch)

            social_dispensation = Dispensation.CreateSocialDispensation(
                beneficiary_id=beneficiary.Id,
                medication_id=medication.Id,
                batch_id=batch.Id,
                quantity=qty_taken,
                has_prescription=has_prescription
            )
            self._dispensation_repo.Add(social_dispensation)

        return {
            "type": "DISPENSAÇÃO SOCIAL",
            "beneficiary": beneficiary.Name,
            "medication": str(medication.Name),
            "quantity": quantity,
            "total_price": Decimal("0.00"),
            "remaining_monthly_quota": beneficiary.RemainingMonthlyQuota
        }

    # --- Métodos Privados de Apoio às Regras de Negócio ---

    def _ValidateMedicationAndPrescription(
        self,
        medication_id: uuid.UUID,
        quantity: int,
        has_prescription: bool
    ):
        if quantity <= 0:
            raise ValueError("Requested quantity must be greater than zero.")

        medication = self._medication_repo.GetById(medication_id)
        if not medication or not medication.IsActive:
            raise ValueError("Medication not found or inactive.")

        if medication.IsPrescriptionRequired and not has_prescription:
            raise ValueError(f"Medication '{medication.Name}' requires a confirmed medical prescription.")

        return medication

    def _GetValidSortedBatchesFEFO(self, medication_id: uuid.UUID, required_qty: int) -> list[tuple]:
        today = date.today()
        all_batches = self._batch_repo.GetByMedicationId(medication_id)

        valid_batches = [
            b for b in all_batches
            if b.ExpirationDate >= today and b.AvailableAmount > 0
        ]

        valid_batches.sort(key=lambda b: b.ExpirationDate)

        total_available = sum(b.AvailableAmount for b in valid_batches)
        if total_available < required_qty:
            raise ValueError(f"Insufficient valid stock. Available: {total_available}, Requested: {required_qty}.")

        allocation = []
        remaining_to_fulfill = required_qty

        for batch in valid_batches:
            if remaining_to_fulfill == 0:
                break
            take = min(batch.AvailableAmount, remaining_to_fulfill)
            allocation.append((batch, take))
            remaining_to_fulfill -= take

        return allocation
