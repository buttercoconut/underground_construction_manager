"""Material model.

Represents a material type. Separate from usage to allow inventory tracking.
"""

from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    unit = Column(String, nullable=False)  # e.g., kg, m3
    quantity_in_stock = Column(Float, default=0.0)

    def __repr__(self):
        return f"\u003cMaterial {self.id} - {self.name}\u003e"
