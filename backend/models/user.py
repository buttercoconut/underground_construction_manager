"""User model.

Simple authentication placeholder. In production, use proper password hashing.
"""

from sqlalchemy import Column, Integer, String
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="worker")  # worker, manager, admin

    def __repr__(self):
        return f"\u003cUser {self.id} - {self.username}\u003e"
