from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PricingConfigCreate(BaseModel):
    price_per_kw: float
    gst_rate: float
    max_discount_percent: float

class PricingConfigResponse(PricingConfigCreate):
    id: int
    version_id: str
    active_flag: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
