import reflex as rx


def educational_banner():
    return rx.box(
        rx.hstack(
            rx.icon(tag="shield-alert", size=18),
            rx.text(
                "ENVIRONMENT: EDUCATIONAL USE ONLY. All actions / transactions are recorded and have no real-world impact.",
                color=rx.color("accent", 9),
                size="2",
                weight="bold",
            ),
            spacing="3",
            align="center",
            justify="center",
            width="100%",
        ),
        top="0",
        left="0",
        width="100%",
        padding="10px",
        background_color=rx.color("violet", 3),
        border_bottom=f"1px solid {rx.color('accent', 5)}",
        color=rx.color("accent", 9),
        backdrop_filter="blur(12px)",
        box_shadow=f"0 4px 6px -1px {rx.color('accent', 2)}",
    )
