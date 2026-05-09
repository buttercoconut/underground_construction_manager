"""Router for safety check CRUD operations.
"""

from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List

from ...database.database import get_db
from ...models.safety_check import SafetyCheck

router = APIRouter()

class SafetyCheckCreate(BaseModel):
    task_id: int
    inspector: str
    check_date: str | None = None
    result: str
    notes: str | None = None

class SafetyCheckOut(SafetyCheckCreate):
    id: int
    class Config:
        orm_mode = True

@router.post("/", response_model=SafetyCheckOut, status_code=status.HTTP_201_CREATED)
def create_check(check: SafetyCheckCreate, db: Session = Depends(get_db)):
    db_check = SafetyCheck(**check.dict())
    db.add(db_check)
    db.commit()
    db.refresh(db_check)
    return db_check

@router.get("/", response_model=List[SafetyCheckOut])
def list_checks(db: Session = Depends(get_db)):
    return db.query(SafetyCheck).all()

@router.get("/{check_id}", response_model=SafetyCheckOut)
def get_check(check_id: int, db: Session = Depends(get_db)):
    check = db.query(SafetyCheck).filter(SafetyCheck.id == check_id).first()
    if not check:
        raise HTTPException(status_code=404, detail="Safety check not found")
    return check

@router.put("/{check_id}", response_model=SafetyCheckOut)
def update_check(check_id: int, check_in: SafetyCheckCreate, db: Session = Depends(get_db)):
    check = db.query(SafetyCheck).filter(SafetyCheck.id == check_id).first()
    if not check:
        raise HTTPException(status_code=404, detail="Safety check not found")
    for field, value in check_in.dict(exclude_unset=True).items():
        setattr(check, field, value)
    db.commit()
    db.refresh(check)
    return check

@router.delete("/{check_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_check(check_id: int, db: Session = Depends(get_db)):
    check = db.query(SafetyCheck).filter(SafetyCheck.id == check_id).first()
    if not check:
        raise HTTPException(status_code=404, detail="Safety check not found")
    db.delete(check)
    db.commit()
    return None
