from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.product import Product
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
)


class ProductCRUD:

    async def create(
        self,
        db: AsyncSession,
        product: ProductCreate,
    ):
        db_product = Product(**product.model_dump())

        db.add(db_product)

        await db.commit()

        await db.refresh(db_product)

        # Load relationships before returning
        return await self.get(db, db_product.id)

    async def get_all(
        self,
        db: AsyncSession,
    ):
        result = await db.execute(
            select(Product).options(
                selectinload(Product.category),
                selectinload(Product.supplier),
            )
        )

        return result.scalars().all()

    async def get(
        self,
        db: AsyncSession,
        product_id: int,
    ):
        result = await db.execute(
            select(Product)
            .options(
                selectinload(Product.category),
                selectinload(Product.supplier),
            )
            .where(Product.id == product_id)
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        product_id: int,
        product: ProductUpdate,
    ):
        db_product = await self.get(db, product_id)

        if db_product is None:
            return None

        update_data = product.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_product, key, value)

        await db.commit()

        await db.refresh(db_product)

        return await self.get(db, product_id)

    async def delete(
        self,
        db: AsyncSession,
        product_id: int,
    ):
        db_product = await self.get(db, product_id)

        if db_product is None:
            return None

        await db.delete(db_product)

        await db.commit()

        return db_product


product_crud = ProductCRUD()
