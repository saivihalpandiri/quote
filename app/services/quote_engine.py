from app.schemas.quote import QuoteCreate
from app.models.pricing import PricingConfig
from fastapi import HTTPException
from typing import Tuple

class QuoteEngineService:
    @staticmethod
    def calculate_quote(quote_data: QuoteCreate, pricing_config: PricingConfig, user_role: str) -> dict:
        """
        Calculates quote based on provided active pricing config.
        Returns a dictionary with all computed fields.
        """
        # Calculate Base Price
        base_price = quote_data.kw_size * pricing_config.price_per_kw
        
        # Calculate structure and optional items costs
        structure_cost = quote_data.structure_cost
        optional_items_cost = sum([item.cost for item in quote_data.optional_items])
        
        subtotal = base_price + structure_cost + optional_items_cost
        
        # Validate discount
        discount_percent = quote_data.discount_percent
        discount_amount = quote_data.discount_amount
        
        # Compute discount amount if percent is provided, and vice versa
        if discount_percent > 0:
            calculated_discount_amount = subtotal * (discount_percent / 100)
            discount_amount = max(discount_amount, calculated_discount_amount)
            discount_percent = (discount_amount / subtotal) * 100 if subtotal > 0 else 0
        elif discount_amount > 0:
            discount_percent = (discount_amount / subtotal) * 100 if subtotal > 0 else 0
            
        # Role-based validation
        if discount_percent > pricing_config.max_discount_percent:
            if user_role != "ADMIN":
                raise HTTPException(status_code=403, detail="Discount exceeds maximum allowed limit for sales representatives.")
            # Admin can override
        
        # Subsidy validation
        subsidy_amount = quote_data.subsidy_amount
        
        # Final price pre-gst
        pre_tax_amount = subtotal - discount_amount
        
        # Apply GST
        gst_amount = pre_tax_amount * (pricing_config.gst_rate / 100)
        
        final_amount = pre_tax_amount + gst_amount - subsidy_amount
        
        # Calculate simple payback and savings (assuming arbitrary rules for demo, since not fully spec'd)
        # Assuming kw_size * 1500 kWh/year * $0.20 / kWh for annual savings
        annual_savings = quote_data.kw_size * 1500 * 0.20
        payback_period = (final_amount / annual_savings) if annual_savings > 0 else 0.0

        return {
            "kw_size": quote_data.kw_size,
            "base_price": base_price,
            "structure_cost": structure_cost,
            "optional_items_cost": optional_items_cost,
            "subtotal": subtotal,
            "discount_amount": discount_amount,
            "discount_percent": discount_percent,
            "gst_amount": gst_amount,
            "subsidy_amount": subsidy_amount,
            "final_amount": final_amount,
            "annual_savings": annual_savings,
            "payback_period": payback_period,
            "pricing_version_id": pricing_config.version_id
        }

quote_engine = QuoteEngineService()
