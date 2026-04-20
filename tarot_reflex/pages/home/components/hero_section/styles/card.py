import reflex as rx


card_layout = {
    "background": "radial-gradient(circle at center, rgba(124, 92, 255, 0.05) 0%, transparent 70%)",
    "backdrop_filter": "blur(12px)",
    "border": "1px solid rgba(124, 92, 255, 0.2)",
    "border_radius": "24px",
    "padding": "3em",
    "box_shadow": "0 20px 50px rgba(0, 0, 0, 0.4)",
    "width": "100%",
    "max_width": "1000px",
    "margintop": "2em",
    "padding_y": rx.breakpoints(initial="4em", md="8em"),
    "overflow": "hidden",
}
