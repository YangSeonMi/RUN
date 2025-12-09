from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(255), unique=True, index=True)
    password = Column(String(255))

    records = relationship("Record", back_populates="user")

class Record(Base):
    __tablename__ = "record"

    record_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(255), ForeignKey("users.user_id"))
    distance = Column(Float)
    highHR = Column(String(255))
    lowHR = Column(String(255))

    user = relationship("User", back_populates="records")
