import reflex as rx
from tarot_reflex.pages.styles import improve_readability
from .state import State


def products_grid() -> rx.Component:
    return (
        rx.card(
            rx.grid(
                rx.cond(
                    State.is_loading,
                    rx.foreach(
                        [{} for _ in range(8)], lambda value: products_layout(value)
                    ),
                    rx.foreach(
                        State.get_products, lambda value: products_layout(value)
                    ),
                ),
                columns={"sm": "1", "md": "2", "lg": "3"},
                flow="row-dense",
                spacing="5",
                width="100%",
            ),
            variant="ghost",
            width="100%",
            min_width="50vw",
        ),
    )


def products_layout(value: dict) -> rx.Component:
    return rx.box(
        rx.vstack(
            # Image Container with a subtle inner glow
            product_detail(value),
            # Text Content
            rx.vstack(
                rx.skeleton(
                    rx.heading(
                        value.get("name", "N/A"),
                        font_size="22px",
                        color="#F3E8FF",
                        line_height="1.2",
                        style=improve_readability,
                    ),
                    loading=State.is_loading,
                ),
                rx.hstack(
                    rx.skeleton(
                        rx.text(
                            f"{value.get('price_vnd', 0).to(float):,.0f} VND",
                            color=rx.color("accent", 9),
                            font_weight="bold",
                            font_size="18px",
                        ),
                        loading=State.is_loading,
                    ),
                    rx.spacer(),
                    rx.button(
                        rx.icon(tag="shopping_cart", size=18),
                        on_click=State.add_to_cart(item=value),
                        variant="soft",
                        color=rx.color("accent", 9),
                        border_radius="8px",
                        _hover={
                            "bg": "rgba(124, 92, 255, 0.3)",
                            "cursor": "pointer",
                            "transform": "translateY(-2px)",
                        },
                        transition="all 0.2s ease",
                    ),
                    width="100%",
                    align="center",
                    padding_top="0.5em",
                ),
                spacing="2",
                width="100%",
                align_items="start",
            ),
            spacing="4",
        ),
        # The Modern Card Look
        padding="1.2em",
        border_radius="20px",
        background="rgba(10, 10, 20, 0.4)",
        backdrop_filter="blur(10px)",
        border="1px solid rgba(255, 255, 255, 0.05)",
        transition="all 0.3s cubic-bezier(0.4, 0, 0.2, 1)",
        _hover={
            "cursor": "pointer",
            "background": "rgba(124, 92, 255, 0.05)",
            "border": "1px solid rgba(124, 92, 255, 0.3)",
            "transform": "translateY(-8px)",
            "box_shadow": "0 20px 40px rgba(0, 0, 0, 0.4), 0 0 15px rgba(124, 92, 255, 0.1)",
        },
        width="100%",
    )


def product_detail(value: dict, product_ui: dict = None) -> rx.Component:
    product_image: rx.Component = (
        (
            rx.image(
                src=value.get("image_url"),
                width="100%",
                height="auto",
                aspect_ratio="1 / 1",
                object_fit="cover",
                border_radius="12px",
                transition="transform 0.3s ease",
                _hover={"transform": "scale(1.03)", "cursor": "pointer"},
            ),
        )
        if not product_ui
        else rx.image(src=value.get("image_url"), **product_ui),
    )

    # Defining a sub-component for the price tags
    price_tag = rx.hstack(
        rx.badge(
            f"{value.get('price_vnd', 0).to(float):,.0f} VND",
            variant="outline",
            color=rx.color("accent", 10),
            size="2",
        ),
        spacing="3",
    )

    return rx.dialog.root(
        rx.dialog.trigger(
            rx.box(
                rx.cond(value.get("is_on_sales"), discount_tag(), rx.fragment()),
                rx.skeleton(
                    product_image,
                    loading=State.is_loading,
                ),
                on_click=State.yield_inspect_item_event(value),
                height="auto",
                width="100%",
            ),
        ),
        rx.dialog.content(
            rx.vstack(
                # Header Section
                rx.hstack(
                    rx.vstack(
                        rx.dialog.title(
                            value.get("name", "Tarot Product"),
                            font_size="24px",
                            weight="bold",
                            color="white",
                        ),
                        price_tag,
                        align_items="start",
                        spacing="1",
                    ),
                    rx.dialog.close(
                        rx.icon(
                            "x",
                            cursor="pointer",
                            color="white",
                            opacity=0.5,
                            _hover={"opacity": 1},
                        )
                    ),
                    justify="between",
                    width="100%",
                    margin_bottom="1em",
                ),
                # Image Section
                rx.image(
                    src=value.get("image_url"),
                    width="100%",
                    height="auto",
                    max_height="40vh",
                    object_fit="cover",
                    border_radius="8px",
                    border="1px solid rgba(255,255,255,0.1)",
                ),
                # Content Section
                rx.vstack(
                    rx.text(
                        "About this item",
                        font_size="12px",
                        weight="bold",
                        color=rx.color("accent", 10),
                        letter_spacing="0.05em",
                        text_transform="uppercase",
                    ),
                    rx.dialog.description(
                        value.get("description", "No description available."),
                        font_size="16px",
                        line_height="1.6",
                        color="rgba(255,255,255,0.8)",
                        text_align="left",
                    ),
                    spacing="2",
                    align_items="start",
                    width="100%",
                    padding_y="1em",
                ),
                # Action Button
                rx.button(
                    rx.hstack(
                        rx.icon("shopping-cart", size=18),
                        rx.text("Add to Collection"),
                    ),
                    on_click=State.add_to_cart(item=value),
                    width="100%",
                    size="4",
                    variant="classic",
                    cursor="pointer",
                ),
                spacing="4",
                width="100%",
            ),
            max_width="500px",
            background="#0F0F12",
            padding="2em",
            border_radius="20px",
        ),
    )


def discount_tag() -> rx.Component:
    return (
        rx.box(
            rx.text(
                "20% OFF",
                font_weight="bold",
                font_size="12px",
                letter_spacing="1px",
                color="white",
            ),
            # Positioning
            position="absolute",
            top="10px",
            right="10px",  # Spacing from the right edge
            background_color="rgba(192, 132, 252, 0.9)",  # Translucent Purple
            border="1px solid #C084FC",  # Solid Purple Border
            border_radius="4px",  # Slight curve
            padding="4px 8px",  # Internal spacing
            box_shadow="0 0 10px rgba(192, 132, 252, 0.6)",  # Celestial glow
            z_index="2",
        ),
    )
