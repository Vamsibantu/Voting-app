from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, SessionLocal, Base


# create tables
Base.metadata.create_all(bind=engine)


app = FastAPI(title="Voting Registration API")


# Dependency: get DB session


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




@app.post("/register", response_model=schemas.VoterOut)
def register_voter(voter: schemas.VoterCreate, db: Session = Depends(get_db)):
    """
Register a voter/candidate. If age >= 18, they are eligible and will be created.
If a record with same Aadhaar already exists, return 400.
If age &lt; 18, return 400 (not allowed to register).
"""
# Basic age check
    if voter.age < 18:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="You are not allowed to register: must be at least 18 years old")


    created, err = crud.create_voter(db, voter)
    if err:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=err)


    return created




@app.get("/voters", response_model=list[schemas.VoterOut])
def list_voters(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_voters(db, skip=skip, limit=limit)