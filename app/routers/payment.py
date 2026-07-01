from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.payment import payment_crud

from app.schemas.payment import (
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=PaymentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_payment(
    payment: PaymentCreate,
    db: AsyncSession = Depends(get_db),
):
    return await payment_crud.create(db, payment)


@router.get(
    "/",
    response_model=list[PaymentResponse],
)
async def get_payments(
    db: AsyncSession = Depends(get_db),
):
    return await payment_crud.get_all(db)


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse,
)
async def get_payment(
    payment_id: int,
    db: AsyncSession = Depends(get_db),
):
    payment = await payment_crud.get(
        db,
        payment_id,
    )

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found",
        )

    return payment


@router.put(
    "/{payment_id}",
    response_model=PaymentResponse,
)
async def update_payment(
    payment_id: int,
    payment: PaymentUpdate,
    db: AsyncSession = Depends(get_db),
):
    updated = await payment_crud.update(
        db,
        payment_id,
        payment,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found",
        )

    return updated


@router.delete(
    "/{payment_id}",
    response_model=PaymentResponse,
)
async def delete_payment(
    payment_id: int,
    db: AsyncSession = Depends(get_db),
):
    deleted = await payment_crud.delete(
        db,
        payment_id,
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found",
        )

    return deleted
