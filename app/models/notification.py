from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy import String

from app.core.enum import StatusEnum


class Base(DeclarativeBase):
    pass 


class NotificationORM(Base):
    __tablename__ = "notifications"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    message: Mapped[str] = mapped_column(String(255), nullable=False)
    recipient: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[StatusEnum] = mapped_column(default=StatusEnum.PENDING)