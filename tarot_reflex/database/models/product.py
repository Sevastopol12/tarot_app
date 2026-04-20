from sqlalchemy.orm import Mapped, mapped_column
from .base import Base


class ProductModel(Base):
    __tablename__ = "sell"
    __table_args__ = {"schema": "product"}

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column()
    price_usd: Mapped[str] = mapped_column()
    price_vnd: Mapped[str] = mapped_column()
    description: Mapped[str] = mapped_column()
    image_url: Mapped[str] = mapped_column()
    is_on_sales: Mapped[bool] = mapped_column()
