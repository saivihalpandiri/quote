from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import cast, Integer, func
from app.models.quote import Quote
from app.schemas.quote import QuoteCreate
from app.repositories.base import CRUDBase
from datetime import datetime

class CRUDQuote(CRUDBase[Quote, QuoteCreate, QuoteCreate]):
    async def generate_quote_number(self, db: AsyncSession) -> str:
        today_str = datetime.utcnow().strftime("%Y%m%d")
        
        # We need to find the latest quote for today to increment XXXX
        query = select(Quote.quote_number).where(Quote.quote_number.like(f"SOL-{today_str}-%"))
        result = await db.execute(query)
        quotes = result.scalars().all()
        
        counts = []
        for q in quotes:
            try:
                num = int(q.split('-')[-1])
                counts.append(num)
            except:
                pass
                
        next_count = max(counts) + 1 if counts else 1
        return f"SOL-{today_str}-{next_count:04d}"

quote = CRUDQuote(Quote)
