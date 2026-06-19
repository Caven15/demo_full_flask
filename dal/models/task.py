from .base import Base
from datetime import datetime
from sqlalchemy import Column, Integer, Text, String, Date, DECIMAL, Boolean, ForeignKey, DateTime

class Task(Base):
	__tablename__ = "tasks"
	id = Column(Integer, primary_key=True, autoincrement=True)
	titre = Column(String(200), nullable=False)
	description = Column(Text, nullable=True)
	done = Column(Boolean, default=False)
	created_at = Column(DateTime, default=datetime.now)
	updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)