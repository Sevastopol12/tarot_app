import reflex as rx

from tarot_reflex.database import get_product_base
from tarot_reflex.components import CartState
from datetime import datetime


class State(rx.State):
    full_products_back_up: list[dict] = []
    products: list[dict] = []
    is_loading: bool = False

    @rx.var(cache=True)
    def get_products(self) -> list[dict]:
        return self.products if self.products else self.full_products_back_up

    @rx.event(background=True)
    async def fetch_products(self):
        async with self:
            self.is_loading = True

        data = await get_product_base()

        async with self:
            self.products = data
            self.full_products_back_up = data
            self.is_loading = False

    @rx.event(background=True)
    async def search_item(self, item_hint: str):
        async with self:
            self.is_loading = True

        item_hint = item_hint.strip().lower()
        matched_items = [
            item
            for item in self.full_products_back_up
            if item_hint in item["name"].lower()
        ]

        async with self:
            self.products = matched_items
            self.is_loading = False

    @rx.event(background=True)
    async def add_to_cart(self, item: dict[str, str]):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        yield rx.call_script(
            f"""
                gtag('event', 'add_to_cart', {{
                    "items": [{{ "item_name": "{item["name"]}" }}],
                    'timestamp': '{now}'
                }});
            """
        )

        async with self:
            yield CartState.add_item(item)

    @rx.event(background=True)
    async def yield_inspect_item_event(self, item: dict[str, str]):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        yield rx.call_script(
            f"""
                gtag('event', 'inspect_item', {{
                    "items": [{{ "item_name": "{item["name"]}" }}],
                    'timestamp': '{now}'
                }});
            """
        )
