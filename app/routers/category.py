from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.crud.category import category_crud

from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
)

router = APIRouter()


@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_category(
    category: CategoryCreate,
    db: AsyncSession = Depends(get_db),
):
    return await category_crud.create(
        db,
        category,
    )


@router.get(
    "/",
    response_model=list[CategoryResponse],
)
async def get_categories(
    db: AsyncSession = Depends(get_db),
):
    return await category_crud.get_all(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse,
)
async def get_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
):

    category = await category_crud.get(
        db,
        category_id,
    )

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found",
        )

    return category


@router.put(
    "/{category_id}",
    response_model=CategoryResponse,
)
async def update_category(
    category_id: int,
    category: CategoryUpdate,
    db: AsyncSession = Depends(get_db),
):

    updated = await category_crud.update(
        db,
        category_id,
        category,
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found",
        )

    return updated


@router.delete(
    "/{category_id}",
    response_model=CategoryResponse,
)
async def delete_category(
    category_id: int,
    db: AsyncSession = Depends(get_db),
):

    deleted = await category_crud.delete(
        db,
        category_id,
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Category not found",
        )

    return deleted