from typing import Generic, TypeVar, Type

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

ModelType = TypeVar("ModelType")


class CRUDBase(Generic[ModelType]):

    def __init__(self, model: Type[ModelType]):
        self.model = model

    async def create(self, db: AsyncSession, obj):

        db_obj = self.model(**obj.model_dump())

        db.add(db_obj)

        await db.commit()

        await db.refresh(db_obj)

        return db_obj

    async def get(self, db: AsyncSession, obj_id: int):

        result = await db.execute(select(self.model).where(self.model.id == obj_id))

        return result.scalar_one_or_none()

    async def get_all(self, db: AsyncSession):

        result = await db.execute(select(self.model))

        return result.scalars().all()

    async def update(self, db: AsyncSession, obj_id: int, obj):

        db_obj = await self.get(db, obj_id)

        if not db_obj:
            return None

        update_data = obj.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_obj, key, value)

        await db.commit()

        await db.refresh(db_obj)

        return db_obj

    async def delete(self, db: AsyncSession, obj_id: int):

        db_obj = await self.get(db, obj_id)

        if not db_obj:
            return None

        await db.delete(db_obj)

        await db.commit()

        return db_obj
