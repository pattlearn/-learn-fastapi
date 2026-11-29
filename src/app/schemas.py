from pydantic import BaseModel, Field
from typing import Annotated



# Out -> In
class ShipmentBase(BaseModel):
    part_number: str
    quantity: Annotated[int, Field(gt=0)]
    supplier: str

class ShipmentIn(ShipmentBase):
    internal_cost: float

class ShipmentDB(ShipmentIn):
    id: int

class ShipmentOut(ShipmentBase):
    id: int
