from fastapi.params import Depends

from app.database.base import get_async_session
from app.repositories.notification_repository import NotificationRepository
from app.services.notification_service import NotificationService


def get_notification_repository(db=Depends(get_async_session)):
    return NotificationRepository(session=db)


def get_notification_service(
    notification_repository=Depends(get_notification_repository)
):
    return NotificationService(
        notification_repository=notification_repository
        )
