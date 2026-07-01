from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.shipping import shipping_crud

from app.schemas.shipping import (
    ShippingCreate,
    ShippingUpdate,
    ShippingResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=ShippingResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_shipping(
    shipping: ShippingCreate,
    db: AsyncSession = Depends(get_db),
):
    return await shipping_crud.create(db, shipping)


@router.get(
    "/",
    response_model=list[ShippingResponse],
)
async def get_all_shipping(
    db: AsyncSession = Depends(get_db),
):
    return await shipping_crud.get_all(db)


@router.get(
    "/{shipping_id}",
    response_model=ShippingResponse,
)
async def get_shipping(
    shipping_id: int,
    db: AsyncSession = Depends(get_db),
):
    shipping = await shipping_crud.get(db, shipping_id)

    if shipping is None:
        raise HTTPException(
            status_code=404,
            detail="Shipping not found",
        )

    return shipping


@router.put(
    "/{shipping_id}",
    response_model=ShippingResponse,
)
async def update_shipping(
    shipping_id: int,
    shipping: ShippingUpdate,
    db: AsyncSession = Depends(get_db),
):
    updated = await shipping_crud.update(
        db,
        shipping_id,
        shipping,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Shipping not found",
        )

    return updated


@router.delete(
    "/{shipping_id}",
    response_model=ShippingResponse,
)
async def delete_shipping(
    shipping_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await shipping_crud.delete(
        db,
        shipping_id,
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Shipping not found",
        )

    return deleted