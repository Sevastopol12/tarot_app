import reflex as rx
from tarot_reflex.components import navbar
from .state import BlogPageState

product_list_background = {
    "@keyframes cosmic_pulse": {
        "0%": {"background-position": "0% 0%, 0% 0%, 50% 50%, 0% 0%"},
        "50%": {"background-position": "0% 0%, 5% 5%, 60% 40%, 0% 0%"},
        "100%": {"background-position": "0% 0%, 0% 0%, 50% 50%, 0% 0%"},
    },
    "background_color": "#030014",
    "background_image": (
        "linear-gradient(rgba(124, 92, 255, 0.05) 1px, transparent 1px), "
        "linear-gradient(90deg, rgba(124, 92, 255, 0.05) 1px, transparent 1px), "
        "radial-gradient(1.5px 1.5px at 20px 30px, rgba(255,255,255,0.8), rgba(0,0,0,0)), "
        "radial-gradient(1.5px 1.5px at 150px 200px, rgba(159, 122, 234, 0.5), rgba(0,0,0,0)), "
        "radial-gradient(800px circle at 15% 30%, rgba(124, 92, 255, 0.15), transparent 70%), "
        "radial-gradient(800px circle at 85% 70%, rgba(76, 29, 149, 0.1), transparent 70%)"
    ),
    "background_size": "40px 40px, 40px 40px, 300px 300px, 300px 300px, 100% 100%, 100% 100%",
    "background_attachment": "scroll, scroll, scroll, scroll, fixed, fixed",
    "animation": "cosmic_pulse 20s ease-in-out infinite",
}


def blog_card(
    title: str,
    date: str,
    excerpt: str,
    tag: str,
    image_url: str = "/placeholder.png",
    featured: bool = False,
    redirect: str = "#",
):

    card_width = "100%" if featured else "350px"
    heading_size = "7" if featured else "5"
    excerpt_size = "3" if featured else "2"
    image_height = "300px" if featured else "200px"

    return rx.vstack(
        # 1. The Card Image
        rx.box(
            rx.image(
                src=image_url, width="100%", height=image_height, object_fit="cover"
            ),
            rx.box(
                background="linear-gradient(to top, rgba(3, 0, 20, 0.8), transparent)",
                position="absolute",
                bottom="0",
                left="0",
                width="100%",
                height="50%",
            ),
            position="relative",
            width="100%",
            border_radius="16px 16px 0 0",
            overflow="hidden",
        ),
        # 2. Content Container
        rx.vstack(
            rx.badge(
                tag,
                variant="outline",
                color=rx.color("accent", 9),
                border_radius="full",
                padding_x="0.75em",
            ),
            rx.heading(title, size=heading_size, color="#F3E8FF", marginTop="0.25em"),
            rx.text(
                excerpt,
                size=excerpt_size,
                color="rgba(255,255,255,0.7)",
                line_height="1.6",
            ),
            # Bottom metadata row
            rx.hstack(
                rx.text(date, size="1", color="rgba(255,255,255,0.4)"),
                rx.spacer(),
                rx.link(
                    "Explore the Arcana →",
                    color=rx.color("accent", 9),
                    font_size="0.9em",
                    font_weight="500",
                    _hover={
                        "text_decoration": "none",
                        "color": "white",
                        "cursor": "pointer",
                    },
                ),
                width="100%",
                align_items="center",
                padding_top="1em",
            ),
            spacing="3",
            align_items="start",
            padding="1.5em",  # Internal padding for text
        ),
        on_click=[
            BlogPageState.yield_blog_click_event,
            rx.redirect(redirect, is_external=rx.cond(redirect != "#", True, False)),
        ],
        width=card_width,
        background="rgba(10, 10, 20, 0.6)",
        backdrop_filter="blur(15px)",
        border_radius="16px",
        transition="all 0.3s ease",
        _hover={
            "cursor": "pointer",
            "transform": "translateY(-6px)",
            "box_shadow": "0 20px 40px rgba(0, 0, 0, 0.5), 0 0 20px rgba(124, 92, 255, 0.2)",
        },
    )


@rx.page(route="/blogs", on_load=BlogPageState.fetch_data)
def index():
    return rx.box(
        navbar(),
        rx.container(
            rx.vstack(
                rx.center(
                    rx.vstack(
                        rx.box(
                            width="40px",
                            height="1px",
                            background="rgba(255,255,255,0.2)",
                        ),
                        rx.badge(
                            "Tarot & Beyond",
                            variant="solid",
                            color="white",
                            border_radius="full",
                        ),
                        rx.heading(
                            "The Mystic Journal",
                            size="9",
                            marginTop="0.25em",
                            color="#F3E8FF",
                            letter_spacing="-0.03em",
                        ),
                        rx.text(
                            "Deep wisdom for the modern seer.",
                            opacity=0.7,
                            font_size="1.2em",
                            marginTop="0.25em",
                        ),
                        rx.box(
                            width="40px",
                            height="1px",
                            background="rgba(255,255,255,0.2)",
                        ),
                        spacing="3",
                        text_align="center",
                        padding_y="5em",
                    ),
                    width="100%",
                ),
                # --- 1. Featured Post (Breaks the grid) ---
                rx.box(
                    blog_card(
                        "The Fool's Journey: Navigating Life's Cycles",
                        "Mar 24, 2026",
                        "Trace the evolution of the human soul through the 22 Major Arcana cards. A fundamental guide to understanding personal growth and destiny.",
                        "Major Arcana",
                        image_url="https://spells8s3.b-cdn.net/original/3X/2/9/291405e810249f87b7d846a9f3e057f427971b69.jpeg",
                        # redirect="https://forum.spells8.com/t/the-fools-journey-exploring-life-through-the-major-arcana/64373",
                        featured=True,
                    ),
                    margin_bottom="4em",
                    width="100%",
                ),
                # --- 2. Main Blog Grid (Now with Images) ---
                rx.grid(
                    blog_card(
                        "Mastering the Celtic Cross",
                        "Mar 20, 2026",
                        "A guide to the most famous tarot spread, connecting positions for fluid storytelling.",
                        "Tutorial",
                        image_url="https://biddytarot.com/wp-content/uploads/2025/10/Mastering-Celtic-Cross-with-Ease-1080x630.jpg",
                        # redirect="https://www.youtube.com/watch?v=zctXycc4VEI",
                    ),
                    blog_card(
                        "Tarot & The Lunar Cycles",
                        "Mar 15, 2026",
                        "Align your readings with New and Full moons to amplify your rituals.",
                        "Astrology",
                        image_url="https://m.media-amazon.com/images/I/61dZAtr0QCL._AC_UF1000,1000_QL80_.jpg",
                        # redirect="https://www.wortsandcunning.com/blog/the-moon-returns-a-lunar-cycle-tarot-spread",
                    ),
                    blog_card(
                        "Embracing the Shadow Side",
                        "Mar 08, 2026",
                        "Uncover hidden aspects of yourself, work through fears, and embrace transformation.",
                        "Shadow Work",
                        image_url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSKEo_qXkqn4DRNju4FZqHyBiNKrOwyPuq76A&s",
                        # redirect="https://www.youtube.com/watch?v=n7vgAxvGfyo",
                    ),
                    blog_card(
                        "The Language of Intuition",
                        "Mar 02, 2026",
                        "Exercises to trust your first psychic impressions during a reading.",
                        "Intuition",
                        image_url="https://m.media-amazon.com/images/I/715oYKXU3lL._AC_UF894,1000_QL80_.jpg",
                        # redirect="https://taroticallyspeaking.com/tarot-card-decks/intuition/?srsltid=AfmBOopaM09iPEg8BRIooTicYwDpkTr_DuIFrk_ZJdwsxguQz0Knt3aQ",
                    ),
                    blog_card(
                        "The Suit of Cups: Deep Emotional Currents",
                        "Feb 20, 2026",
                        "Exploring the symbology of water and emotions in the minor arcana.",
                        "Minor Arcana",
                        image_url="https://images.squarespace-cdn.com/content/v1/659020246aef955f1fdffd90/a8867930-f3fe-4449-a201-c2c02c6684cf/500px-Cups13%281%29.jpg",
                        redirect="https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1",
                    ),
                    columns=rx.breakpoints(initial="1", sm="1", md="2", lg="3"),
                    spacing="6",
                    padding_bottom="6em",
                    width="100%",
                ),
            ),
            size="4",
        ),
        marginTop="2em",
        style=product_list_background,
        min_height="100vh",
        width="100%",
    )
