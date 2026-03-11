from fastapi import APIRouter, Depends

from app.api.dependencies import get_notification_service
from app.schemas.norification import NotificationBase


router = APIRouter(
    prefix="/notifications"
)

@router.get("/")
async def get_notifications(
    notification_service=Depends(get_notification_service)
):
    return await notification_service.get_notifications()

@router.post("/")
async def create_notification(
    notification: NotificationBase, 
    notification_service=Depends(get_notification_service)
):
    return await notification_service.create_notification(
        message=notification.message,
        recipient=notification.recipient
    )

@router.delete("/{notification_id}")
async def delete_notification(
    notification_id: int, 
    notification_service=Depends(get_notification_service)
):
    return await notification_service.delete_notification(notification_id)

@router.put("/{notification_id}")
async def update_notification(
    notification_id: int, 
    notification: NotificationBase, 
    notification_service=Depends(get_notification_service)
    ):
    return await notification_service.put_notification(notification_id, notification)

@router.get("/{notification_id}")
async def get_notification(
    notification_id: int,
    notification_service=Depends(get_notification_service),
    ):
    return await notification_service.get_notification(notification_id)

@router.post("/send")
async def send_notification(
    notification: NotificationBase, 
    notification_service=Depends(get_notification_service)
):
    notification_service.send_notification(
        message=notification.message,
        recipient=notification.recipient
    )
    return await notification