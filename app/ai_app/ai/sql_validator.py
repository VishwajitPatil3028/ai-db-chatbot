# import re


# class SQLValidator:

#     BLOCKED_KEYWORDS = [
#         "INSERT",
#         "UPDATE",
#         "DELETE",
#         "DROP",
#         "ALTER",
#         "CREATE",
#         "TRUNCATE",
#         "GRANT",
#         "REVOKE",
#         "EXEC",
#         "EXECUTE",
#         "MERGE",
#     ]

#     SYSTEM_TABLES = [
#         "pg_catalog",
#         "information_schema",
#         "pg_database",
#         "pg_user",
#     ]

#     def validate(self, sql: str):

#         upper_sql = sql.upper()

#         if not upper_sql.startswith("SELECT"):
#             raise Exception("Only SELECT queries are allowed.")

#         # Block multiple statements
#         if ";" in sql.rstrip(";"):
#             raise Exception("Multiple SQL statements are not allowed.")

#         # Block dangerous keywords
#         for keyword in self.BLOCKED_KEYWORDS:
#             if re.search(rf"\b{keyword}\b", upper_sql):
#                 raise Exception(f"{keyword} is not allowed.")

#         # Block system tables
#         for table in self.SYSTEM_TABLES:
#             if table.upper() in upper_sql:
#                 raise Exception("Access to system tables is forbidden.")

#         return sql


# sql_validator = SQLValidator()

import re


class SQLValidator:

    BLOCKED_KEYWORDS = [
        "INSERT",
        "UPDATE",
        "DELETE",
        "DROP",
        "ALTER",
        "CREATE",
        "TRUNCATE",
        "GRANT",
        "REVOKE",
        "EXEC",
        "EXECUTE",
        "MERGE",
        "CALL",
        "DO",
        "COPY",
    ]

    SYSTEM_TABLES = [
        "pg_catalog",
        "information_schema",
        "pg_database",
        "pg_user",
        "pg_tables",
        "pg_class",
        "pg_namespace",
    ]

    def validate(self, sql: str) -> str:

        if not sql or not sql.strip():
            raise Exception("Generated SQL is empty.")

        sql = sql.strip()

        # Remove trailing semicolon for validation
        normalized_sql = sql.rstrip(";")

        upper_sql = normalized_sql.upper()

        # ---------------------------------------------------
        # Only allow SELECT queries (including CTEs)
        # ---------------------------------------------------
        if not (upper_sql.startswith("SELECT") or upper_sql.startswith("WITH")):
            raise Exception(
                "This AI assistant provides read-only access. "
                "Only SELECT queries are allowed."
            )

        # ---------------------------------------------------
        # Prevent multiple SQL statements
        # ---------------------------------------------------
        if ";" in normalized_sql:
            raise Exception("Multiple SQL statements are not allowed.")

        # ---------------------------------------------------
        # Block dangerous SQL keywords
        # ---------------------------------------------------
        for keyword in self.BLOCKED_KEYWORDS:
            if re.search(rf"\b{keyword}\b", upper_sql):
                raise Exception(f"{keyword} operations are not permitted.")

        # ---------------------------------------------------
        # Prevent access to PostgreSQL system tables
        # ---------------------------------------------------
        for table in self.SYSTEM_TABLES:
            if re.search(rf"\b{table.upper()}\b", upper_sql):
                raise Exception("Access to PostgreSQL system tables is forbidden.")

        return normalized_sql


sql_validator = SQLValidator()
