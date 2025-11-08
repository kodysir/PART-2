from pydantic import BaseModel
from typing import Optional
from .recipes import RecipeRead

class SandwichBase(BaseModel):
    name: str
    price: float

class SandwichCreate(SandwichBase):
    recipe_id: Optional[int] = None

class SandwichRead(SandwichBase):
    id: int
    recipe_id: Optional[int] = None
    recipe: Optional[RecipeRead] = None

    class Config:
        orm_mode = True
