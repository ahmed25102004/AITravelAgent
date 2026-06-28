from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db.session import get_db
from ..models.program import Program
from ..schemas.program import ProgramCreate, ProgramRead, ProgramUpdate

router = APIRouter()


@router.post("/", response_model=ProgramRead, status_code=201)
def create_program(program: ProgramCreate, db: Session = Depends(get_db)):
    db_program = Program(**program.model_dump())
    db.add(db_program)
    db.commit()
    db.refresh(db_program)
    return db_program


@router.get("/", response_model=List[ProgramRead])
def get_programs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Program).filter(Program.is_active == True).offset(skip).limit(limit).all()


@router.get("/{program_id}", response_model=ProgramRead)
def get_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(Program).filter(Program.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    return program


@router.put("/{program_id}", response_model=ProgramRead)
def update_program(program_id: int, program_update: ProgramUpdate, db: Session = Depends(get_db)):
    program = db.query(Program).filter(Program.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    for key, value in program_update.model_dump(exclude_unset=True).items():
        setattr(program, key, value)
    db.commit()
    db.refresh(program)
    return program


@router.delete("/{program_id}")
def delete_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(Program).filter(Program.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    program.is_active = False
    db.commit()
    return {"message": "Program deactivated successfully"}
