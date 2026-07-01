from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.order_item import order_item_crud

from app.schemas.order_item import (
    OrderItemCreate,
    OrderItemUpdate,
    OrderItemResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=OrderItemResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_order_item(
    order_item: OrderItemCreate,
    db: AsyncSession = Depends(get_db),
):
    return await order_item_crud.create(
        db,
        order_item,
    )


@router.get(
    "/",
    response_model=list[OrderItemResponse],
)
async def get_order_items(
    db: AsyncSession = Depends(get_db),
):
    return await order_item_crud.get_all(db)


@router.get(
    "/{item_id}",
    response_model=OrderItemResponse,
)
async def get_order_item(
    item_id: int,
    db: AsyncSession = Depends(get_db),
):
    order_item = await order_item_crud.get(
        db,
        item_id,
    )

    if order_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order item not found",
        )

    return order_item


@router.put(
    "/{item_id}",
    response_model=OrderItemResponse,
)
async def update_order_item(
    item_id: int,
    order_item: OrderItemUpdate,
    db: AsyncSession = Depends(get_db),
):
    updated_order_item = await order_item_crud.update(
        db,
        item_id,
        order_item,
    )

    if updated_order_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order item not found",
        )

    return updated_order_item


@router.delete(
    "/{item_id}",
    response_model=OrderItemResponse,
)
async def delete_order_item(
    item_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted_order_item = await order_item_crud.delete(
        db,
        item_id,
    )

    if deleted_order_item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order item not found",
        )

    return deleted_order_item  