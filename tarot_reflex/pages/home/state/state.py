import reflex as rx
from tarot_reflex.components import yield_event
from ..components import LandingHeroState


class State(rx.State):
    @rx.event(background=True)
    async def load_product_on_sales(self):
        yield LandingHeroState.fetch_products_on_sales

    @rx.event(background=True)
    async def send_event(self, event_name: str):
        yield await yield_event(event_name=event_name)
