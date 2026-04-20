import reflex as rx
from tarot_reflex.components.booking_form import booking_form
from ..styles import heading_text, description_text, card_layout


def hero_section() -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.box(
                rx.icon(
                    tag="mail",
                    size=40,
                    color=rx.color("accent", 9),
                ),
                padding="1em",
                background="rgba(124, 92, 255, 0.1)",
                border_radius="full",
                marginBottom="1em",
                color="white",
            ),
            # Heading
            rx.heading("Message from the Stars", style=heading_text, align="center"),
            # Description
            rx.text(
                "Whether you're seeking a custom reading, wholesale inquiries for our decks, or simply wish to share a reflection, our doors are always open to your energy.",
                style=description_text,
                align="center",
            ),
            booking_form(),
            # Subtle secondary info
            rx.text(
                "Typical response time: Within 2 moon cycles (24-48 hours)",
                font_size="12px",
                color="rgba(255, 255, 255, 0.3)",
                marginTop="2em",
                letter_spacing="0.05em",
            ),
            align="center",
            spacing="2",
        ),
        variant="ghost",
        style=card_layout,
        align="center",
        marginBottom="6em",
    )
