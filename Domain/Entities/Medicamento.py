from  Domain.ValueObjects.Name import Name
from  Domain.Enums import forma_farmaceutica
import uuid
class Medicamento:
    def __init__ (self, Name: Name, principio_ativo : str, forma_farmaceutica:forma_farmaceutica,  ):
        self.Id = uuid.uuid4()
        self.Name = Name
        self.Principio_ativo = principio_ativo
        self.Forma_farmaceutica = forma_farmaceutica


  