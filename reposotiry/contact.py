from sqlalchemy import func
from sqlalchemy.orm import joinedload
from reposotiry.base import BaseRepository
from models import Contact, Operator, Source
from schemas import ContactOut, DistributionStat, LeadOut

from reposotiry.sourse import SourceRepository
from reposotiry.operator import OperatorRepository

class ContactRepository(BaseRepository):
    model = Contact
    schema = ContactOut
    
    def refresh_relations(self, contact: Contact) -> None:
        self.session.refresh(contact, attribute_names=["lead", "source", "operator"])
    
    def to_out(self, contact: Contact, source_repo=None, operator_repo=None) -> ContactOut:

        
        source_repo = source_repo or SourceRepository(self.session)
        operator_repo = operator_repo or OperatorRepository(self.session)
        
        contact_id = contact.id
        contact = (
            self.session.query(Contact)
            .options(
                joinedload(Contact.source).joinedload(Source.weights),
                joinedload(Contact.operator).joinedload(Operator.weights),
                joinedload(Contact.lead)
            )
            .filter(Contact.id == contact_id)
            .first()
        )
        
        if not contact:
            raise ValueError(f"Contact with id {contact_id} not found")
        
        source_out = source_repo.to_out(contact.source) if contact.source else None
        operator_out = None
        if contact.operator:
            load_map = operator_repo.load_map()
            contacts_count_map = operator_repo.contacts_count_map()
            operator_out = operator_repo.to_out(contact.operator, load_map, contacts_count_map)
        
        lead_out = LeadOut.model_validate(contact.lead)
        
        return ContactOut(
            id=contact.id,
            lead=lead_out,
            source=source_out,
            operator=operator_out,
            status=contact.status,
            message=contact.message,
            created_at=contact.created_at,
        )

    def stats_distribution(self) -> list[DistributionStat]:
        rows = (
            self.session.query(Source.name, Operator.name, func.count(Contact.id))
            .select_from(Contact)
            .join(Source, Contact.source_id == Source.id)
            .outerjoin(Operator, Contact.operator_id == Operator.id)
            .group_by(Source.name, Operator.name)
            .all()
        )
        return [
            DistributionStat(source=src_name, operator=op_name, contacts=count)
            for src_name, op_name, count in rows
        ]
