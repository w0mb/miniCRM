import random
from typing import Iterable
from sqlalchemy import func

from reposotiry.base import BaseRepository
from models import Operator, Contact, SourceOperatorWeight
from schemas import OperatorOut

class OperatorRepository(BaseRepository):
    model = Operator
    schema = OperatorOut

    def load_map(self) -> dict[int, int]:
        rows = (
            self.session.query(Contact.operator_id, func.count(Contact.id))
            .filter(Contact.status == "open")
            .group_by(Contact.operator_id)
            .all()
        )
        return {op_id: count for op_id, count in rows if op_id is not None}

    def pick_for_source(self, source_id: int) -> Operator | None:
        load_map = self.load_map()
        weights = (
            self.session.query(SourceOperatorWeight, Operator)
            .join(Operator, SourceOperatorWeight.operator_id == Operator.id)
            .filter(SourceOperatorWeight.source_id == source_id)
            .all()
        )

        candidates: list[Operator] = []
        weight_values: list[int] = []
        for weight_rel, operator in weights:
            current_load = load_map.get(operator.id, 0)
            if not operator.is_active:
                continue
            if operator.max_active_load is not None and current_load >= operator.max_active_load:
                continue
            candidates.append(operator)
            weight_values.append(weight_rel.weight)

        if not candidates:
            return None

        return random.choices(candidates, weights=weight_values, k=1)[0]

    def existing_ids(self, ids: Iterable[int]) -> set[int]:
        id_list = list(ids)
        if not id_list:
            return set()
        rows = self.session.query(Operator.id).filter(Operator.id.in_(id_list)).all()
        return {row[0] for row in rows}

    def contacts_count_map(self) -> dict[int, int]:
        rows = (
            self.session.query(Contact.operator_id, func.count(Contact.id))
            .filter(Contact.operator_id.isnot(None))
            .group_by(Contact.operator_id)
            .all()
        )
        return {op_id: count for op_id, count in rows}

    def to_out(self, operator: Operator, load_map: dict[int, int] | None = None, contacts_count_map: dict[int, int] | None = None) -> OperatorOut:
        from schemas.source import SourceWeightOut
        load_map = load_map or self.load_map()
        contacts_count_map = contacts_count_map or self.contacts_count_map()
        return OperatorOut(
            id=operator.id,
            name=operator.name,
            is_active=operator.is_active,
            max_active_load=operator.max_active_load,
            active_load=load_map.get(operator.id, 0),
            contacts=contacts_count_map.get(operator.id, 0),
            weights=[SourceWeightOut.model_validate(w) for w in operator.weights] if operator.weights else [],
        )