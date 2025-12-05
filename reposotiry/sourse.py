from typing import Iterable
from sqlalchemy import func
from sqlalchemy.orm import joinedload
from reposotiry.base import BaseRepository
from models import Source, SourceOperatorWeight, Contact
from schemas import SourceOut, SourceWeightOut

class SourceRepository(BaseRepository):
    model = Source
    schema = SourceOut
    
    def list(self) -> list[Source]:
        return (
            self.session.query(Source)
            .options(
                joinedload(Source.weights),
                joinedload(Source.contacts)
            )
            .all()
        )
    
    def contacts_count_map(self) -> dict[int, int]:
        rows = (
            self.session.query(Contact.source_id, func.count(Contact.id))
            .group_by(Contact.source_id)
            .all()
        )
        return {source_id: count for source_id, count in rows}
    
    def to_out(self, source: Source, contacts_count_map: dict[int, int] | None = None) -> SourceOut:
        contacts_count_map = contacts_count_map or self.contacts_count_map()
        return SourceOut(
            id=source.id,
            name=source.name,
            weights=[SourceWeightOut.model_validate(w) for w in source.weights],
            contacts=contacts_count_map.get(source.id, 0),
        )

class SourceOperatorWeightRepository(BaseRepository):
    model = SourceOperatorWeight
    schema = SourceWeightOut
    def replace_for_source(self, source_id: int, weights: Iterable[dict[str, int]]) -> None:
        self.session.query(SourceOperatorWeight).filter(SourceOperatorWeight.source_id == source_id).delete()
        for w in weights:
            self.session.add(SourceOperatorWeight(source_id=source_id, **w))
        self.session.commit()