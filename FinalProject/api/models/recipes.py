from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from ..dependencies.database import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    instructions = Column(String)

    sandwiches = relationship("Sandwich", back_populates="recipe")
    resources = relationship("Resource", back_populates="recipe")
