from dataclasses import dataclass

@dataclass(frozen=True)

class Name:
    Value:str

    def __post_init__(self):
        if self.Value.strip == None:
            raise ValueError("The name must be provided..")

