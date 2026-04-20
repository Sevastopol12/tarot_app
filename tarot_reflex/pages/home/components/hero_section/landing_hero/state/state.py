import reflex as rx
from typing import Any
from tarot_reflex.database import get_products_on_sales


class State(rx.State):
    items: list[dict] = []

    # Cards ring UI
    offsets_x = ["-320px", "-180px", "0px", "180px", "320px"]
    rotations_y = ["35deg", "20deg", "0deg", "-20deg", "-35deg"]
    depths_z = ["-100px", "-40px", "100px", "-40px", "-100px"]
    delays = ["0.1s", "0.3s", "0.5s", "0.3s", "0.1s"]
    z_indices = ["1", "2", "5", "2", "1"]

    @rx.var(cache=True)
    def get_items(self) -> list[dict[str, Any]]:
        return [
            {
                **value,
                "offsets_x": self.offsets_x[i],
                "rotations_y": self.rotations_y[i],
                "depths_z": self.depths_z[i],
                "delays": self.delays[i],
                "z_indices": self.z_indices[i],
            }
            for i, value in enumerate(self.items[0:5])
        ]

    @rx.event(background=True)
    async def fetch_products_on_sales(self):
        data = await get_products_on_sales()
        async with self:
            self.items = data
