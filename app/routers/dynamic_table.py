from fastapi import APIRouter

from app.database import engine
from app.services.dynamic_table_service import DynamicTableService

router = APIRouter(prefix="", tags=["Dynamic Tables"])

service = DynamicTableService(engine)


@router.get("/tables")
async def get_tables():
    return await service.get_tables()


@router.get("/table/{table_name}")
async def get_table(table_name: str):
    return await service.get_table_data(table_name)
