import reflex as rx
from .state import CartState
from .model import CartItem
from .components import input_box_style, form_field


def cart_button() -> rx.Component:
    return rx.box(
        rx.button(
            rx.icon("shopping_cart", size=24),
            radius="full",
            background="rgba(124, 92, 255, 0.2)",
            backdrop_filter="blur(10px)",
            color="#F3E8FF",
            border="1px solid rgba(157, 118, 193, 0.4)",
            _hover={
                "background": "rgba(124, 92, 255, 0.4)",
                "transform": "scale(1.1)",
                "cursor": "pointer",
                "box_shadow": "0 0 25px rgba(124, 92, 255, 0.3)",
            },
            on_click=CartState.toggle_cart,
            padding="1.8em",
            transition="all 0.3s cubic-bezier(0.4, 0, 0.2, 1)",
        ),
        rx.cond(
            CartState.total_item > 0,
            rx.button(
                rx.text(CartState.total_item, font_size="11px", weight="bold"),
                position="absolute",
                top="2px",
                right="2px",
                background="#C084FC",
                color="black",
                width="22px",
                height="22px",
                radius="full",
                box_shadow="0 0 10px rgba(192, 132, 252, 0.6)",
                z_index="900",
                border="2px solid #030014",
            ),
        ),
        position="fixed",
        bottom="3em",
        right="3em",
        z_index="800",
    )


def item_layout(value: CartItem) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.vstack(
                rx.text(value.name, font_size="16px", weight="medium", color="#F3E8FF"),
                rx.text(
                    f"{value.price:,.0f} VND",
                    color=rx.color("accent", 9),
                    font_size="14px",
                ),
                spacing="1",
                align="start",
            ),
            rx.spacer(),
            # Clean Quantity Stepper
            rx.hstack(
                rx.button(
                    "-",
                    size="1",
                    variant="ghost",
                    color=rx.color("accent", 9),
                    on_click=CartState.set_quantity(value.id, -1, True),
                ),
                rx.text(
                    CartState.items[value.id].quantity.to(str),
                    color="white",
                    width="20px",
                    text_align="center",
                ),
                rx.button(
                    "+",
                    size="1",
                    variant="ghost",
                    color=rx.color("accent", 9),
                    on_click=CartState.set_quantity(value.id, 1, True),
                ),
                background="rgba(255, 255, 255, 0.05)",
                border_radius="8px",
                padding_x="4px",
                align="center",
            ),
            width="100%",
            padding="1em",
        ),
        background="rgba(255, 255, 255, 0.03)",
        border="1px solid rgba(124, 92, 255, 0.1)",
        border_radius="12px",
        margin_y="0.5em",
        width="100%",
    )


def cart_ui() -> rx.Component:
    return rx.drawer.root(
        rx.drawer.overlay(
            background_color="rgba(3, 0, 20, 0.7)", backdrop_filter="blur(8px)"
        ),
        rx.drawer.portal(
            rx.drawer.content(
                rx.vstack(
                    rx.hstack(
                        rx.cond(
                            CartState.show_shipping,
                            rx.icon(
                                "arrow_left",
                                cursor="pointer",
                                on_click=CartState.toggle_shipping,
                                color=rx.color("accent", 9),
                            ),
                            rx.icon(
                                "shopping_cart",
                                size=20,
                                color=rx.color("accent", 9),
                            ),
                        ),
                        rx.heading(
                            rx.cond(
                                CartState.show_shipping, "Shipping Info", "Your Cart"
                            ),
                            size="6",
                            color="white",
                        ),
                        rx.spacer(),
                        rx.drawer.close(rx.icon("x", cursor="pointer", opacity=0.5)),
                        width="100%",
                        align="center",
                        padding_bottom="2em",
                    ),
                    rx.cond(
                        ~CartState.show_shipping,
                        rx.vstack(
                            rx.scroll_area(
                                rx.vstack(
                                    rx.foreach(CartState.cart_items, item_layout),
                                    width="100%",
                                ),
                                height="60vh",
                                width="100%",
                            ),
                            rx.spacer(),
                            rx.divider(opacity=0.1, margin_y="1em"),
                            rx.hstack(
                                rx.text("Total Amount", opacity=0.6, color="white"),
                                rx.spacer(),
                                rx.heading(
                                    f"{CartState.cart_total_price:,.0f} VND",
                                    color="white",
                                ),
                                width="100%",
                            ),
                            rx.button(
                                "Proceed",
                                width="100%",
                                size="4",
                                color="white",
                                on_click=CartState.toggle_shipping,  # Swaps the component
                                marginTop="1.5em",
                                radius="full",
                                cursor="pointer",
                            ),
                            width="100%",
                        ),
                        rx.vstack(
                            rx.text(
                                "Where should the magic be delivered?",
                                color="rgba(255,255,255,0.5)",
                                margin_bottom="1em",
                            ),
                            rx.form(
                                rx.vstack(
                                    form_field(
                                        "FULL NAME",
                                        "Fritz Rumey",
                                        "receiver",
                                        input_box_style,
                                    ),
                                    form_field(
                                        "EMAIL",
                                        "you@example.com",
                                        "email",
                                        input_box_style,
                                    ),
                                    form_field(
                                        "PHONE",
                                        "+84...",
                                        "phone",
                                        input_box_style,
                                    ),
                                    form_field(
                                        "ADDRESS",
                                        "Street, City...",
                                        "address",
                                        input_box_style,
                                    ),
                                    rx.button(
                                        "Confirm Purchase",
                                        type="submit",
                                        width="100%",
                                        size="4",
                                        color="white",
                                        marginTop="1em",
                                        radius="full",
                                        cursor="pointer",
                                    ),
                                    spacing="4",
                                ),
                                on_submit=CartState.commit_purchase,
                                reset_on_submit=True,
                            ),
                            width="100%",
                            animation="slideIn 0.3s ease-out",
                        ),
                    ),
                    height="100%",
                    background="#0a0514",
                    padding="1.5em",
                    border_left="1px solid rgba(124, 92, 255, 0.2)",
                    box_shadow="-10px 0 50px rgba(0,0,0,0.5)",
                ),
                width=rx.breakpoints(initial="100vw", sm="50vw", md="35vw"),
            )
        ),
        open=CartState.cart_is_open,
        on_open_change=CartState.set_cart_is_open,
    )
