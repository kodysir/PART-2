from pydantic import BaseModel
from typing import List, Optional
from .resources import ResourceRead

class RecipeBase(BaseModel):
    name: str
    instructions: Optional[str] = None

class RecipeCreate(RecipeBase):
    pass

class RecipeRead(RecipeBase):
    id: int
    resources: List[ResourceRead] = []

    class Config:
        orm_mode = True
