from sqlmodel import select

from ..connection import get_async_session
from ..models import TarotCardModel, ProductModel, Order


async def get_card_base():
    async with get_async_session() as session:
        statement = select(TarotCardModel)
        cards = await session.execute(statement)

        # Fetch as dictionary
        mappings = cards.mappings().all()

        # Extract from Row Object
        clean_data: list[dict] = [
            {
                column.name: getattr(row["TarotCardModel"], column.name)
                for column in row["TarotCardModel"].__table__.columns
            }
            for row in mappings
        ]

        return clean_data


async def get_product_base():
    async with get_async_session() as session:
        statement = select(ProductModel)
        products = await session.execute(statement)

        mappings = products.mappings().all()

        clean_data: list[dict] = [
            {
                c.name: getattr(row["ProductModel"], c.name)
                for c in row["ProductModel"].__table__.columns
            }
            for row in mappings
        ]

        return clean_data


async def get_card_detail(item_id: int):
    async with get_async_session() as session:
        statement = select(TarotCardModel).where(TarotCardModel.id == item_id)
        data = await session.execute(statement)

        mapping = data.mappings().first()

        clean_data = {
            c.name: getattr(mapping[TarotCardModel], c.name)
            for c in mapping[TarotCardModel].__table__.columns
        }

    return clean_data


async def get_order_list_length():
    async with get_async_session() as session:
        statement = select(Order)
        data = await session.execute(statement)

    return len(data.mappings().all())


async def get_products_on_sales():
    async with get_async_session() as session:
        statement = select(ProductModel).where(ProductModel.is_on_sales)
        data = await session.execute(statement)

        mapping = data.mappings().all()

        clean_data: list[dict] = [
            {
                c.name: getattr(row["ProductModel"], c.name)
                for c in row["ProductModel"].__table__.columns
            }
            for row in mapping
        ]

    return clean_data