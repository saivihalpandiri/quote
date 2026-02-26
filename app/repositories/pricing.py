from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import desc
from app.models.pricing import PricingConfig
from app.schemas.pricing import PricingConfigCreate
from app.repositories.base import CRUDBase
from typing import Optional
import uuid

class CRUDPricing(CRUDBase[PricingConfig, PricingConfigCreate, PricingConfigCreate]):
    async def get_active(self, db: AsyncSession) -> Optional[PricingConfig]:
        query = select(PricingConfig).where(PricingConfig.active_flag == True).order_by(desc(PricingConfig.created_at))
        result = await db.execute(query)
        return result.scalars().first()
        
    async def deactivate_all(self, db: AsyncSession):
        query = select(PricingConfig).where(PricingConfig.active_flag == True)
        result = await db.execute(query)
        active_configs = result.scalars().all()
        for config in active_configs:
            config.active_flag = False
            db.add(config)
        await db.commit()

    async def create_new_version(self, db: AsyncSession, *, obj_in: PricingConfigCreate) -> PricingConfig:
        await self.deactivate_all(db)
        ver_id = f"v_{uuid.uuid4().hex[:8]}"
        db_obj = PricingConfig(
            version_id=ver_id,
            price_per_kw=obj_in.price_per_kw,
            gst_rate=obj_in.gst_rate,
            max_discount_percent=obj_in.max_discount_percent,
            active_flag=True
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

pricing = CRUDPricing(PricingConfig)
