import reflex as rx


from tarot_reflex.components import analytic_script
from tarot_reflex.pages import home, cards, shop, blogs
# MUST BE IMPORTED!!!

app = rx.App(
    head_components=[
        analytic_script(),
    ],
    style={"font_family": "Cabin"},
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Cabin:ital,wght@0,400..700;1,400..700&family=Google+Sans:ital,opsz,wght@0,17..18,400..700;1,17..18,400..700&display=swap"
    ],
    theme=rx.theme(
        accent_color="violet",
        appearance="dark",
        has_background=True,
    ),
)
