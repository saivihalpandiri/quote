from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from app.core.database import Base

class Quote(Base):
    __tablename__ = "quotes"

    id = Column(Integer, primary_key=True, index=True)
    quote_number = Column(String(50), unique=True, index=True, nullable=False)
    sales_rep_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    customer_name = Column(String(255), nullable=False)
    customer_email = Column(String(255), nullable=False)
    
    kw_size = Column(Float, nullable=False)
    base_price = Column(Float, nullable=False)
    structure_cost = Column(Float, nullable=False, default=0.0)
    optional_items_cost = Column(Float, nullable=False, default=0.0)
    
    subtotal = Column(Float, nullable=False)
    discount_amount = Column(Float, nullable=False, default=0.0)
    discount_percent = Column(Float, nullable=False, default=0.0)
    
    gst_amount = Column(Float, nullable=False)
    subsidy_amount = Column(Float, nullable=False, default=0.0)
    final_amount = Column(Float, nullable=False)
    
    payback_period = Column(Float, nullable=False)
    annual_savings = Column(Float, nullable=False)
    
    pricing_version_id = Column(String(50), ForeignKey("pricing_config.version_id"), nullable=False)
    pdf_path = Column(String(500), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
