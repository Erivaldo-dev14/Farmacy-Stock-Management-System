from datetime import datetime, date
from Domain.ValueObjects import Money
import uuid

class Medication:
    def __init__(
        self, 
        name: Name, 
        active_ingredient: str, 
        dosage_form: DosageForm,
        isPrescriptionRequired: bool,
        sellingPrice : Money
    ):
        if name is None:
            raise ValueError("The provided name is invalid.")
        if not active_ingredient or not active_ingredient.strip():
            raise ValueError("The provided active ingredient is invalid.")
        if dosage_form is None:
            raise ValueError("The provided dosage form is invalid.")
        if not isinstance(isPrescriptionRequired, bool):
            raise ValueError("The prescription requirement flag must be a boolean.")
        if sellingPrice is None:
            raise ValueError ("The provided price is invalid")

        now = datetime.now()
        self._Id = uuid.uuid4()
        self._Name = name
        self._ActiveIngredient = active_ingredient.strip()
        self._DosageForm = dosage_form
        self._IsPrescriptionRequired = isPrescriptionRequired
        self._CreatedAt = now.date()
        self._LastUpdate = now  
        self._SellingPrice = sellingPrice

    

    @property
    def Id(self) -> uuid.UUID:
        return self._Id

    @property
    def Name(self) -> Name:
        return self._Name

    @property
    def ActiveIngredient(self) -> str:
        return self._ActiveIngredient

    @property
    def DosageForm(self) -> DosageForm:
        return self._DosageForm

    @property
    def IsPrescriptionRequired(self) -> bool:
        return self._IsPrescriptionRequired

    @property
    def CreatedAt(self) -> date:
        return self._CreatedAt

    @property
    def LastUpdate(self) -> datetime:
        return self._LastUpdate
    @property
    def SellingPrice(self) -> Money:
         return self._SellingPrice
    




  

    def UpdateName(self, new_name: Name):
        if new_name is None:
            raise ValueError("The provided name is invalid.")
        self._Name = new_name
        self._LastUpdate = datetime.now()

    def UpdateActiveIngredient(self, new_active_ingredient: str):
        if not new_active_ingredient or not new_active_ingredient.strip():
            raise ValueError("The provided active ingredient is invalid.")
        self._ActiveIngredient = new_active_ingredient.strip()
        self._LastUpdate = datetime.now()

    def UpdateDosageForm(self, new_dosage_form: DosageForm):
        if new_dosage_form is None:
            raise ValueError("The provided dosage form is invalid.")
        self._DosageForm = new_dosage_form
        self._LastUpdate = datetime.now()

    def RequirePrescription(self):
        if self._IsPrescriptionRequired == True:
            return
        self._IsPrescriptionRequired = True
        self._LastUpdate = datetime.now()

    def RemovePrescriptionRequirement(self):
        if self._IsPrescriptionRequired == False:
            return
        self._IsPrescriptionRequired = False
        self._LastUpdate = datetime.now()

    def UpdateSellingPrice(self, newPrice : Money):
        if newPrice == None:
            raise ValueError ("The provided price is invalid")
        self._SellingPrice = newPrice
        self._LastUpdate = datetime.now

