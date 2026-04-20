import reflex as rx
import re
from typing import Any

from tarot_reflex.database import record_purchase, get_order_list_length
from ..model import CartItem
from tarot_reflex.components import yield_event


class CartState(rx.State):
    cart_is_open: bool = False
    show_shipping: bool = False
    payment_method = ["Cash"]
    selected_payment: str = "Cash"

    items: dict[str, CartItem] = {}

    @rx.var
    def cart_items(self) -> list[CartItem]:
        return list(self.items.values())

    @rx.var
    def total_item(self) -> int:
        return len(self.items)

    @rx.var
    def cart_total_price(self) -> float:
        return sum(item.price * item.quantity for item in self.cart_items)

    @rx.event(background=True)
    async def toggle_shipping(self):
        async with self:
            self.show_shipping = not self.show_shipping

    @rx.event(background=True)
    async def set_selected_payment(self, value: str):
        async with self:
            self.selected_payment = value

    @rx.event(background=True)
    async def toggle_cart(self):
        async with self:
            self.cart_is_open = not self.cart_is_open

    @rx.event(background=True)
    async def set_quantity(self, item_id: str, quantity: int, adjust=False):
        if quantity is None:
            quantity = 0

        temp_items = self.items.copy()

        async with self:
            if item_id in temp_items.keys():
                item_quantity = temp_items[item_id].quantity
                item_quantity = quantity if not adjust else item_quantity + quantity

                if item_quantity > 0:
                    temp_items[item_id].quantity = item_quantity
                else:
                    temp_items.pop(item_id)

            self.items = temp_items.copy()

    @rx.event(background=True)
    async def add_item(self, item_data: dict[str, str]):
        async with self:
            if item_data["id"] in self.items.keys():
                self.set_quantity(str(item_data["id"]), 1, adjust=True)
            else:
                self.items[str(item_data["id"])] = CartItem(
                    id=str(item_data["id"]),
                    name=str(item_data["name"]),
                    price=float(item_data["price_vnd"]),
                    quantity=1,
                )

    @rx.event(background=True)
    async def yield_open_cart_event(self):
        # Send event
        yield await yield_event("open_cart")

    @rx.event(background=True)
    async def commit_purchase(self, order_info: dict[str, Any]):
        if not self.items:
            yield rx.toast.error("Your cart is empty! Please add a reading first.")
            return

        # Phone check
        phone = order_info.get("phone", "")

        clean_phone = re.sub(r"\D", "", phone)

        if len(clean_phone) < 10:
            yield rx.toast.warning(
                "Please enter a valid phone number (at least 10 digits)."
            )
            return

        # Email check
        email = order_info.get("email", "")
        if not email:
            yield rx.toast.warning("Please enter an email address.")

        email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

        if not re.match(email_regex, email):
            yield rx.toast.error("Invalid email format. Please check again.")

        order_id = await get_order_list_length()

        async with self:
            order_info["id"] = order_id + 1
            order_info["items"] = [item._to_dict() for item in self.items.values()]
            order_info["total"] = self.cart_total_price

        try:
            await record_purchase(info=order_info)

            yield rx.toast.success("Order confirmed! Check your email for details.")

            # Send event
            yield await yield_event("purchase")

            async with self:
                self.items = {}

        except Exception as e:
            yield rx.toast.error(
                "Something went wrong with the database. Please try again."
            )
            print(f"Purchase Error: {e}")
