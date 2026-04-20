import reflex as rx

from tarot_reflex.components import navbar, shopping_cart
from tarot_reflex.pages.cards.cards_display.components import cards_grid, search_bar
from tarot_reflex.pages.styles import cards_background as background_style

from .state import State


@rx.page(route="/cards", on_load=State.load_cards_data)
def card_display_index() -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.vstack(
            header(),
            rx.vstack(
                rx.hstack(
                    rx.spacer(),
                    search_bar(),
                    width="100%",
                    paddingRight="1.5em",
                    align="end",
                ),
                cards_grid(),
                width="100%",
            ),
            shopping_cart(),
            padding=rx.breakpoints(initial="2em 4em", sm="4em 7em", md="6em 10em"),
            marginTop="8em",
            width="100%",
            align="center",
        ),
        min_height="100vh",
        height="auto",
        width="100%",
        style=background_style,
    )


def header() -> rx.Component:
    return rx.container(
        rx.vstack(
            rx.badge(
                "Divine Selection",
                variant="outline",
                color=rx.color("accent", 9),
                border_radius="full",
                padding_x="1.2em",
            ),
            rx.heading(
                "The Collection",
                letter_spacing="-0.03em",
                font_size=rx.breakpoints(initial="36px", sm="54px", md="62px"),
                color="#F3E8FF",
                weight="bold",
            ),
            rx.text(
                "Unlock the hidden archetypes and sacred meanings behind every draw. We hear the stories your soul is trying to tell.",
                color="rgba(255, 255, 255, 0.6)",
                font_size=rx.breakpoints(initial="16px", sm="20px"),
                max_width="600px",
            ),
            spacing="5",
            align="center",
            text_align="center",
            padding_bottom="4em",
        ),
        size="3",
    )
