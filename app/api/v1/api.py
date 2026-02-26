from fastapi import APIRouter
from app.api.v1.endpoints import auth, quotes, pricing, analytics

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(quotes.router, prefix="/quotes", tags=["quotes"])
api_router.include_router(pricing.router, prefix="/pricing", tags=["pricing"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
