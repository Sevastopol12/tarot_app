import reflex as rx
from ..styles import heading_text, description_text
from ..shop_hero.components import floating_product
from .state import LandingHeroState


def hero_section() -> rx.Component:
    return rx.vstack(
        rx.heading("Craft Your Own Narrative", style=heading_text),
        rx.heading(
            "Tools for the Modern Seeker",
            font_size=rx.breakpoints(initial="30px", sm="30px", md="50px", lg="50px"),
            letter_spacing="-0.03em",
            weight="medium",
            color=rx.color("accent", 10),
            italic=True,
        ),
        rx.text(
            "Every reader deserves a deck that speaks their language. Our meticulously designed card sets bridge ancient symbolism with modern intuition, providing the perfect canvas for your interpretations. Whether you're a seasoned professional or just beginning your journey, bring clarity to every spread with tools built for deep reflection.",
            style=description_text,
        ),
        rx.button(
            "Get started",
            on_click=[
                rx.redirect(
                    "/shop",
                ),
            ],
            size={"initial": "3", "md": "4"},
            variant="classic",
            color_scheme="iris",
            cursor="pointer",
            marginTop="1em",
        ),
        # Floating cards
        rx.card(
            rx.foreach(
                LandingHeroState.get_items,
                lambda value: rx.box(
                    floating_product(value=value),
                    margin="5em 0em",
                    width="100%",
                    height="auto",
                    position="absolute",
                    display="flex",
                    align="center",
                    justify="center",
                ),
            ),
            height="500px",
            width="100%",
            variant="ghost",
        ),
        marginTop="12em",
        marginBottom="6em",
        align="center",
        spacing="4",
        padding_y={"initial": "3em", "md": "6em"},
        padding_x="1em",
        text_align="center",
        width="100%",
    )
