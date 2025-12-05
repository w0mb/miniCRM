from pydantic import BaseModel


class SourceBase(BaseModel):
    name: str


class SourceCreate(SourceBase):
    pass


class SourceWeightIn(BaseModel):
    operator_id: int
    weight: int


class SourceWeightOut(BaseModel):
    id: int
    source_id: int
    operator_id: int
    weight: int
    model_config = {"from_attributes": True}


class SourceOut(SourceBase):
    id: int
    weights: list[SourceWeightOut] = []
    contacts: int = 0
    model_config = {"from_attributes": True}

