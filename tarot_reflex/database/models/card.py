from sqlalchemy.orm import Mapped, mapped_column
from .base import Base


class TarotCardModel(Base):
    __tablename__ = "cards"
    __table_args__ = {"schema": "product"}

    id: Mapped[int] = mapped_column( primary_key=True, autoincrement=True)
    label: Mapped[str]  = mapped_column()
    card_type: Mapped[str] = mapped_column()
    description: Mapped[str] = mapped_column()
    image: Mapped[str] = mapped_column()
    keywords: Mapped[str] = mapped_column()
    keywords_reversed: Mapped[str] = mapped_column()
    major_or_minor: Mapped[str] = mapped_column()
