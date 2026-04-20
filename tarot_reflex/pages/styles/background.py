background = {
    # A deep, midnight black base
    "background_color": "#030014",
    # Layered gradients:
    # 1. A soft violet glow from the top
    # 2. A secondary faint indigo glow from the bottom right
    "background_image": (
        "radial-gradient(circle at 50% -20%, rgba(124, 92, 255, 0.15), transparent 80%), "
        "radial-gradient(circle at 100% 100%, rgba(76, 29, 149, 0.05), transparent 50%)"
    ),
    "background_attachment": "fixed",
    "min_height": "100vh",
    # Professional touches for the container/body
    "color": "#F8F8F8",
}

landing_background = {
    "@keyframes nebula": {
        "0%": {
            # Start positions for 4 layers: Grid, Orb 1, Orb 2, Orb 3
            "background-position": "0px 0px, 0% 0%, 100% 100%, 50% 50%",
            "filter": "brightness(100%) contrast(100%)",
        },
        "33%": {
            # Orbs drift to new corners
            "background-position": "0px 0px, 10% 80%, 80% 10%, 20% 40%",
            "filter": "brightness(120%) contrast(105%)",
        },
        "66%": {
            # Orbs cross paths
            "background-position": "0px 0px, 90% 40%, 20% 90%, 70% 20%",
            "filter": "brightness(110%) contrast(110%)",
        },
        "100%": {
            # Return to start
            "background-position": "0px 0px, 0% 0%, 100% 100%, 50% 50%",
            "filter": "brightness(100%) contrast(100%)",
        },
    },
    "background_color": "#030014",
    "background_image": (
        "linear-gradient(rgba(124, 92, 255, 0.04) 1px, transparent 1px), "
        "linear-gradient(90deg, rgba(124, 92, 255, 0.04) 1px, transparent 1px), "
        "radial-gradient(600px circle at center, rgba(124, 92, 255, 0.2), transparent 70%), "
        "radial-gradient(500px circle at center, rgba(76, 29, 149, 0.15), transparent 70%), "
        "radial-gradient(400px circle at center, rgba(217, 70, 239, 0.08), transparent 70%)"
    ),
    # Grid stays small (60px), Orbs stay large (200% so they can move 'off-screen')
    "background_size": "60px 60px, 60px 60px, 200% 200%, 200% 200%, 200% 200%",
    "background_repeat": "repeat, repeat, no-repeat, no-repeat, no-repeat",
    "background_attachment": "fixed",
    "animation": "nebula 25s linear infinite",  # 'linear' makes the path feel like a constant float
}


cards_background = {
    "@keyframes cosmic_pulse": {
        "0%": {"background-position": "0% 0%, 0% 0%, 50% 50%, 0% 0%"},
        "50%": {"background-position": "0% 0%, 5% 5%, 60% 40%, 0% 0%"},
        "100%": {"background-position": "0% 0%, 0% 0%, 50% 50%, 0% 0%"},
    },
    "background_color": "#030014",
    "background_image": (
        "linear-gradient(rgba(124, 92, 255, 0.05) 1px, transparent 1px), "
        "linear-gradient(90deg, rgba(124, 92, 255, 0.05) 1px, transparent 1px), "
        "radial-gradient(1px 1px at 20px 30px, #ffffff, rgba(0,0,0,0)), "
        "radial-gradient(1.5px 1.5px at 150px 200px, #9f7aea, rgba(0,0,0,0)), "
        "radial-gradient(800px circle at 20% 30%, rgba(124, 92, 255, 0.15), transparent 70%), "
        "radial-gradient(800px circle at 80% 70%, rgba(76, 29, 149, 0.1), transparent 70%)"
    ),
    "background_size": "40px 40px, 40px 40px, 300px 300px, 300px 300px, 200% 200%, 200% 200%",
    "background_attachment": "scroll, scroll, scroll, scroll, fixed, fixed",
    "animation": "cosmic_pulse 20s ease-in-out infinite",
    "min_height": "200vh",
}
