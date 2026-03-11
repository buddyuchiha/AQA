from pydantic import BaseModel

from app.core.enum import StatusEnum


class NotificationBase(BaseModel):
    recipient: str
    message: str
    status: StatusEnum = StatusEnum.PENDING