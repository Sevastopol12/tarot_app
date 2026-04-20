import reflex as rx
from tarot_reflex.components import yield_event
from ..items_grid import CardGridState


class State(rx.State):
    bar_value: str = ""

    @rx.event
    def set_bar_value(self, value: str):
        self.bar_value = value

    @rx.event(background=True)
    async def search(self):
        # Send event
        yield await yield_event("card_search")
        async with self:
            yield CardGridState.search_item_by_name(item_hint=self.bar_value)
