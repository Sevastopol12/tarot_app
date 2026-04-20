import reflex as rx
from ..styles import heading_text, description_text
from .components import card_pile


def hero_section() -> rx.Component:
    return rx.fragment(
        rx.box(
            position="absolute",
            top="50%",
            left="50%",
            transform="translate(-50%, -50%)",
            width="600px",
            height="250px",
            background="radial-gradient(circle, rgba(124, 92, 255, 0.15) 0%, transparent 70%)",
            filter="blur(60px)",
            z_index="0",
        ),
        rx.vstack(
            rx.heading(
                "The Encyclopedia of Arcana", style=heading_text, align="center"
            ),
            # Description
            rx.text(
                "Every card is a mirror to the soul. Deep dive into the symbology, history, and hidden whispers of the Major and Minor Arcana. Decode the messages the universe has been sending you with our comprehensive guide to tarot meanings.",
                style=description_text,
                align="center",
            ),
            rx.button(
                "Explore",
                on_click=[
                    rx.redirect(
                        "/cards",
                    ),
                ],
                size={"initial": "3", "md": "4"},
                variant="classic",
                cursor="pointer",
                marginBottom="1em",
            ),
            rx.vstack(
                card_pile(),
                width="100%",
                marginTop="9em",
                align="center",
            ),
            spacing="2",
            align="center",
            width="100%",
        ),
    )
