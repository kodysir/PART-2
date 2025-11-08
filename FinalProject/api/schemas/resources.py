from pydantic import BaseModel
from typing import Optional

class ResourceBase(BaseModel):
    name: str
    quantity: float
    unit: Optional[str] = None

class ResourceCreate(ResourceBase):
    recipe_id: int

class ResourceRead(ResourceBase):
    id: int
    recipe_id: int

    class Config:
        orm_mode = True
