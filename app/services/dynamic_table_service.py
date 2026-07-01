from sqlalchemy import inspect, text
from sqlalchemy.ext.asyncio import AsyncEngine
from fastapi import HTTPException


class DynamicTableService:

    def __init__(self, engine: AsyncEngine):
        self.engine = engine

    async def get_tables(self):

        async with self.engine.begin() as conn:

            def load_tables(sync_conn):
                inspector = inspect(sync_conn)
                return inspector.get_table_names()

            tables = await conn.run_sync(load_tables)

        return [
            {
                "name": table,
                "display_name": table.replace("_", " ").title(),
            }
            for table in tables
        ]

    async def get_table_data(
        self,
        table_name: str,
        limit: int = 100,
    ):

        tables = await self.get_tables()

        allowed_tables = {table["name"] for table in tables}

        if table_name not in allowed_tables:
            raise HTTPException(
                status_code=404,
                detail="Table not found",
            )

        query = text(f'SELECT * FROM "{table_name}" LIMIT :limit')

        async with self.engine.connect() as conn:

            result = await conn.execute(
                query,
                {"limit": limit},
            )

            rows = [dict(row._mapping) for row in result.fetchall()]

        columns = []

        if rows:
            columns = list(rows[0].keys())

        return {
            "columns": columns,
            "rows": rows,
            "total": len(rows),
        }
