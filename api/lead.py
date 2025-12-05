from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from api.dependecy import get_db
from reposotiry.contact import ContactRepository
from reposotiry.lead import LeadRepository
from reposotiry.operator import OperatorRepository
from reposotiry.sourse import SourceRepository
from schemas import LeadWithContacts


leads_router = APIRouter()

@leads_router.get("/leads", response_model=List[LeadWithContacts])
def list_leads(db: Session = Depends(get_db)):
    lead_repo = LeadRepository(db)
    contact_repo = ContactRepository(db)
    source_repo = SourceRepository(db)
    operator_repo = OperatorRepository(db)
    
    leads = lead_repo.list_with_contacts()
    
    result = []
    for lead in leads:
        contacts_out = [
            contact_repo.to_out(contact, source_repo, operator_repo)
            for contact in lead.contacts
        ]
        result.append(LeadWithContacts(
            id=lead.id,
            external_id=lead.external_id,
            name=lead.name,
            contacts=contacts_out
        ))
    
    return result