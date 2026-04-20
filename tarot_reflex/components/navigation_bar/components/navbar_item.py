import reflex as rx


def dropdown_item(title: str, icon: str, url: str):
    return rx.link(
        rx.hstack(
            rx.icon(tag=icon, size=16),
            rx.text(title),
            align="center",
            spacing="2",
        ),
        href=url,
        padding="0.5em 0.75em",
        border_radius="8px",
        width="100%",
        z_index="999",
        _hover={"bg": "rgba(255,255,255,0.08)"},
    )


def nav_item(
    text: str,
    href: str = "#",
    on_click_event: callable = None,
    children: list | None = None,
):
    if not children:
        return rx.link(
            rx.text(text),
            href=href,
            color="white",
            padding="0.5em 1em",
            border_radius="8px",
            transition="all 0.2s",
            _hover={"bg": "rgba(124,92,255,0.15)", "color": "#c9a9ff"},
            on_click=on_click_event if on_click_event else None,
        )

    return rx.box(
        rx.vstack(
            # label
            rx.hstack(
                rx.text(text),
                rx.icon(tag="chevron_down", size=14),
                spacing="1",
                align="center",
                color="white",
            ),
            # dropdown
            rx.box(
                rx.vstack(
                    *[
                        dropdown_item(item["title"], item["icon"], item["url"])
                        for item in children
                    ],
                    spacing="1",
                    align="start",
                ),
                position="absolute",
                top="100%",
                left="0",
                bg="#141423",
                border="1px solid rgba(255,255,255,0.08)",
                border_radius="12px",
                padding="0.5em",
                min_width="180px",
                opacity="0",
                visibility="hidden",
                transform="translateY(10px)",
                transition="all 0.2s ease",
                z_index="999",
            ),
            cursor="pointer",
            align="start",
            spacing="1",
        ),
        position="relative",
        _hover={
            "& > div > div:first-child": {
                "bg": "rgba(124,92,255,0.15)",
                "color": "#c9a9ff",
                "boxShadow": "0 0 12px rgba(124,92,255,0.4)",
                "z_index": "999",
            },
            "& > div > div:nth-child(2)": {
                "opacity": "1",
                "visibility": "visible",
                "transform": "translateY(0px)",
                "z_index": "999",
            },
        },
        on_click=on_click_event if on_click_event else None,
    )
