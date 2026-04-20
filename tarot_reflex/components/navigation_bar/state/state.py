import reflex as rx


class NavbarState(rx.State):
    @rx.event(background=True)
    async def yield_contact_click_event(self):
        yield rx.call_script(
            "if (typeof gtag === 'function') { gtag('event', 'facebook_page_nav', {'event_label': 'contact'}); }"
        )
