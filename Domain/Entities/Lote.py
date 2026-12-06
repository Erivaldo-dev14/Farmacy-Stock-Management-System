from datetime  import datetime, date

import uuid

class Batch:
    def __init__ (self, amount : int, expirationDate: date,  medicationId : uuid):
        if amount <= 0:
            raise ValueError("The provided amount is invalid")
        if(expirationDate < date.today()):
            raise ValueError("The provided expiration date is invalid")
        if medicationId.int == 0:
            raise ValueError("provided Invalid ")


        self._Id = uuid.uuid4()
        self.MedicationId = medicationId
        self._Amount = amount
        self._AvailableAmount = amount
        self._CreatedAt = datetime.now()
        self._ExpirationDate = expirationDate

    @property
    def Id(self) -> uuid.UUID:
        return self._Id
    @property 
    def MedicationId(self) -> uuid:
        return self._MedicationId
    
    @property
    def ExpirationDate(self) -> date:
        return self._ExpirationDate
    
    @property
    def Amount(self) -> int:
        return self._Amount

    @property 
    def CreatedAt(self) -> datetime:
        return self._CreatedAt

    def AddAmount(self, amount : int):
        if amount <= 0:
            raise ValueError("The provided amount is invalid")
        self._Amount += amount

    def DecreaseAvailableAmount(self, amount: int):
        if amount <= 0:
            raise ValueError ("The provided amount must be greater than zero")
        if amount > self._Amount:
            raise ValueError ("Insufficient ammount in this batch")
        if self.ExpirationDate < date.today:
            raise ValueError ("Cannot dispense from this expired batch")

        self._AvailableAmount -= amount

