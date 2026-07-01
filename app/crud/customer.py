from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.customer import Customer
from app.schemas.customer import (
    CustomerCreate,
    CustomerUpdate,
)


class CustomerCRUD:

    async def create(
        self,
        db: AsyncSession,
        customer: CustomerCreate,
    ):

        db_customer = Customer(
            **customer.model_dump()
        )

        db.add(db_customer)

        await db.commit()

        await db.refresh(db_customer)

        return db_customer

    async def get_all(
        self,
        db: AsyncSession,
    ):

        result = await db.execute(
            select(Customer)
        )

        return result.scalars().all()

    async def get(
        self,
        db: AsyncSession,
        customer_id: int,
    ):

        result = await db.execute(
            select(Customer).where(
                Customer.id == customer_id
            )
        )

        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        customer_id: int,
        customer: CustomerUpdate,
    ):

        db_customer = await self.get(
            db,
            customer_id,
        )

        if db_customer is None:
            return None

        update_data = customer.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(db_customer, key, value)

        await db.commit()

        await db.refresh(db_customer)

        return db_customer

    async def delete(
        self,
        db: AsyncSession,
        customer_id: int,
    ):

        db_customer = await self.get(
            db,
            customer_id,
        )

        if db_customer is None:
            return None

        await db.delete(db_customer)

        await db.commit()

        return db_customer


customer_crud = CustomerCRUD()