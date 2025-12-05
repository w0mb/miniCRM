from datetime import datetime
from pydantic import BaseModel


class ContactCreate(BaseModel):
    external_lead_id: str
    source_id: int
    message: str | None


class ContactOut(BaseModel):
    id: int
    lead: "LeadOut"
    source: "SourceOut"
    operator: "OperatorOut | None"
    status: str
    message: str | None
    created_at: datetime
    model_config = {"from_attributes": True}


class DistributionStat(BaseModel):
    source: str
    operator: str | None
    contacts: int

