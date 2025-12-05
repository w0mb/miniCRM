from sqlalchemy.orm import joinedload

from reposotiry.base import BaseRepository
from models import Contact, Lead
from schemas import LeadOut


class LeadRepository(BaseRepository):
    model = Lead
    schema = LeadOut
    def get_by_external_id(self, external_id: str) -> Lead | None:
        return self.session.query(Lead).filter(Lead.external_id == external_id).first()

    def list_with_contacts(self) -> list[Lead]:
        return (
            self.session.query(Lead)
            .options(
                joinedload(Lead.contacts).joinedload(Contact.source),
                joinedload(Lead.contacts).joinedload(Contact.operator),
            )
            .all()
        )