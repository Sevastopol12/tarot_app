import reflex as rx
from .state import PageNavState

def page_navigation_bar() -> rx.Component:
    return rx.hstack(
        rx.foreach(
            PageNavState.get_current_path,
            lambda value: rx.card(value)
        )
    )
