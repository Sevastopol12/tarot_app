import reflex as rx
from tarot_reflex.components import navbar, footer
from ..styles import background as background_style


@rx.page(route="/about")
def about_us_index() -> rx.Component:
    return rx.flex(
        navbar(),
        footer(),
        rx.center(rx.heading("About"), width="100%"),
        width="100%",
        min_height="100vh",
        direction="column",
        style=background_style,
    )
