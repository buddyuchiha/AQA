class NotificationService:
    def __init__(self, notification_repository):
        self.notification_repository = notification_repository
    
    def send_notification(self, message: str):
        notification = self.notification_repository.create_notification(message=message)
        notification.status = "sent"
        self.notification_repository.update_notification(notification.id, message=notification.message)
        return notification
    
    async def get_notifications(self):
        return await self.notification_repository.get_notifications()
    
    async def create_notification(self, message: str, recipient: str):
        return await self.notification_repository.create_notification(
            message=message, 
            recipient=recipient
        )

    async def delete_notification(self, notification_id: int):
        return await self.notification_repository.delete_notification(notification_id)
    
    async def get_notification(self, notification_id: int):
        return await self.notification_repository.get_notification(notification_id)

    async def put_notification(self, notification_id: int, notification_data):
        # Здесь notification_data — это Pydantic модель из роута
        return await self.notification_repository.update_notification(
            notification_id, 
            message=notification_data.message
        )