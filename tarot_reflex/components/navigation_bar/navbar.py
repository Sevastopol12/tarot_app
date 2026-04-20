import reflex as rx
from ..booking_form import booking_form
from ..note_tag import educational_banner
from .components import nav_item


def mobile_menu():
    """The hamburger menu for small screens."""
    return rx.drawer.root(
        rx.drawer.trigger(rx.icon(tag="menu", color="white", cursor="pointer")),
        rx.drawer.overlay(background_color="rgba(0, 0, 0, 0.3)"),
        rx.drawer.portal(
            rx.drawer.content(
                rx.vstack(
                    rx.hstack(
                        rx.text("Menu", font_weight="bold", size="5"),
                        rx.drawer.close(rx.icon(tag="x", cursor="pointer")),
                        justify="between",
                        width="100%",
                    ),
                    rx.divider(border_color="rgba(255,255,255,0.1)"),
                    rx.link("TarotReader", href="/", width="100%", padding="0.5em"),
                    rx.link("Cards", href="/cards", width="100%", padding="0.5em"),
                    rx.link("Shop", href="/shop", width="100%", padding="0.5em"),
                    rx.link("Blog", href="/blogs", width="100%", padding="0.5em"),
                    rx.divider(border_color="rgba(255,255,255,0.1)"),
                    spacing="4",
                    padding="1.5em",
                    bg="#141423",
                    height="100%",
                    color="white",
                ),
            )
        ),
        direction="right",
    )


def navbar(landing_index: bool = False):
    return rx.vstack(
        educational_banner(),
        rx.hstack(
            rx.card(
                rx.hstack(
                    rx.icon(tag="moon_star", color="white"),
                    rx.text(
                        "TAROT",
                        font_weight="bold",
                        font_size="20px",
                        letter_spacing="2px",
                        color="white",
                    ),
                    spacing="2",
                    align="center",
                ),
                variant="ghost",
                cursor="pointer",
                on_click=rx.redirect("/"),
            ),
            # Desktop Right Side
            rx.spacer(),
            rx.cond(
                landing_index,
                rx.fragment(),
                rx.fragment(
                    rx.hstack(
                        nav_item("Home", "/"),
                        nav_item("Cards", "/cards"),
                        nav_item("Shop", "/shop"),
                        nav_item("Blog", "/blogs"),
                        rx.hstack(
                            rx.icon(tag="heart_handshake", color=rx.color("accent", 9)),
                            booking_form(),
                            width="100%",
                            spacing="2",
                            align="center",
                        ),
                        display=["none", "none", "none", "flex"],
                        spacing="6",
                        align="center",
                    ),
                    rx.box(
                        rx.hstack(
                            rx.hstack(
                                rx.icon(
                                    tag="heart_handshake", color=rx.color("accent", 9)
                                ),
                                booking_form(),
                                width="100%",
                                spacing="2",
                                align="center",
                            ),
                            mobile_menu(),
                            spacing="7",
                            align="center",
                        ),
                        display=["block", "block", "block", "none"],
                    ),
                ),
            ),
            align="center",
            width="100%",
            padding="0.5em 1.5em",
        ),
        bg="rgba(12,12,25,0.85)",
        backdrop_filter="blur(12px)",
        border_bottom="1px solid rgba(255,255,255,0.06)",
        width="100%",
        position="fixed",
        top="0",
        z_index="500",
    )
