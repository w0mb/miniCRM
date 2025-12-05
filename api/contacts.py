from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from api.dependecy import get_db
from reposotiry.contact import ContactRepository
from reposotiry.lead import LeadRepository
from reposotiry.operator import OperatorRepository
from reposotiry.sourse import SourceRepository
from schemas import ContactCreate, ContactOut, DistributionStat


contacts_router = APIRouter(prefix="/contacts")

@contacts_router.post("/", response_model=ContactOut)
def register_contact(payload: ContactCreate, db: Session = Depends(get_db)):
    source_repo = SourceRepository(db)
    lead_repo = LeadRepository(db)
    contact_repo = ContactRepository(db)
    op_repo = OperatorRepository(db)

    source = source_repo.get(payload.source_id)
    if not source:
        raise HTTPException(status_code=404, detail="Source not found")

    lead = lead_repo.get_by_external_id(payload.external_lead_id)
    if not lead:
        lead = lead_repo.create(external_id=payload.external_lead_id, name=None)

    operator = op_repo.pick_for_source(source.id)

    contact = contact_repo.create(
        lead_id=lead.id,
        source_id=source.id,
        operator_id=operator.id if operator else None,
        message=payload.message,
        status="open",
    )

    contact_repo.refresh_relations(contact)
    return contact_repo.to_out(contact, source_repo, op_repo)

@contacts_router.post("/{contact_id}/close", response_model=ContactOut)
def close_contact(contact_id: int, db: Session = Depends(get_db)):
    contact_repo = ContactRepository(db)
    source_repo = SourceRepository(db)
    operator_repo = OperatorRepository(db)
    
    contact = contact_repo.get(contact_id)
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    updated = contact_repo.update(contact, {"status": "closed"})
    contact_repo.refresh_relations(updated)
    return contact_repo.to_out(updated, source_repo, operator_repo)

@contacts_router.get("/stats/distribution", response_model=List[DistributionStat])
def distribution_stats(db: Session = Depends(get_db)):
    repo = ContactRepository(db)
    return repo.stats_distribution()