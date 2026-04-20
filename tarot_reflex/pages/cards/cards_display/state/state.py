import reflex as rx
from ..components import CardGridState
from tarot_reflex.components import yield_event


class State(rx.State):
    @rx.event(background=True)
    async def load_cards_data(self):
        yield await yield_event(event_name="load_card_page")

        async with self:
            card_grid_state = await self.get_state(CardGridState)

        if len(card_grid_state.cards) < 1:
            yield CardGridState.fetch_cards
