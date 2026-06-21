from datetime import datetime, timezone

from sqlalchemy import ARRAY, DateTime, String
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import Mapped, mapped_column

from db.db import Base
from utility import create_custom_id


class Todo(AsyncAttrs, Base):
    __tablename__ = "todo"
    id: Mapped[str] = mapped_column(primary_key=True, default=create_custom_id)
    title: Mapped[str]
    description: Mapped[str]
    tags: Mapped[list[str]] = mapped_column(ARRAY(String), default=[])
    createdAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updatedAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
