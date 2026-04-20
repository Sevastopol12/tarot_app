import reflex as rx


def card_pile() -> rx.Component:
    cards = [
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwempress.jpg",
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwemperor.jpg",
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwhierophant.jpg",
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwchariot.jpg",
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwlovers.jpg",
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwstrength.jpg",
        "http://dodecahedroid.com/pcio-tarot/rwpop1910/rwhermit.jpg",
    ]
    angles = [-45, -30, -15, 0, 15, 30, 45]

    return rx.center(
        rx.box(
            *[single_card(a, card_url) for a, card_url in zip(angles, cards)],
            position="relative",
            height="300px",
            width="100%",
            display="flex",
            align_items="center",
            justify_content="center",
            z_index="100",
        ),
        width="100%",
    )


def single_card(
    angle: int, image_src: str | None = None, nav_url: str | None = None
) -> rx.Component:
    single_card_layout = {
        "_hover": {
            "bg": "rgba(255, 255, 255, 0.07)",
            "transform": f"rotate({angle}deg) translateY(-160px) scale(1.1)",
            "border": "1px solid #C084FC",
            "box_shadow": "0 0 40px rgba(192, 132, 252, 0.4)",
            "z_index": "600",
            "cursor": "pointer",
        },
        "transform": f"rotate({angle}deg) translateY(-140px)",
        "transition": "all 0.2s ease-in-out",
        "background": "rgba(255, 255, 255, 0.03)",
        "backdrop_filter": "blur(10px)",
        "border": "1px solid rgba(124, 92, 255, 0.2)",
        "border_radius": "12px",
        "box_shadow": "0 8px 32px 0 rgba(0, 0, 0, 0.8)",
        "position": "absolute",
        "z_index": "10",
    }
    return rx.box(
        rx.image(
            src=rx.cond(
                image_src,
                image_src,
                "https://i.pinimg.com/736x/29/83/38/298338bc1bb733aa2c8c576c0f7b2940.jpg",
            ),
            on_click=rx.cond(nav_url, rx.redirect(nav_url), None),
            width="100%",
            height="100%",
            object_fit="cover",
            opacity="0.8",
        ),
        style=single_card_layout,
    )
