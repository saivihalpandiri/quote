from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from datetime import datetime
from app.core.database import Base

class PricingConfig(Base):
    __tablename__ = "pricing_config"

    id = Column(Integer, primary_key=True, index=True)
    version_id = Column(String(50), unique=True, index=True, nullable=False)
    price_per_kw = Column(Float, nullable=False)
    gst_rate = Column(Float, nullable=False)
    max_discount_percent = Column(Float, nullable=False)
    active_flag = Column(Boolean, default=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
