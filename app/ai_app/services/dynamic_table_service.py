from sqlalchemy import inspect, text
from sqlalchemy.ext.asyncio import AsyncEngine


class DynamicTableService:
    def __init__(self, engine: AsyncEngine):
        self.engine = engine

    async def get_tables(self):
        async with self.engine.begin() as conn:

            def get_table_names(sync_conn):
                inspector = inspect(sync_conn)
                return inspector.get_table_names()

            tables = await conn.run_sync(get_table_names)

        return [
            {
                "name": table,
                "display_name": table.replace("_", " ").title(),
            }
            for table in tables
        ]

    async def get_table_data(self, table_name: str, limit: int = 100):
        query = text(f'SELECT * FROM "{table_name}" LIMIT :limit')

        async with self.engine.connect() as conn:
            result = await conn.execute(query)

            rows = [dict(row._mapping) for row in result.fetchall()]

        columns = list(rows[0].keys()) if rows else []

        return {
            "columns": columns,
            "rows": rows,
            "total": len(rows),
        }