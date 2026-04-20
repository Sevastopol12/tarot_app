import reflex as rx

from .components import landing_hero

from .state import State
from tarot_reflex.components import footer, shopping_cart, navbar
from ..styles import landing_background as background_style
from .components import (
    contact_hero,
    card_hero,
)


@rx.page(route="/", on_load=[State.send_event("homepage_access"), State.load_product_on_sales])
def index() -> rx.Component:
    return (
        rx.fragment(
            rx.vstack(
                navbar(landing_index=True),
                landing_hero(),
                rx.divider(width="20%", color_alpha="400"),
                contact_hero(),
                rx.divider(width="20%", color_alpha="400"),
                card_hero(),
                footer(),
                align="center",
                width="100%",
                spacing="8",
                padding=rx.breakpoints(initial="2em 1em", sm="3em 5em", md="4em 10em"),
                min_height="100vh",
                style=background_style,
            ),
            shopping_cart(),
            width="100%",
            align="center",
        ),
    )
