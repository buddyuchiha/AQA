from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.notification import NotificationORM

class NotificationRepository:
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def create_notification(self, message: str, recipient: str):
        notification = NotificationORM(message=message, recipient=recipient)
        self.session.add(notification)
        await self.session.commit()
        await self.session.refresh(notification) 
    async def get_notifications(self):
        result = await self.session.execute(select(NotificationORM))
        return result.scalars().all()
    
    async def get_notification(self, notification_id: int):
        result = await self.session.execute(
            select(NotificationORM).filter_by(id=notification_id)
        )
        return result.scalar_one_or_none()
    
    async def update_notification(self, notification_id: int, message: str):
        # Используем современный способ обновления
        query = (
            update(NotificationORM)
            .where(NotificationORM.id == notification_id)
            .values(message=message)
            .returning(NotificationORM)
        )
        result = await self.session.execute(query)
        await self.session.commit()
        return result.scalar_one_or_none()
    
    async def delete_notification(self, notification_id: int) -> bool:
        query = delete(NotificationORM).where(NotificationORM.id == notification_id)
        result = await self.session.execute(query)
        await self.session.commit()
        
        return result.rowcount > 0