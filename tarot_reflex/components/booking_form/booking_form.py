import reflex as rx
from .state import FormState


def booking_form() -> rx.Component:
    input_box_style = {
        "bg": "rgba(255, 255, 255, 0.03)",
        "border": "1px solid rgba(124, 92, 255, 0.2)",
        "border_radius": "12px",
        "color": "white",
        "height": "3.5em",
        "_focus": {
            "border": "1px solid #C084FC",
            "box_shadow": "0 0 15px rgba(192, 132, 252, 0.2)",
        },
        "transition": "all 0.2s ease",
    }

    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.hstack(
                    rx.icon("calendar", size=18),
                    rx.text("Private Reading"),
                    spacing="2",
                ),
                on_click=FormState.yield_book_schedule_inspect_event,
                cursor="pointer",
                width=rx.breakpoints(initial="100%"),
                radius="full",
                background="linear-gradient(135deg, #7c5cff, #b48cff)",
                box_shadow="0 4px 15px rgba(124, 92, 255, 0.3)",
                _hover={
                    "transform": "translateY(-2px)",
                    "box_shadow": "0 8px 25px rgba(124, 92, 255, 0.5)",
                },
                transition="all 0.3s ease",
            ),
        ),
        rx.dialog.content(
            rx.vstack(
                # Header Section
                rx.vstack(
                    rx.heading(
                        "Seek Your Personal Revelation",
                        size="7",
                        color="#F3E8FF",
                        letter_spacing="-0.02em",
                    ),
                    rx.text(
                        "Ready for a deeper reflection? Connect with us to hear what the cards have to say for you.",
                        color="rgba(255, 255, 255, 0.6)",
                        font_size="14px",
                        text_align="center",
                        max_width="350px",
                    ),
                    align="center",
                    spacing="2",
                    margin_bottom="1.5em",
                ),
                # The Form
                rx.form(
                    rx.vstack(
                        # Name Field
                        form_field_label(
                            "FULL NAME", "Fritz Rumey", "name", input_box_style
                        ),
                        # Email Field
                        form_field_label(
                            "EMAIL ADDRESS",
                            "you@example.com",
                            "email",
                            input_box_style,
                            type="email",
                        ),
                        # Submit Button
                        rx.button(
                            "Submit",
                            type="submit",
                            size="4",
                            width="100%",
                            marginTop="1em",
                            background="linear-gradient(90deg, #7C5CFF, #C084FC)",
                            color="white",
                            radius="large",
                            _hover={
                                "cursor": "pointer",
                                "opacity": 0.9,
                                "box_shadow": "0 0 20px rgba(124, 92, 255, 0.4)",
                            },
                        ),
                        spacing="4",
                    ),
                    on_submit=FormState.handle_submit,
                    reset_on_submit=True,
                    width="100%",
                ),
                width="100%",
                padding="10px",
            ),
            # Dialog Styling
            background="#030014",
            border="1px solid rgba(124, 92, 255, 0.3)",
            border_radius="24px",
            padding="2.5em",
            max_width="480px",
            box_shadow="0 20px 50px rgba(0, 0, 0, 0.8)",
        ),
    )


def form_field_label(label, placeholder, name, style, type="text"):
    return rx.vstack(
        rx.text(
            label,
            size="1",
            color="#C084FC",
            weight="bold",
            letter_spacing="0.1em",
            margin_left="4px",
        ),
        rx.input(
            placeholder=placeholder,
            name=name,
            type=type,
            width="100%",
            style=style,
            required=True,
        ),
        width="100%",
        align_items="start",
        spacing="1",
    )
