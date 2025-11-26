from pydantic import BaseModel, Field


class VoterCreate(BaseModel):
    name: str = Field(..., min_length=1)
    age: int = Field(..., ge=0)
    address: str = Field(..., min_length=1)
    adhaar: str = Field(..., min_length=10, max_length=20)


class VoterOut(BaseModel):
    id: int
    name: str
    age: int
    address: str
    adhaar: str
    eligible: bool


class Config:
    orm_mode = True