from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.api import deps
from app.schemas.pricing import PricingConfigCreate, PricingConfigResponse
from app.repositories import pricing as pricing_repo
from app.repositories import audit as audit_repo

router = APIRouter()

@router.post("/", response_model=PricingConfigResponse)
async def update_pricing(
    pricing_in: PricingConfigCreate, 
    db: AsyncSession = Depends(deps.get_db),
    current_user = Depends(deps.get_current_admin)
):
    new_pricing = await pricing_repo.create_new_version(db, obj_in=pricing_in)
    
    await audit_repo.log_action(
        db,
        user_id=current_user.id,
        action_type="UPDATE",
        entity_type="PRICING",
        entity_id=new_pricing.version_id,
        details=f"Pricing updated to v={new_pricing.version_id} with param: {pricing_in.price_per_kw}/kW"
    )
    
    return new_pricing

@router.get("/active", response_model=PricingConfigResponse)
async def get_active_pricing(
    db: AsyncSession = Depends(deps.get_db),
    current_user = Depends(deps.get_current_user)
):
    active_pricing = await pricing_repo.get_active(db)
    if not active_pricing:
        raise HTTPException(status_code=404, detail="No active pricing found")
    return active_pricing

