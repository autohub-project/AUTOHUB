
from pydantic import BaseModel
from typing import Optional


class Car(BaseModel):
    id: Optional[int] = None
    brand: str
    model: str
    year: int
    engine: Optional[str] = None
    mileage: Optional[int] = 0
    description: Optional[str] = None
