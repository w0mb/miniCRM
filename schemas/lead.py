from typing import List

from pydantic import BaseModel


class LeadCreate(BaseModel):
    external_id: str
    name: str | None


class LeadOut(BaseModel):
    id: int
    external_id: str
    name: str | None
    model_config = {"from_attributes": True}


class LeadWithContacts(BaseModel):
    id: int
    external_id: str
    name: str | None
    contacts: List["ContactOut"]
    model_config = {"from_attributes": True}

