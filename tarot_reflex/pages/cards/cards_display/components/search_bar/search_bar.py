import reflex as rx
from .state import State


def search_bar() -> rx.Component:
    return rx.hstack(
        rx.icon("search", size=20, color="white"),
        rx.input(
            placeholder="Search for a card...",
            radius="large",
            width="100%",
            on_change=[State.set_bar_value, State.search],
            debounce_timeout=1200,
        ),
        width=rx.breakpoints(initial="100%", sm="100%", md="16vw"),
        marginTop=rx.breakpoints(sm="2em", md="1em"),
        align="center",
    )
