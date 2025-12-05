
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload

from api.dependecy import get_db
from reposotiry.operator import OperatorRepository
from reposotiry.sourse import SourceOperatorWeightRepository, SourceRepository
from schemas import SourceCreate, SourceOut, SourceWeightIn


sourse_router = APIRouter(prefix="/sources")

@sourse_router.post("/", response_model=SourceOut)
def create_source(payload: SourceCreate, db: Session = Depends(get_db)):
    repo = SourceRepository(db)
    source = repo.model(**payload.dict())
    db.add(source)
    db.commit()
    db.refresh(source)
    source = db.query(repo.model).options(
        joinedload(repo.model.weights),
        joinedload(repo.model.contacts)
    ).filter(repo.model.id == source.id).first()
    contacts_count_map = repo.contacts_count_map()
    return repo.to_out(source, contacts_count_map)


@sourse_router.get("/", response_model=List[SourceOut])
def list_sources(db: Session = Depends(get_db)):
    repo = SourceRepository(db)
    sources = repo.list()
    contacts_count_map = repo.contacts_count_map()
    return [repo.to_out(source, contacts_count_map) for source in sources]


@sourse_router.put("/{source_id}/weights")
def set_source_weights(source_id: int, weights: List[SourceWeightIn], db: Session = Depends(get_db)):
    source_repo = SourceRepository(db)
    source = source_repo.get(source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")

    operator_ids = [w.operator_id for w in weights]
    op_repo = OperatorRepository(db)
    existing_op_ids = op_repo.existing_ids(operator_ids)
    missing = set(operator_ids) - existing_op_ids
    if missing:
        raise HTTPException(status_code=400, detail=f"Operators not found: {sorted(missing)}")

    sow_repo = SourceOperatorWeightRepository(db)
    sow_repo.replace_for_source(source_id, [w.dict() for w in weights])
    return {"source_id": source_id, "weights": [w.dict() for w in weights]}