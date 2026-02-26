from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from app.api import deps
from app.schemas.quote import QuoteCreate, QuoteResponse
from app.repositories import quote as quote_repo
from app.repositories import pricing as pricing_repo
from app.repositories import audit as audit_repo
from app.services.quote_engine import quote_engine
from app.services.pdf import pdf_service
from app.models.quote import Quote

router = APIRouter()

@router.post("/", response_model=QuoteResponse)
async def create_quote(
    quote_in: QuoteCreate, 
    db: AsyncSession = Depends(deps.get_db),
    current_user = Depends(deps.get_current_user)
):
    active_pricing = await pricing_repo.get_active(db)
    if not active_pricing:
        raise HTTPException(status_code=400, detail="No active pricing configuration found")
        
    calc_data = quote_engine.calculate_quote(quote_in, active_pricing, current_user.role)
    
    quote_number = await quote_repo.generate_quote_number(db)
    
    # Generate PDF
    pdf_path = pdf_service.generate_quote_pdf(
        quote_data={**quote_in.model_dump(), **calc_data, "quote_number": quote_number},
        quote_number=quote_number
    )
    
    # Save Quote
    db_quote = Quote(
        quote_number=quote_number,
        sales_rep_id=current_user.id,
        customer_name=quote_in.customer_name,
        customer_email=quote_in.customer_email,
        **calc_data,
        pdf_path=pdf_path
    )
    
    db.add(db_quote)
    await db.commit()
    await db.refresh(db_quote)
    
    # Audit Log
    await audit_repo.log_action(
        db, 
        user_id=current_user.id, 
        action_type="CREATE", 
        entity_type="QUOTE", 
        entity_id=db_quote.quote_number,
        details=f"Quote created for {quote_in.kw_size} kW system"
    )
    
    return db_quote

@router.get("/", response_model=List[QuoteResponse])
async def list_quotes(
    db: AsyncSession = Depends(deps.get_db),
    current_user = Depends(deps.get_current_user)
):
    if current_user.role == "ADMIN":
        query = select(Quote)
    else:
        query = select(Quote).where(Quote.sales_rep_id == current_user.id)
    
    result = await db.execute(query)
    quotes = result.scalars().all()
    return quotes

@router.get("/{id}", response_model=QuoteResponse)
async def get_quote(
    id: int, 
    db: AsyncSession = Depends(deps.get_db),
    current_user = Depends(deps.get_current_user)
):
    db_quote = await quote_repo.get(db, id=id)
    if not db_quote:
        raise HTTPException(status_code=404, detail="Quote not found")
        
    if current_user.role != "ADMIN" and db_quote.sales_rep_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    return db_quote

