from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.order import order_crud

from app.schemas.order import (
    OrderCreate,
    OrderUpdate,
    OrderResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    order: OrderCreate,
    db: AsyncSession = Depends(get_db),
):

    return await order_crud.create(
        db,
        order,
    )


@router.get(
    "/",
    response_model=list[OrderResponse],
)
async def get_orders(
    db: AsyncSession = Depends(get_db),
):

    return await order_crud.get_all(db)


@router.get(
    "/{order_id}",
    response_model=OrderResponse,
)
async def get_order(
    order_id: int,
    db: AsyncSession = Depends(get_db),
):

    order = await order_crud.get(
        db,
        order_id,
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return order


@router.put(
    "/{order_id}",
    response_model=OrderResponse,
)
async def update_order(
    order_id: int,
    order: OrderUpdate,
    db: AsyncSession = Depends(get_db),
):

    updated = await order_crud.update(
        db,
        order_id,
        order,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return updated


@router.delete(
    "/{order_id}",
    response_model=OrderResponse,
)
async def delete_order(
    order_id: int,
    db: AsyncSession = Depends(get_db),
):

    deleted = await order_crud.delete(
        db,
        order_id,
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return deleted
