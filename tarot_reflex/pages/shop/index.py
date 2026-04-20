import reflex as rx

from tarot_reflex.components import navbar, shopping_cart
from tarot_reflex.pages.styles import cards_background as background_style
from tarot_reflex.pages.shop.components import products_grid, search_bar


from .state import PageState


@rx.page(route="/shop", on_load=PageState.load_products_data)
def index() -> rx.Component:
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
                products_grid(),
                width="100%",
            ),
            shopping_cart(),
            padding=rx.breakpoints(initial="2em 4em", sm="4em 7em", md="6em 10em"),
            marginTop="8em",
            width="100%",
            align="center",
        ),
        min_height="100vh",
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
                "Tools for the Soul",
                letter_spacing="-0.03em",
                font_size=rx.breakpoints(initial="36px", sm="54px", md="62px"),
                color="#F3E8FF",
                weight="bold",
            ),
            rx.text(
                "Every story needs a guide. Find the deck or reading that speaks to your heart.",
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
