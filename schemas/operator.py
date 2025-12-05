from pydantic import BaseModel

from schemas.source import SourceWeightOut


class OperatorBase(BaseModel):
    name: str
    is_active: bool = True
    max_active_load: int


class OperatorCreate(OperatorBase):
    pass


class OperatorUpdate(BaseModel):
    is_active: bool
    max_active_load: int


class OperatorOut(OperatorBase):
    id: int
    active_load: int = 0
    contacts: int = 0
    weights: list["SourceWeightOut"] = []
    model_config = {"from_attributes": True}

