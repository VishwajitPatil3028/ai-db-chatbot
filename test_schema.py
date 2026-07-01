import asyncio
from sqlalchemy import text

from app.database import engine  # Update the import based on your project structure


async def test_connection():
    async with engine.begin() as conn:
        result = await conn.execute(text("SELECT version();"))
        print(result.scalar())


if __name__ == "__main__":
    asyncio.run(test_connection())
