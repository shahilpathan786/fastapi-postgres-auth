from sqlalchemy import Column, String, Integer, Boolean, DateTime
from datetime import datetime, timezone
from ..db import Base

class TodoSchema(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)

    content = Column(String, nullable=False)

    is_completed = Column(Boolean, nullable=False, default=False)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=True
    )

    