import reflex as rx
from ..components import ProductGridState
from tarot_reflex.components import yield_event


class State(rx.State):
    @rx.event(background=True)
    async def load_products_data(self):
        yield await yield_event("load_product_page")
        async with self:
            grid_state = await self.get_state(ProductGridState)

        if not grid_state.products:
            yield ProductGridState.fetch_products
