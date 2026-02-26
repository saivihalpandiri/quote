from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class OptionalItem(BaseModel):
    name: str
    cost: float

class QuoteCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    kw_size: float
    structure_cost: float = 0.0
    optional_items: list[OptionalItem] = []
    discount_percent: float = 0.0
    discount_amount: float = 0.0
    subsidy_amount: float = 0.0
    override_discount: bool = False # Require admin checking if limit exceeded

class QuoteResponse(BaseModel):
    id: int
    quote_number: str
    sales_rep_id: int
    customer_name: str
    customer_email: EmailStr
    kw_size: float
    base_price: float
    structure_cost: float
    optional_items_cost: float
    subtotal: float
    discount_amount: float
    discount_percent: float
    gst_amount: float
    subsidy_amount: float
    final_amount: float
    payback_period: float
    annual_savings: float
    pricing_version_id: str
    pdf_path: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
