import reflex as rx
from tarot_reflex.components import yield_event


class BlogPageState(rx.State):
    is_loading: bool = False

    @rx.event(background=True)
    async def yield_blog_click_event(self):
        yield await yield_event("post_clicked")

    @rx.event(background=True)
    async def fetch_data(self):
        yield await yield_event("load_blog_page")
        async with self:
            self.is_loading = True

        async with self:
            self.is_loading = False
