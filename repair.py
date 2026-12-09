
from pydantic import BaseModel
from typing import Optional


class Repair(BaseModel):
    id: Optional[int] = None
    car_id: int
    title: str
    description: Optional[str] = None
    date: str
    mileage: Optional[int] = None
    cost: float = 0
