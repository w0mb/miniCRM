from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Lead(Base):
    __tablename__ = "leads"

    id: Mapped[int] = mapped_column(primary_key=True)
    external_id: Mapped[str] = mapped_column(String(), unique=True, nullable=False)
    name: Mapped[str | None] = mapped_column(String(), nullable=True)

    contacts = relationship("Contact", back_populates="lead")

