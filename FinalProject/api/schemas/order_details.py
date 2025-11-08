from pydantic import BaseModel

class OrderDetailBase(BaseModel):
    sandwich_id: int
    quantity: int

class OrderDetailCreate(OrderDetailBase):
    order_id: int

class OrderDetailRead(OrderDetailBase):
    id: int
    order_id: int

    class Config:
        orm_mode = True
