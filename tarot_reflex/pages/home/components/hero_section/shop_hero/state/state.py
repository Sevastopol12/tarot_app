import reflex as rx
from typing import Any
from tarot_reflex.database import get_products_on_sales

class ShopHeroState(rx.State):
    items: list[dict[str, Any]] = []
    
    @rx.event(background=True)
    async def get_products_on_sales(self):
        yield