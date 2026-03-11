import enum


class StatusEnum(str, enum.Enum):
    SENT = "sent"
    PENDING = "pending"
    FAILED = "failed"