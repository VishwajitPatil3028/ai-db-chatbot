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
    ]

    SYSTEM_TABLES = [
        "pg_catalog",
        "information_schema",
        "pg_database",
        "pg_user",
    ]

    def validate(self, sql: str):

        upper_sql = sql.upper()

        if not upper_sql.startswith("SELECT"):
            raise Exception("Only SELECT queries are allowed.")

        # Block multiple statements
        if ";" in sql.rstrip(";"):
            raise Exception("Multiple SQL statements are not allowed.")

        # Block dangerous keywords
        for keyword in self.BLOCKED_KEYWORDS:
            if re.search(rf"\b{keyword}\b", upper_sql):
                raise Exception(f"{keyword} is not allowed.")

        # Block system tables
        for table in self.SYSTEM_TABLES:
            if table.upper() in upper_sql:
                raise Exception("Access to system tables is forbidden.")

        return sql


sql_validator = SQLValidator()