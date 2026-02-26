from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AuditLogCreate(BaseModel):
    user_id: int
    action_type: str
    entity_type: str
    entity_id: str
    details: Optional[str] = None

class AuditLogResponse(AuditLogCreate):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True
