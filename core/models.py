from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column , relationship
from decimal import Decimal
from datetime import datetime, date
from sqlalchemy import ForeignKey, String, BigInteger
from typing import Optional
import enum
from sqlalchemy import BigInteger



class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "user"

    user_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True
    )
    user_chat_id: Mapped[int] = mapped_column(BigInteger, unique=True)

    currency_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("currency.currency_id", ondelete="SET NULL"),
        nullable=True,
    )

    currency: Mapped[Optional["Currency"]] = relationship(
        back_populates="users"
    )


class Currency(Base):
    __tablename__ = "currency"

    currency_id: Mapped[int] = mapped_column(
        primary_key=True, autoincrement=True
    )
    currency_name: Mapped[str] = mapped_column(String(10))

    users: Mapped[list["User"]] = relationship(
        back_populates="currency",
        passive_deletes=True
    )