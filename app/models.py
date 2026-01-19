from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True)
    password = Column(String(255))

class Record(Base):
    __tablename__ = "records"
    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    description = Column(String(255))
    user_id = Column(Integer, ForeignKey("users.id"))
