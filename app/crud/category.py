from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category
from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
)


class CategoryCRUD:

    async def create(
        self,
        db: AsyncSession,
        category: CategoryCreate,
    ):

        db_category = Category(
            **category.model_dump()
        )

        db.add(db_category)

        await db.commit()

        await db.refresh(db_category)

        return db_category

    async def get_all(
        self,
        db: AsyncSession,
    ):

        result = await db.execute(
            select(Category)
        )

        return result.scalars().all()

    async def get(
        self,
        db: AsyncSession,
        category_id: int,
    ):

        result = await db.execute(
            select(Category).where(
                Category.id == category_id
            )
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        category_id: int,
        category: CategoryUpdate,
    ):

        db_category = await self.get(
            db,
            category_id,
        )

        if db_category is None:
            return None

        update_data = category.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_category, key, value)

        await db.commit()

        await db.refresh(db_category)

        return db_category

    async def delete(
        self,
        db: AsyncSession,
        category_id: int,
    ):

        db_category = await self.get(
            db,
            category_id,
        )

        if db_category is None:
            return None

        await db.delete(db_category)

        await db.commit()

        return db_category


category_crud = CategoryCRUD()