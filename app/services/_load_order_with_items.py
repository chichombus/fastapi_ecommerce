from sqlalchemy.ext.asyncio import AsyncSession

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.orders import Order as OrderModel, OrderItem as OrderItemModel


async def _load_order_with_items(order_id: int, db: AsyncSession) -> OrderModel | None:
    result = await db.scalars(
        select(OrderModel)
        .options(
            selectinload(OrderModel.items).selectinload(OrderItemModel.product)
        )
        .where(OrderModel.id == order_id)
    )
    return result.first()