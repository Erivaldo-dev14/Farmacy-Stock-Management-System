from datetime import datetime, date
from Domain.ValueObjects import Name
import uuid

class Beneficiary:
    def __init__(
        self,
        name: Name,
        document_id: str,
        monthly_limit: int
    ):
        if  name == None:
            raise ValueError("The provided beneficiary name is invalid.")
        if not document_id or not document_id.strip():
            raise ValueError("The provided document ID is invalid.")
        if monthly_limit <= 0:
            raise ValueError("The monthly limit must be greater than zero.")

        now = datetime.now()
        self._Id = uuid.uuid4()
        self._Name = name.strip()
        self._DocumentId = document_id.strip()
        self._MonthlyLimit = monthly_limit
        self._CurrentMonthReceived = 0
        self._ReferenceMonth = (now.year, now.month)  
        self._IsActive = True
        self._CreatedAt = now.date()
        self._LastUpdate = now



    def _SyncCurrentMonth(self):
        today = date.today()
        current_period = (today.year, today.month)
        if self._ReferenceMonth != current_period:
            self._CurrentMonthReceived = 0
            self._ReferenceMonth = current_period



    @property
    def Id(self) -> uuid.UUID:
        return self._Id

    @property
    def Name(self) -> Name:
        return self._Name

    @property
    def DocumentId(self) -> str:
        return self._DocumentId

    @property
    def MonthlyLimit(self) -> int:
        return self._MonthlyLimit

    @property
    def CurrentMonthReceived(self) -> int:
        self._SyncCurrentMonth()
        return self._CurrentMonthReceived

    @property
    def RemainingMonthlyQuota(self) -> int:
        self._SyncCurrentMonth()
        return max(0, self._MonthlyLimit - self._CurrentMonthReceived)

    @property
    def IsActive(self) -> bool:
        return self._IsActive

    @property
    def CreatedAt(self) -> date:
        return self._CreatedAt

    @property
    def LastUpdate(self) -> datetime:
        return self._LastUpdate



    def RegisterDispensation(self, quantity: int):
        if not self._IsActive:
            raise ValueError("Inactive beneficiary cannot receive medications.")
        if quantity <= 0:
            raise ValueError("Requested quantity must be greater than zero.")

        self._SyncCurrentMonth()

        if (self._CurrentMonthReceived + quantity) > self._MonthlyLimit:
            raise ValueError(
                f"Monthly limit exceeded. Remaining quota for this month: {self.RemainingMonthlyQuota} units."
            )

        self._CurrentMonthReceived += quantity
        self._LastUpdate = datetime.now()

    def UpdateName(self, new_name: Name):
        if new_name == None:
            raise ValueError("The provided beneficiary name is invalid.")
        self._Name = new_name
        self._LastUpdate = datetime.now()

    def UpdateMonthlyLimit(self, new_limit: int):
        if new_limit <= 0:
            raise ValueError("The monthly limit must be greater than zero.")
        self._MonthlyLimit = new_limit
        self._LastUpdate = datetime.now()

    def Activate(self):
        self._IsActive = True
        self._LastUpdate = datetime.now()

    def Deactivate(self):
        self._IsActive = False
        self._LastUpdate = datetime.now()
