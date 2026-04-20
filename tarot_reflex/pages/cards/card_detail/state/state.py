import reflex as rx
from tarot_reflex.database import get_card_detail
from tarot_reflex.components import yield_event
from typing import Any


class State(rx.State):
    card_data: dict = {}

    @rx.var(cache=True)
    def get_card_data(self) -> dict[str, Any]:
        return self.card_data

    @rx.var
    def get_current_page(self) -> str:
        return self.router.page.params.get("card", "Not found")

    @rx.var
    def get_current_path(self) -> list[str]:
        return self.router.page.raw_path.split("/")

    @rx.event(background=True)
    async def fetch_item(self):
        yield await yield_event(event_name="view_card_detail")

        item_id = int(self.router.page.params.get("id", "-1"))

        if item_id != -1:
            data = await get_card_detail(item_id=item_id)
            async with self:
                self.card_data = data

        else:
            yield rx.redirect("/")
