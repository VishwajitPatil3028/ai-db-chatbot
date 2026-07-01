from sqlalchemy import inspect

from app.database import engine


class SchemaReader:

    async def get_schema(self) -> str:

        def read_schema(sync_conn):
            inspector = inspect(sync_conn)

            schema = []

            tables = inspector.get_table_names()

            for table in tables:
                schema.append(f"\nTABLE: {table}")

                columns = inspector.get_columns(table)

                for column in columns:
                    schema.append(f"- {column['name']} ({column['type']})")

                foreign_keys = inspector.get_foreign_keys(table)

                if foreign_keys:
                    schema.append("Relationships:")

                    for fk in foreign_keys:
                        schema.append(
                            f"- {fk['constrained_columns'][0]} -> "
                            f"{fk['referred_table']}."
                            f"{fk['referred_columns'][0]}"
                        )

            return "\n".join(schema)

        async with engine.begin() as conn:
            return await conn.run_sync(read_schema)


schema_reader = SchemaReader()
