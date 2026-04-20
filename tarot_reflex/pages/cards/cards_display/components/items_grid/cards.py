import reflex as rx
from .state import State
from tarot_reflex.pages.styles import improve_readability
from typing import Any


def cards_grid() -> rx.Component:
    return (
        rx.card(
            rx.grid(
                rx.cond(
                    State.is_loading,
                    rx.foreach(
                        [{} for _ in range(8)], lambda value: card_layout(value)
                    ),
                    rx.foreach(State.get_cards_info, lambda value: card_layout(value)),
                ),
                columns=rx.breakpoints(
                    initial="1",
                    sm="2",
                    md="3",
                    lg="4",
                ),
                flow="row-dense",
                spacing="4",
                width="100%",
            ),
            variant="ghost",
            width="100%",
            min_height="50vh",
        ),
    )


def card_layout(value: dict[str, Any] | None) -> rx.Component:
    type_badge_layout = {
        "variant": "soft",
        "size": "2",
        "radius": "large",
        "color": rx.color("accent", 9),
        "high_contrast": True,
    }
    return rx.box(
        rx.vstack(
            rx.skeleton(
                rx.image(
                    src=value.get("image", ""),
                    width="100%",
                    height="auto",
                    aspect_ratio=rx.cond(State.is_loading, "1 / 1", "9 / 16"),
                    border_radius="8px",
                ),
                width="100%",
                height="auto",
                loading=State.is_loading,
            ),
            rx.skeleton(
                rx.heading(
                    value.get("label", "N/A"),
                    font_size="22px",
                    color="white",
                    line_height="1.2",
                    style=improve_readability,
                ),
                loading=State.is_loading,
            ),
            rx.skeleton(
                rx.flex(
                    rx.badge(value.get("major_or_minor", "N/A"), **type_badge_layout),
                    rx.badge(value.get("card_type", "N/A"), **type_badge_layout),
                    spacing="3",
                    flex_wrap="wrap",
                    justify="center",
                ),
                loading=State.is_loading,
            ),
            align="center",
            spacing="3",
        ),
        padding="1.2em",
        border_radius="20px",
        background="rgba(10, 10, 20, 0.4)",
        backdrop_filter="blur(10px)",
        border="1px solid rgba(255, 255, 255, 0.05)",
        transition="all 0.3s cubic-bezier(0.4, 0, 0.2, 1)",
        _hover={
            "cursor": "pointer",
            "background": "rgba(124, 92, 255, 0.05)",
            "border": "1px solid rgba(124, 92, 255, 0.3)",
            "transform": "translateY(-8px)",
            "box_shadow": "0 20px 40px rgba(0, 0, 0, 0.4), 0 0 15px rgba(124, 92, 255, 0.1)",
        },
        width="100%",
        on_click=State.handle_card_click(
            {
                "id": value["id"],
                "label": value["label"],
            }
        ),
    )
