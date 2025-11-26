from sqlalchemy.orm import Session
from . import models, schemas




def create_voter(db: Session, voter_in: schemas.VoterCreate):
# Check if adhaar already exists
    existing = db.query(models.Voter).filter(models.Voter.adhaar == voter_in.adhaar).first()
    if existing:
        return None, "A voter with this Aadhaar already exists"


    eligible = voter_in.age >= 18
    voter = models.Voter(
    name=voter_in.name.strip(),
    age=voter_in.age,
    address=voter_in.address.strip(),
    adhaar=voter_in.adhaar.strip(),
    eligible=eligible,
    )
    db.add(voter)
    db.commit()
    db.refresh(voter)
    return voter, None




def get_voters(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Voter).offset(skip).limit(limit).all()