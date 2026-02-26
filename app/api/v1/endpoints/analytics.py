from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func
from sqlalchemy.future import select
from app.api import deps
from app.models.quote import Quote
from app.models.user import User

router = APIRouter()

@router.get("/dashboard")
async def get_analytics_dashboard(
    db: AsyncSession = Depends(deps.get_db),
    current_user = Depends(deps.get_current_admin)
):
    # Total revenue generated
    revenue_q = select(func.sum(Quote.final_amount))
    revenue_res = await db.execute(revenue_q)
    total_revenue = revenue_res.scalar() or 0.0
    
    # Average discount %
    avg_disc_q = select(func.avg(Quote.discount_percent))
    avg_disc_res = await db.execute(avg_disc_q)
    average_discount = avg_disc_res.scalar() or 0.0
    
    # Most sold kW size (mode) - using simple group by order
    kw_q = select(Quote.kw_size, func.count(Quote.id).label('count')).group_by(Quote.kw_size).order_by(func.count(Quote.id).desc()).limit(1)
    kw_res = await db.execute(kw_q)
    kw_row = kw_res.first()
    most_sold_kw = kw_row[0] if kw_row else 0.0
    
    # Quotes per day (simplistic approach for demo)
    day_q = select(func.date(Quote.created_at).label('date'), func.count(Quote.id)).group_by(func.date(Quote.created_at)).order_by(func.date(Quote.created_at))
    day_res = await db.execute(day_q)
    quotes_per_day = [{"date": str(row[0]), "count": row[1]} for row in day_res.all()]
    
    # Quotes per rep
    rep_q = select(User.email, func.count(Quote.id)).join(User).group_by(User.email)
    rep_res = await db.execute(rep_q)
    quotes_per_rep = [{"email": row[0], "count": row[1]} for row in rep_res.all()]
    
    return {
        "total_revenue": total_revenue,
        "average_discount_percent": average_discount,
        "most_sold_kw_size": most_sold_kw,
        "quotes_per_day": quotes_per_day,
        "quotes_per_sales_rep": quotes_per_rep
    }
