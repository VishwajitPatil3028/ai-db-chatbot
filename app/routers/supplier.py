from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.supplier import supplier_crud

from app.schemas.supplier import (
    SupplierCreate,
    SupplierUpdate,
    SupplierResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=SupplierResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_supplier(
    supplier: SupplierCreate,
    db: AsyncSession = Depends(get_db),
):

    try:
        return await supplier_crud.create(
            db,
            supplier,
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.get(
    "/",
    response_model=list[SupplierResponse],
)
async def get_suppliers(
    db: AsyncSession = Depends(get_db),
):

    return await supplier_crud.get_all(db)


@router.get(
    "/{supplier_id}",
    response_model=SupplierResponse,
)
async def get_supplier(
    supplier_id: int,
    db: AsyncSession = Depends(get_db),
):

    supplier = await supplier_crud.get(
        db,
        supplier_id,
    )

    if supplier is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found",
        )

    return supplier


@router.put(
    "/{supplier_id}",
    response_model=SupplierResponse,
)
async def update_supplier(
    supplier_id: int,
    supplier: SupplierUpdate,
    db: AsyncSession = Depends(get_db),
):

    try:

        updated_supplier = await supplier_crud.update(
            db,
            supplier_id,
            supplier,
        )

        if updated_supplier is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Supplier not found",
            )

        return updated_supplier

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.delete(
    "/{supplier_id}",
    response_model=SupplierResponse,
)
async def delete_supplier(
    supplier_id: int,
    db: AsyncSession = Depends(get_db),
):

    deleted_supplier = await supplier_crud.delete(
        db,
        supplier_id,
    )

    if deleted_supplier is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found",
        )

    return deleted_supplier