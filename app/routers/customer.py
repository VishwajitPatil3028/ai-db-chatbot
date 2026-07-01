from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.customer import customer_crud

from app.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_customer(
    customer: CustomerCreate,
    db: AsyncSession = Depends(get_db),
):
    return await customer_crud.create(
        db,
        customer,
    )


@router.get(
    "/",
    response_model=list[CustomerResponse],
)
async def get_customers(
    db: AsyncSession = Depends(get_db),
):
    return await customer_crud.get_all(db)


@router.get(
    "/{customer_id}",
    response_model=CustomerResponse,
)
async def get_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
):

    customer = await customer_crud.get(
        db,
        customer_id,
    )

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found",
        )

    return customer


@router.put(
    "/{customer_id}",
    response_model=CustomerResponse,
)
async def update_customer(
    customer_id: int,
    customer: CustomerUpdate,
    db: AsyncSession = Depends(get_db),
):

    updated = await customer_crud.update(
        db,
        customer_id,
        customer,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found",
        )

    return updated


@router.delete(
    "/{customer_id}",
    response_model=CustomerResponse,
)
async def delete_customer(
    customer_id: int,
    db: AsyncSession = Depends(get_db),
):

    deleted = await customer_crud.delete(
        db,
        customer_id,
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found",
        )

    return deleted