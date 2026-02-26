from sqlalchemy.ext.asyncio import AsyncSession
from app.models.audit import AuditLog
from app.schemas.audit import AuditLogCreate
from app.repositories.base import CRUDBase

class CRUDAudit(CRUDBase[AuditLog, AuditLogCreate, AuditLogCreate]):
    async def log_action(self, db: AsyncSession, *, user_id: int, action_type: str, entity_type: str, entity_id: str, details: str = None) -> AuditLog:
        db_obj = AuditLog(
            user_id=user_id,
            action_type=action_type,
            entity_type=entity_type,
            entity_id=entity_id,
            details=details
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

audit = CRUDAudit(AuditLog)
