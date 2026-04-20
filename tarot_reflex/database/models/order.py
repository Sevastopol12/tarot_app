from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


class Order(Base):
    __tablename__ = "orders"
    __table_args__ = {"schema": "purchase"}

    id: Mapped[int] = mapped_column(primary_key=True, unique=True)
    phone: Mapped[str] = mapped_column()
    receiver: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column()
    address: Mapped[str] = mapped_column()
    total: Mapped[int] = mapped_column()

    items: Mapped[list["OrderItem"]] = relationship(
        "OrderItem", back_populates="order", cascade="all, delete-orphan"
    )


class OrderItem(Base):
    __tablename__ = "order_items"
    __table_args__ = {"schema": "purchase"}

    id: Mapped[int] = mapped_column(primary_key=True)

    order_id: Mapped[int] = mapped_column(ForeignKey("purchase.orders.id"))
    name: Mapped[str] = mapped_column()
    quantity: Mapped[int] = mapped_column()
    price: Mapped[float] = mapped_column()
    total_price: Mapped[float] = mapped_column()

    order: Mapped["Order"] = relationship("Order", back_populates="items")
