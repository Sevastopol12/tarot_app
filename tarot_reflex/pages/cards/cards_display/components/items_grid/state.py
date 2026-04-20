import reflex as rx
import asyncio
from tarot_reflex.database import get_card_base


class State(rx.State):
    is_loading: bool = False
    cards: list[dict] = []
    full_cards_list_backup: list[dict] = []

    @rx.var(cache=True)
    def get_cards_info(self) -> list[dict]:
        return self.cards if self.cards else self.full_cards_list_backup

    @rx.event(background=True)
    async def fetch_cards(self):
        async with self:
            self.is_loading = True
        if len(self.cards) > 1:
            return

        data = await get_card_base()
        await asyncio.sleep(4)

        async with self:
            self.cards = data
            self.full_cards_list_backup = data
            self.is_loading = False

    @rx.event(background=True)
    async def handle_card_click(self, value: dict[str, str]):
        yield rx.call_script(
            "gtag('event', 'click', {'link_url': 'https://www.facebook.com/profile.php?id=100083278483901&locale=vi_VN', 'outbound': true});"
        )
        
        
        clean_label = value["label"].replace(" ", "_").replace("%20", "_")

        yield rx.redirect(self.router.url.path + f"/{value['id']}/{clean_label}")

    @rx.event(background=True)
    async def search_item_by_name(self, item_hint: str):
        async with self:
            self.is_loading = True

        item_hint = item_hint.strip().lower()
        matched_items = [
            card
            for card in self.full_cards_list_backup
            if item_hint in card["label"].lower()
        ]

        async with self:
            self.cards = matched_items
            self.is_loading = False
