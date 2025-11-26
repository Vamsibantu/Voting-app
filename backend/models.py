from sqlalchemy import Column, Integer, String, Boolean
from .database import Base


class Voter(Base):
    __tablename__ = "voters"


    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    address = Column(String, nullable=False)
    adhaar = Column(String, unique=True, nullable=False, index=True)
    eligible = Column(Boolean, default=False)