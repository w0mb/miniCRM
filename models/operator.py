from sqlalchemy import Boolean, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Operator(Base):
    __tablename__ = "operators"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(), unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), default=True)
    max_active_load: Mapped[int] = mapped_column(default=10)

    contacts = relationship("Contact", back_populates="operator")
    weights = relationship("SourceOperatorWeight", back_populates="operator", cascade="all, delete")

