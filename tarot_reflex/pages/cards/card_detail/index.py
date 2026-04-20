import reflex as rx

from tarot_reflex.components import navbar
from tarot_reflex.pages.styles import background

from .state import PageState


@rx.page(route="/cards/[id]/[card]", on_load=PageState.fetch_item)
def card_detail_index() -> rx.Component:
    improve_readability = {
        "line_height": "1.6",
        "text_align": "justify",
        "text_justify": "inter-word",
        "hyphens": "auto",
        "color": "white",
    }

    return rx.vstack(
        navbar(),
        rx.hstack(
            # Overview
            rx.box(
                rx.vstack(
                    rx.heading(
                        PageState.get_card_data.get("label"),
                        font_size="40px",
                        color="white",
                    ),
                    rx.image(PageState.get_card_data.get("image"), loading="eager"),
                    rx.hstack(
                        rx.badge(
                            PageState.get_card_data.get("card_type"),
                            size="3",
                            color=rx.color("accent", 9),
                        ),
                        rx.badge(
                            PageState.get_card_data.get("major_or_minor"),
                            size="3",
                            color=rx.color("accent", 9),
                        ),
                        width="100%",
                        justify="center",
                    ),
                    padding="2em 0em",
                    align="center",
                    spacing="6",
                ),
                width="30%",
            ),
            # Description & Keywords
            rx.card(
                rx.vstack(
                    rx.text(
                        PageState.get_card_data.get("description"),
                        font_size="20px",
                        style=improve_readability,
                    ),
                    rx.text(
                        PageState.get_card_data.get("keywords"),
                        font_size="20px",
                        style=improve_readability,
                    ),
                    rx.text(
                        PageState.get_card_data.get("keywords_reversed"),
                        font_size="20px",
                        style=improve_readability,
                    ),
                    align="center",
                    spacing="6",
                ),
                width="70%",
                variant="ghost",
            ),
            spacing="7",
            padding="7em 6em",
            marginTop="3em",
        ),
        width="100%",
        align="center",
        style=background,
    )
