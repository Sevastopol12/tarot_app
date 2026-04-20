import reflex as rx


class CartItem(rx.Base):
    id: str
    name: str
    price: float
    quantity: int

    @property
    def total_price(self) -> float:
        return round(self.price * self.quantity, 2)

    def _to_dict(self) -> dict:
        data = self.dict()
        data['id'] = int(data['id'])
        data["total_price"] = self.total_price
        return data
