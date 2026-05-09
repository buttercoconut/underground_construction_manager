"""Task model.

Each task belongs to a project and can have multiple material usages and
safety checks.
"""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=True)
    status = Column(String, default="planned")  # planned, in_progress, completed
    progress = Column(Float, default=0.0)  # 0.0 - 100.0

    project = relationship("Project", back_populates="tasks")
    materials = relationship("MaterialUsage", back_populates="task", cascade="all, delete-orphan")
    safety_checks = relationship("SafetyCheck", back_populates="task", cascade="all, delete-orphan")

    def __repr__(self):
        return f"\u003cTask {self.id} - {self.name}\u003e"
