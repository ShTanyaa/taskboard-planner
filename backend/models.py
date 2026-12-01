from sqlalchemy import Column, Integer, String
from database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(300), nullable=False)
    assignee = Column(String(100), nullable=False)
    due_date = Column(String(20), nullable=False)
    completed_date = Column(String(20), nullable=True)
    status = Column(String(20), default="active")
