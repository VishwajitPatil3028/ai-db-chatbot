from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.supplier import Supplier
from app.schemas.supplier import SupplierCreate, SupplierUpdate


class SupplierCRUD:

    async def create(
        self,
        db: AsyncSession,
        supplier: SupplierCreate,
    ):

        db_supplier = Supplier(
            **supplier.model_dump()
        )

        db.add(db_supplier)

        try:
            await db.commit()
            await db.refresh(db_supplier)
            return db_supplier

        except IntegrityError:
            await db.rollback()
            raise Exception(
                "Supplier with same email or supplier name already exists."
            )

    async def get_all(
        self,
        db: AsyncSession,
    ):

        result = await db.execute(
            select(Supplier)
        )

        return result.scalars().all()

    async def get(
        self,
        db: AsyncSession,
        supplier_id: int,
    ):

        result = await db.execute(
            select(Supplier).where(
                Supplier.id == supplier_id
            )
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        supplier_id: int,
        supplier: SupplierUpdate,
    ):

        db_supplier = await self.get(
            db,
            supplier_id,
        )

        if db_supplier is None:
            return None

        update_data = supplier.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_supplier, key, value)

        try:
            await db.commit()
            await db.refresh(db_supplier)
            return db_supplier

        except IntegrityError:
            await db.rollback()
            raise Exception(
                "Supplier with same email or supplier name already exists."
            )

    async def delete(
        self,
        db: AsyncSession,
        supplier_id: int,
    ):

        db_supplier = await self.get(
            db,
            supplier_id,
        )

        if db_supplier is None:
            return None

        await db.delete(db_supplier)

        await db.commit()

        return db_supplier

    async def get_by_email(
        self,
        db: AsyncSession,
        email: str,
    ):

        result = await db.execute(
            select(Supplier).where(
                Supplier.email == email
            )
        )

        return result.scalar_one_or_none()

    async def get_by_name(
        self,
        db: AsyncSession,
        supplier_name: str,
    ):

        result = await db.execute(
            select(Supplier).where(
                Supplier.supplier_name == supplier_name
            )
        )

        return result.scalar_one_or_none()


supplier_crud = SupplierCRUD()