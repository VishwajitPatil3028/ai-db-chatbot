from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from app.ai_app.utils.sql_logger import logger


class SQLExecutor:

    MAX_ROWS = 100

    async def execute(
        self,
        db: AsyncSession,
        sql: str,
    ):

        try:
            print("SQL : ", sql)
            print("Type SQL : ", type(sql))
            # Apply LIMIT if missing
            if "LIMIT" not in sql.upper():
                sql = sql.rstrip(";")
                sql += f" LIMIT {self.MAX_ROWS}"

            result = await db.execute(text(sql))

            rows = result.mappings().all()

            logger.info(sql)

            return [dict(row) for row in rows]

        except SQLAlchemyError as e:

            raise Exception(f"Database Error: {e}")


sql_executor = SQLExecutor()
