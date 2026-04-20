import reflex as rx
from tarot_reflex.pages.shop.components import product_detail


def floating_product(value: dict):
    shop_hero_style = {
        "width": "200px",
        "height": "300px",
        "border_radius": "15px",
        "border": "1px solid rgba(255, 255, 255, 0.1)",
        "background": "rgba(255, 255, 255, 0.05)",
        "backdrop_filter": "blur(15px)",
        "position": "absolute",
        "transition": "all 0.5s cubic-bezier(0.4, 0, 0.2, 1)",
    }

    image_ui: dict[str, str] = {
        "width": "100%",
        "height": "100%",
        "aspect_ratio": "9 / 16",
        "object_fit": "cover",
        "border_radius": "15px",
    }

    return rx.box(
        # rx.cond(
        #     value.get('is_on_sales'),
        #     discount_tag(),
        #     rx.fragment()
        # ),
        product_detail(value=value, product_ui=image_ui),
        # Reflection
        rx.box(
            rx.image(
                src=value.get("image_url", ""),
                width="100%",
                height="100%",
                object_fit="cover",
                opacity="0.15",
            ),
            transform="scaleY(-1) translateY(-25px)",
            filter="blur(8px)",
            mask_image="linear-gradient(to top, transparent 10%, black)",
        ),
        style=shop_hero_style,
        left="50%",
        margin_left="-90px",
        z_index=value["z_indices"],
        transform=f"perspective(1200px) translateX({value['offsets_x']}) translateZ({value['depths_z']}) rotateY({value['rotations_y']})",
        _hover={
            "transform": f"perspective(1200px) translateX({value['offsets_x']}) translateZ(200px) rotateY(0deg) translateY(-30px)",
            "border": "1px solid #C084FC",
            "box_shadow": "0 0 40px rgba(192, 132, 252, 0.4)",
            "z_index": "10",
            "cursor": "pointer",
        },
        animation=f"celestial_float 5s ease-in-out {value['delays']} infinite",
    )

