from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Money:

    Value : Decimal

    def __post__init__(self, money : Decimal):
        if money <= Decimal("0.00"):
            raise ValueError ("The money must be greater than 0")
