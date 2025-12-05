from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from api.dependecy import get_db
from reposotiry.operator import OperatorRepository
from schemas import OperatorCreate, OperatorOut, OperatorUpdate

opearator_router = APIRouter(prefix="/operators")

@opearator_router.post("/", response_model=OperatorOut)
def create_operator(payload: OperatorCreate, db: Session = Depends(get_db)):
    repo = OperatorRepository(db)
    operator = repo.model(**payload.dict())
    db.add(operator)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Operator with this name already exists")
    db.refresh(operator)
    operator = db.query(repo.model).options(joinedload(repo.model.weights)).filter(repo.model.id == operator.id).first()
    load_map = repo.load_map()
    contacts_count_map = repo.contacts_count_map()
    return repo.to_out(operator, load_map, contacts_count_map)


@opearator_router.get("/", response_model=List[OperatorOut])
def list_operators(db: Session = Depends(get_db)):
    repo = OperatorRepository(db)
    operators = (
        db.query(repo.model)
        .options(joinedload(repo.model.weights))
        .all()
    )
    load_map = repo.load_map()
    contacts_count_map = repo.contacts_count_map()
    return [repo.to_out(op, load_map, contacts_count_map) for op in operators]


@opearator_router.patch("/{operator_id}", response_model=OperatorOut)
def update_operator(operator_id: int, payload: OperatorUpdate, db: Session = Depends(get_db)):
    repo = OperatorRepository(db)
    operator = repo.get(operator_id)
    if not operator:
        raise HTTPException(status_code=404, detail="Operator not found")
    updated = repo.update(operator, payload.dict(exclude_unset=True))
    updated = db.query(repo.model).options(joinedload(repo.model.weights)).filter(repo.model.id == updated.id).first()
    load_map = repo.load_map()
    contacts_count_map = repo.contacts_count_map()
    return repo.to_out(updated, load_map, contacts_count_map)