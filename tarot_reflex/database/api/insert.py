from ..connection import get_async_session
from ...database.models import User, Order, OrderItem
from sqlmodel import insert


async def record_schedule(data: dict[str, str]):
    async with get_async_session() as session:
        statement = insert(User).values(**data)
        await session.execute(statement)


async def record_purchase(info: dict[str, str]):
    order_items: list[dict[str, str]] = info.pop("items", [])

    if not order_items:
        return

    async with get_async_session() as session:
        statement = insert(Order).values(**info)
        await session.execute(statement)

        for item_info in order_items:
            statement = insert(OrderItem).values(order_id=info['id'], **item_info)
            await session.execute(statement)
