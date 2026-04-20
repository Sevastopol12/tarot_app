import reflex as rx

input_box_style = {
    "bg": "#1A1A1A",
    "border": "1px solid #333333",
    "border_radius": "8px",
    "color": "white",
    "height": "3em",
    "_focus": {
        "border": "1px solid #9d76c1",
        "box_shadow": "0 0 10px rgba(157, 118, 193, 0.3)",
    },
    "transition": "all 0.2s ease-in-out",
}


def form_field(
    label: str, placeholder: str, name: str, style: dict, type: str = "text"
) -> rx.Component:
    """Helper to keep the code clean and responsive."""
    return rx.vstack(
        rx.text(
            label,
            size="1",
            color="#888888",
            weight="bold",
            letter_spacing="0.1em",
        ),
        rx.input(
            placeholder=placeholder,
            name=name,
            type=type,
            width="100%",
            required=True,
            style=style,
        ),
        width="100%",
        align_items="start",
        spacing="1",
    )
