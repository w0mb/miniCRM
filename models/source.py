from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Source(Base):
    __tablename__ = "sources"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(), unique=True, nullable=False)

    weights = relationship("SourceOperatorWeight", back_populates="source", cascade="all, delete")
    contacts = relationship("Contact", back_populates="source")


class SourceOperatorWeight(Base):
    __tablename__ = "source_operator_weights"

    id: Mapped[int] = mapped_column(primary_key=True)
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id"), nullable=False)
    operator_id: Mapped[int] = mapped_column(ForeignKey("operators.id"), nullable=False)
    weight: Mapped[int] = mapped_column(Integer(), nullable=False)

    source = relationship("Source", back_populates="weights")
    operator = relationship("Operator", back_populates="weights")

