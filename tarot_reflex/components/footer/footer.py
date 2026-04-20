import reflex as rx


def footer() -> rx.Component:
    return rx.vstack(
        rx.divider(color_alpha="300"),
        rx.flex(
            rx.text(
                "© 2026 Tarot Reflex. All rights reserved.", size="2", color="gray"
            ),
            rx.spacer(),
            rx.hstack(
                rx.icon(
                    tag="facebook",
                    size=20,
                    cursor="pointer",
                    on_click=[
                        rx.redirect(
                            r"https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                            is_external=True,
                        )
                    ],
                ),
                rx.icon(tag="mail", size=20, cursor="pointer"),
                spacing="4",
            ),
            bottom="1em",
            width="100%",
            direction=rx.breakpoints(initial="column", sm="row", md="row", lg="row"),
            spacing=rx.breakpoints(initial="2", sm="1"),
            padding=rx.breakpoints(
                initial="1em 2em", sm="1em 8em", md="1em 10em", lg="1em 14em"
            ),
            z_index="500",
        ),
        width="100%",
    )
