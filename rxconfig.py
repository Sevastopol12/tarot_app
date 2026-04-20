import reflex as rx

config = rx.Config(
    app_name="tarot_reflex",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin()
    ]
)