
from schemas import operator, source, lead, contact


from schemas.operator import OperatorBase, OperatorCreate, OperatorOut, OperatorUpdate
from schemas.source import SourceBase, SourceCreate, SourceOut, SourceWeightIn, SourceWeightOut
from schemas.lead import LeadCreate, LeadOut, LeadWithContacts
from schemas.contact import ContactCreate, ContactOut, DistributionStat


operator.OperatorOut.model_rebuild()
lead.LeadWithContacts.model_rebuild()
contact.ContactOut.model_rebuild()

__all__ = [
    # Operator schemas
    "OperatorBase",
    "OperatorCreate",
    "OperatorUpdate",
    "OperatorOut",
    # Source schemas
    "SourceBase",
    "SourceCreate",
    "SourceOut",
    "SourceWeightIn",
    "SourceWeightOut",
    # Lead schemas
    "LeadCreate",
    "LeadOut",
    "LeadWithContacts",
    # Contact schemas
    "ContactCreate",
    "ContactOut",
    "DistributionStat",
]

