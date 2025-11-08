from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional
from .order_details import OrderDetailRead

class OrderBase(BaseModel):
    customer_name: str
    status: Optional[str] = "pending"

class OrderCreate(OrderBase):
    pass

class OrderRead(OrderBase):
    id: int
    order_date: datetime
    order_details: List[OrderDetailRead] = []

    class Config:
        orm_mode = True
