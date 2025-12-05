from typing import Any

from sqlalchemy.orm import Session

from models.base import Base


class BaseRepository:
    model: type[Base]
    session: Session

    def __init__(self, session: Session):
        self.session = session
        self.db = session

    def get(self, obj_id: int) -> Any | None:
        return self.session.get(self.model, obj_id)

    def list(self) -> list[Any]:
        return self.session.query(self.model).all()

    def create(self, **data: Any) -> Any:
        obj = self.model(**data)
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def update(self, obj: Any, data: dict[str, Any]) -> Any:
        for field, value in data.items():
            setattr(obj, field, value)
        self.session.add(obj)
        self.session.commit()
        self.session.refresh(obj)
        return obj

    def delete(self, obj: Any) -> None:
        self.session.delete(obj)
        self.session.commit()