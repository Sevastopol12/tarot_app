import reflex as rx
from ..styles import heading_text, description_text
from .components import floating_product

def hero_section() -> rx.Component:
    images = [
        "https://mystichouse.vn/wp-content/uploads/2019/06/Moonchild-Tarot-12-600x600.jpg",
        "https://m.media-amazon.com/images/I/61iGbM94w9L._AC_UF1000,1000_QL80_.jpg",
        "https://i.pinimg.com/736x/29/83/38/298338bc1bb733aa2c8c576c0f7b2940.jpg",
        "https://images-na.ssl-images-amazon.com/images/I/81bvT2YcWiL.jpg",
        "https://down-vn.img.susercontent.com/file/vn-11134207-7r98o-lyxxu31h70dd04",
    ]

    return rx.center(
        rx.vstack(
            rx.vstack(
                rx.heading(
                    "Find Your Signature Deck",
                    style=heading_text,
                    align="center",
                ),
                rx.text(
                    "Every reader has a deck that speaks their language. Explore our diverse gallery of physical tarot and oracle sets, each selected for its deep symbolism and intuitive clarity. Your journey into the mysteries begins with the perfect weight of cards in your palm.",
                    style=description_text,
                    align="center",
                ),
                rx.button(
                    "Buy now",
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
                align="center",
                spacing="3",
                width="100%",
            ),
            rx.box(
                *[floating_product(img, i) for i, img in enumerate(images)],
                width="100vw",
                height="450px",
                position="relative",
                display="flex",
                align_items="center",
                justify_content="center",
                marginTop="3em",
            ),
            align="center",
            spacing="2",
            width="100%",
        ),
        min_height="80vh",
        width="100%",
        position="relative",
        overflow="hidden",
        custom_css={
            "@keyframes celestial_float": {
                "0%, 100%": {"transform_origin": "center", "marginTop": "0px"},
                "50%": {"marginTop": "-20px"},
            }
        },
    )
